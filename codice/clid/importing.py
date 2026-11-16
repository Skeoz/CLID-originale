"""Import of books from an Excel sheet of the books (RF-36), without pending requests."""
import re

from openpyxl import load_workbook

from clid import books, entities, rules, tags
from clid.db import transaction
from clid.exporting import COLUMNS
from clid.text import clean_line, clean_text, parse_date, to_int

_AUTHOR = re.compile(r"(?P<name>.*?)\s*(?:\((?P<date>\d{1,2}/\d{1,2}/\d{4})\))?")
_PERIOD = re.compile(r"(\d{4})/(\d{2})(?:\s*[-–]\s*(\d{4})/(\d{2}))?")


class RowError(Exception):
    def __init__(self, reasons):
        super().__init__(" ".join(reasons))
        self.reasons = reasons


def read_sheet(path):
    """(rows, None) or (None, message); rows are (row number, {column name: value})."""
    try:
        workbook = load_workbook(path, read_only=True, data_only=True)
    except Exception:  # any file that is not a readable .xlsx
        return None, "Il file non è un foglio Excel (.xlsx) leggibile."
    try:
        lines = workbook.worksheets[0].iter_rows(values_only=True)
        header = [_text(value) for value in (next(lines, None) or [])]
        while header and header[-1] == "":
            header.pop()
        if [name.casefold() for name in header] != [name.casefold() for name in COLUMNS]:
            return None, ("Il file non è un foglio Excel dei libri: la prima riga deve contenere, in quest'ordine, "
                          "le colonne " + ", ".join(COLUMNS) + ".")
        rows = []
        for number, values in enumerate(lines, start=2):
            values = (list(values) + [None] * len(COLUMNS))[:len(COLUMNS)]
            if any(_text(value) for value in values):
                rows.append((number, dict(zip(COLUMNS, values))))
        return rows, None
    except Exception:
        return None, "Il file non è un foglio Excel (.xlsx) leggibile."
    finally:
        workbook.close()


def _text(value):
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return clean_line(str(value))


def _split(value):
    return [part for part in (clean_line(piece) for piece in _text(value).split(";")) if part]


def _parse_authors(value, reasons):
    authors = []
    for part in _split(value):
        match = _AUTHOR.fullmatch(part)
        last_name, _, first_name = match.group("name").partition(",")
        birth_date = None
        if match.group("date"):
            parsed = parse_date(match.group("date"))
            if parsed is None:
                reasons.append(f"La data di nascita dell'autore «{part}» non è valida.")
                continue
            birth_date = parsed.isoformat()
        if not clean_line(last_name):
            reasons.append(f"L'autore «{part}» non ha il cognome.")
            continue
        authors.append({"last_name": clean_line(last_name), "first_name": clean_line(first_name) or None,
                        "birth_date": birth_date})
    if not authors and not reasons:
        reasons.append("Manca l'autore.")
    return authors


def _parse_periods(value, reasons):
    periods = []
    for part in _split(value):
        match = _PERIOD.fullmatch(part)
        if match:
            first, last = int(match.group(1)), int(match.group(3) or match.group(1))
            end_last = match.group(4) or match.group(2)
            if int(match.group(2)) == (first + 1) % 100 and int(end_last) == (last + 1) % 100:
                periods.append([first, last])
                continue
        reasons.append(f"Il periodo «{part}» non è nella forma AAAA/AA oppure AAAA/AA-AAAA/AA.")
    return periods


def _find_author(db, author):
    return db.execute("SELECT id FROM authors WHERE last_name = ? AND COALESCE(first_name, '') = ? "
                      "AND COALESCE(birth_date, '') = ?",
                      (author["last_name"], author["first_name"] or "", author["birth_date"] or "")).fetchone()


def _named_id(db, kind, name, reasons):
    """Id of the curator, translator, publisher, donor or location with this name, adding it if it does not exist.
    A special location is found also if written with other capital letters (for example all in small letters, as
    in the requirements)."""
    row = entities.find_named(db, kind, name) or (entities.find_special_location(db, name) if kind == "location"
                                                  else None)
    if row:
        return row["id"]
    data, errors = entities.validate_named(db, kind, {"name": name})
    reasons.extend(errors.values())
    return None if errors else entities.insert_named(db, kind, data)


def _named_ids(db, kind, value, reasons):
    """Ids of the curators or translators of a cell (names separated by semicolons), adding those that do not exist;
    a name written twice counts once."""
    ids = []
    for name in _split(value):
        item_id = _named_id(db, kind, name, reasons)
        if item_id is not None and item_id not in ids:
            ids.append(item_id)
    return ids


def _tag_ids(db, names, kind, column, reasons):
    ids = []
    for name in names:
        tag = db.execute("SELECT * FROM tags WHERE name = ?", (name,)).fetchone()
        if tag is None:
            ids.append(tags.insert(db, {"name": name, "kind": kind, "parents": []}))
        elif tag["kind"] != kind:
            reasons.append(f"Il tag «{name}» della colonna {column} è {tags.KIND_WITH_ARTICLE[tag['kind']]}.")
        else:
            ids.append(tag["id"])
    return ids


def import_row(db, row):
    """Add the book of a row and the authors, curators, translators, publishers, donors, locations and tags it needs.
    Must run inside a transaction: on RowError nothing must be kept."""
    reasons = []
    authors = _parse_authors(row["Autore(i)"], reasons)
    periods = _parse_periods(row["Anni accademici di utilizzo"], reasons)
    language, book_format = _text(row["Lingua"]).lower(), _text(row["Formato"]).lower()
    if language not in rules.LANGUAGES:
        reasons.append(f"La lingua «{_text(row['Lingua'])}» non è tra {', '.join(rules.LANGUAGES)}.")
    if book_format not in rules.FORMATS:
        reasons.append(f"Il formato «{_text(row['Formato'])}» non è «stampa» o «digitale».")
    publisher_name, location_name = _text(row["Editore"]), _text(row["Locazione"])
    if not publisher_name:
        reasons.append("Manca l'editore.")
    if not location_name:
        reasons.append("Manca la locazione.")
    original = None
    original_isbn = _text(row["Traduzione di"])
    if original_isbn:
        if rules.isbn_error(original_isbn):
            reasons.append(f"L'ISBN di «Traduzione di» ({original_isbn}) non è valido.")
        else:
            digits = rules.isbn_digits(rules.normalize_isbn(original_isbn))
            found = db.execute("SELECT id FROM books WHERE replace(isbn, '-', '') = ?", (digits,)).fetchone()
            if found:
                original = found["id"]
            else:
                reasons.append(f"Il libro indicato in «Traduzione di» ({original_isbn}) non è nel catalogo.")
    if reasons:
        raise RowError(reasons)

    author_ids = []
    for author in authors:
        existing = _find_author(db, author)
        if existing:
            author_ids.append(existing["id"])
            continue
        data, errors = entities.validate_author(db, author)
        if errors:
            reasons.append(f"Non si può aggiungere l'autore «{entities.author_label(author)}»: "
                           + " ".join(errors.values()))
        else:
            author_ids.append(entities.insert_author(db, data))
    donor_name = _text(row["Donatore"])
    values = {
        "code": _text(row["Codice"]), "title": _text(row["Titolo"]), "authors": author_ids,
        "curators": _named_ids(db, "curator", row["Curatore(i)"], reasons),
        "translators": _named_ids(db, "translator", row["Traduttore(i)"], reasons),
        "edition": to_int(_text(row["Edizione"])),
        "year": to_int(_text(row["Anno di pubblicazione"])), "written_year": _text(row["Anno di scrittura"]),
        "isbn": _text(row["ISBN"]), "language": language, "format": book_format,
        "publisher": _named_id(db, "publisher", publisher_name, reasons),
        "location": _named_id(db, "location", location_name, reasons),
        "donor": _named_id(db, "donor", donor_name, reasons) if donor_name else None,
        "original": original,
        "tags": _tag_ids(db, _split(row["Argomenti"]), "argomento", "Argomenti", reasons)
                + _tag_ids(db, _split(row["Tipi di istruzione"]), "tipo di istruzione", "Tipi di istruzione", reasons),
        "periods": periods, "notes": clean_text(row["Note"]),
    }
    if reasons:
        raise RowError(reasons)
    data, errors = books.validate(db, values)
    if errors:
        raise RowError(list(errors.values()))
    return books.insert(db, data), data


def import_rows(db, rows):
    """Import the rows in order; each correct row is saved, a row that is not correct adds nothing."""
    report = {"imported": [], "rejected": [], "duplicates": []}
    for number, row in rows:
        try:
            with transaction(db):
                book_id, data = import_row(db, row)
        except RowError as error:
            report["rejected"].append({"row": number, "title": _text(row["Titolo"]), "reasons": error.reasons})
            continue
        report["imported"].append({"row": number, "id": book_id, "title": data["title"]})
        duplicates = books.possible_duplicates(db, data, book_id)
        if duplicates:
            report["duplicates"].append({"row": number, "id": book_id, "title": data["title"],
                                         "of": [book["title"] for book in duplicates]})
    return report
