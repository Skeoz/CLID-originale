"""Books: values of the form, rules of a correct book (section 2.2), possible duplicates, changes.
The authors, curators, translators, the publisher, the donor and the location of a book are ids of items in the
catalogue or, for new ones (RF-15), their data."""
import json
import re
import string

from clid import entities, rules
from clid.text import clean_line, clean_text, int_list, sort_key, title_key, to_int

# Data of a book, in the order used to show it. The title is the heading of a request.
# Authors, curators and translators of a book are called «Autore(i)», «Curatore(i)», «Traduttore(i)» (RNF-03).
FIELDS = [("title", "Titolo"), ("authors", "Autore(i)"), ("curators", "Curatore(i)"),
          ("translators", "Traduttore(i)"), ("code", "Codice"), ("edition", "Edizione"),
          ("year", "Anno di pubblicazione"), ("written_year", "Anno di scrittura"), ("isbn", "ISBN"),
          ("language", "Lingua"), ("format", "Formato"), ("publisher", "Editore"), ("location", "Locazione"),
          ("donor", "Donatore"), ("original", "Traduzione di"), ("tags", "Tag"),
          ("periods", "Anni accademici di utilizzo"), ("notes", "Note")]
LABELS = dict(FIELDS)

NEW = "nuovo:"  # value of a new author, curator... in the form: this prefix and its data in JSON

# Data of a book that are one item with only a name (a select in the form) and those that are many (a field where
# more items are chosen): {key in the data of a book: kind of the item}.
SINGLE_KINDS = {"publisher": "publisher", "donor": "donor", "location": "location"}
LIST_KINDS = {"curators": "curator", "translators": "translator"}

# A new curator, translator, publisher, donor or location (RF-15): word in its field, words in the requests, error.
NEW_NAMED_WORDS = {"curator": ("nuovo", "curatore nuovo", "Il curatore nuovo «{}» non è corretto: {}"),
                   "translator": ("nuovo", "traduttore nuovo", "Il traduttore nuovo «{}» non è corretto: {}"),
                   "publisher": ("nuovo", "editore nuovo", "L'editore nuovo «{}» non è corretto: {}"),
                   "donor": ("nuovo", "donatore nuovo", "Il donatore nuovo «{}» non è corretto: {}"),
                   "location": ("nuova", "locazione nuova", "La locazione nuova «{}» non è corretta: {}")}
_GONE = {"curator": "Un curatore scelto non esiste più: toglilo e sceglilo di nuovo.",
         "translator": "Un traduttore scelto non esiste più: toglilo e sceglilo di nuovo."}

EMPTY_VALUES = {"title": "", "authors": [], "curators": [], "translators": [], "code": "", "edition": "",
                "year": "", "written_year": "", "isbn": "", "language": "", "format": "", "publisher": None,
                "location": None, "donor": None, "original": None, "tags": [], "periods": [], "notes": ""}


def form_values(form):
    """Values of the book form, kept as typed so that they can be shown again."""
    firsts, lasts = form.getlist("period_first"), form.getlist("period_last")
    periods = [[to_int(first), to_int(last)] for first, last in zip(firsts, lasts)]
    return {
        "title": form.get("title", ""), "authors": parse_authors(form.getlist("author")),
        "curators": parse_named_list(form.getlist("curator")),
        "translators": parse_named_list(form.getlist("translator")),
        "code": form.get("code", "").strip(),
        "edition": form.get("edition", "").strip(), "year": form.get("year", "").strip(),
        "written_year": form.get("written_year", "").strip(), "isbn": form.get("isbn", "").strip(),
        "language": form.get("language", ""), "format": form.get("format", ""),
        "publisher": parse_named(form.get("publisher")), "location": parse_named(form.get("location")),
        "donor": parse_named(form.get("donor")),
        "original": to_int(form.get("original")), "tags": int_list(form.getlist("tag")),
        "periods": periods, "notes": form.get("notes", ""),
    }


def _new_data(raw):
    """The data of a new item sent with the form, or None if they are not valid."""
    try:
        values = json.loads(raw[len(NEW):])
    except ValueError:
        return None
    return values if isinstance(values, dict) else None


def parse_authors(raw_values):
    """Authors chosen in the form, in order: ids of authors in the catalogue and data of new authors."""
    authors = []
    for raw in raw_values:
        if raw.startswith(NEW):
            values = _new_data(raw)
            if values is not None:
                fields = {key: str(values.get(key) or "") for key in ("last_name", "first_name", "birth_date")}
                authors.append(entities.clean_author(fields)[0])
        elif to_int(raw) is not None:
            authors.append(to_int(raw))
    return authors


def parse_named(raw):
    """Curator, translator, publisher, donor or location chosen in the form: the id of one in the catalogue, the
    data of a new one, or None if nothing is chosen."""
    raw = raw or ""
    if not raw.startswith(NEW):
        return to_int(raw)
    name = clean_line(str((_new_data(raw) or {}).get("name") or ""))
    return {"name": name} if name else None


def parse_named_list(raw_values):
    """Curators or translators chosen in the form: ids of those in the catalogue and data of new ones."""
    return [item for item in (parse_named(raw) for raw in raw_values) if item is not None]


def _new_option(data, label):
    return {"id": NEW + json.dumps(data, ensure_ascii=False, sort_keys=True), "label": label}


def new_author_option(data):
    """A new author as shown in the field of the authors: its data are the value sent with the form."""
    return _new_option(data, f"{entities.author_label(data)} · nuovo")


def new_named_option(kind, data):
    """A new curator, translator, publisher, donor or location as shown in its field: its data are the value sent
    with the form."""
    return _new_option(data, f"{data['name']} · {NEW_NAMED_WORDS[kind][0]}")


def new_named_options(values):
    """{kind: option} of the new publisher, donor and location chosen in the form."""
    return {kind: new_named_option(kind, values[key]) for key, kind in SINGLE_KINDS.items()
            if isinstance(values[key], dict)}


def named_options(db, kind, items):
    """The chosen curators or translators as shown in their field."""
    options = []
    for item in items:
        if isinstance(item, dict):
            options.append(new_named_option(kind, item))
        elif (row := entities.get_named(db, kind, item)) is not None:
            options.append({"id": row["id"], "label": row["name"]})
    return options


def author_options(db, authors):
    """The chosen authors as shown in the field of the authors."""
    options = []
    for item in authors:
        if isinstance(item, dict):
            options.append(new_author_option(item))
        elif (author := entities.get_author(db, item)) is not None:
            options.append({"id": author["id"], "label": entities.author_label(author)})
    return options


def values_from_data(data):
    """Form values that show the data of a saved book."""
    values = dict(data)
    for key in ("edition", "year"):
        values[key] = str(data[key])
    values["written_year"] = "" if data["written_year"] is None else str(data["written_year"])
    values["code"] = data["code"] or ""
    values["isbn"] = data["isbn"] or ""
    values["notes"] = data["notes"] or ""
    return values


# --- Codes (section 2.2, RF-13) ----------------------------------------------------------

CODE_RULE = "Il codice deve essere una lettera maiuscola da A a Z seguita da tre cifre (per esempio A001)."
_CODE = re.compile(r"[A-Z][0-9]{3}")


def all_codes():
    """The codes in the order of RF-13: A001, A002, ..., A999, B001, ..., Z999."""
    for letter in string.ascii_uppercase:
        for number in range(1, 1000):
            yield f"{letter}{number:03d}"


def _used_codes(db):
    """Codes of the books and of the pending requests about books (so that two requests do not get the same)."""
    used = {row["code"] for row in db.execute("SELECT code FROM books WHERE code IS NOT NULL")}
    for row in db.execute("SELECT data FROM requests WHERE status = 'pending' AND entity = 'book'"):
        code = json.loads(row["data"]).get("code")
        if isinstance(code, str):
            used.add(code)
    return used


def suggested_code(db):
    """RF-13: the first code that no book has (nor a pending request); "" if they are all used."""
    used = _used_codes(db)
    return next((code for code in all_codes() if code not in used), "")


def add_missing_codes(db):
    """Books saved before codes existed get one, in the order they were inserted (upgrade of the database)."""
    used = _used_codes(db)
    free = (code for code in all_codes() if code not in used)
    for row in db.execute("SELECT id FROM books WHERE code IS NULL ORDER BY id").fetchall():
        code = next(free, None)
        if code is None:
            return
        db.execute("UPDATE books SET code = ? WHERE id = ?", (code, row["id"]))


def _exists(db, table, item_id):
    return item_id is not None and db.execute(f"SELECT 1 FROM {table} WHERE id = ?", (item_id,)).fetchone()


def translations_of(db, book_id):
    """Books that are, directly or through other translations, translations of the book."""
    found, to_visit = set(), [book_id]
    while to_visit:
        for row in db.execute("SELECT id FROM books WHERE original_id = ?", (to_visit.pop(),)):
            if row["id"] not in found:
                found.add(row["id"])
                to_visit.append(row["id"])
    return found


_NOT_FOUND = {"publisher": "Scegli l'editore.", "location": "Scegli la locazione.",
              "donor": "Il donatore scelto non esiste più."}


def _named(db, kind, item, errors):
    """Publisher, donor or location of a book: the id of one in the catalogue, that must exist, or the data of
    a new one (RF-15), correct as when it is inserted alone; None if nothing is chosen."""
    if isinstance(item, dict):
        data, problems = entities.validate_named(db, kind, item)
        if problems:
            errors[kind] = NEW_NAMED_WORDS[kind][2].format(data["name"], " ".join(problems.values()))
        return data
    item = to_int(item)
    if item is not None and entities.get_named(db, kind, item) is None:
        errors[kind] = _NOT_FOUND[kind]
    return item


def _named_list(db, key, items, errors):
    """Curators or translators of a book (`key`): ids of items in the catalogue, that must exist, and data of new
    ones (RF-15), each correct as when it is inserted alone and different from the other new ones. They have no
    order: first the ids, in increasing order, then the new ones in alphabetical order."""
    kind = LIST_KINDS[key]
    chosen, new = [], []
    for item in items:
        if isinstance(item, dict):
            data, problems = entities.validate_named(db, kind, item, others=new)
            if problems:
                errors[key] = NEW_NAMED_WORDS[kind][2].format(data["name"], " ".join(problems.values()))
            new.append(data)
        elif to_int(item) is not None and to_int(item) not in chosen:
            chosen.append(to_int(item))
    if any(not _exists(db, key, item_id) for item_id in chosen):
        errors[key] = _GONE[kind]
    return sorted(chosen) + sorted(new, key=lambda data: sort_key(data["name"]))


def _location_error(db, book_format, location):
    """Rules of section 2.2 on the location of a printed or digital book: a printed book is not in "Archivio
    digitale"; a digital book is only in "Archivio digitale" or "Non presente al momento". `location` is the id of
    a location in the catalogue or a new one (RF-15), that is never special."""
    special = None if isinstance(location, dict) else entities.special_location_name(db, location)
    if book_format == "stampa" and special == entities.DIGITAL_ARCHIVE:
        return f"Un libro a stampa non può avere come locazione «{entities.DIGITAL_ARCHIVE}»."
    if book_format == "digitale" and special is None:
        return (f"Un libro digitale può avere come locazione solo «{entities.DIGITAL_ARCHIVE}» o "
                f"«{entities.NOT_PRESENT}».")
    return None


def validate(db, values, book_id=None):
    """(data, errors) of a book: correct if it respects all the rules of section 2.2.
    `values` can be the form values or saved data; `book_id` is the book being changed."""
    errors = {}
    title = clean_line(values.get("title"))
    if not title:
        errors["title"] = "Scrivi il titolo."

    code = clean_line(values.get("code")).upper()
    if not code:
        errors["code"] = "Scrivi il codice."
    elif not _CODE.fullmatch(code):
        errors["code"] = CODE_RULE
    else:
        other = db.execute("SELECT title FROM books WHERE code = ? AND id IS NOT ?", (code, book_id)).fetchone()
        if other:
            errors["code"] = f"Un altro libro ha già questo codice: «{other['title']}»."

    authors, new_authors = [], []
    for item in values.get("authors", []):
        if isinstance(item, dict):  # a new author (RF-15): correct as when it is inserted alone
            author, problems = entities.validate_author(db, item, others=new_authors)
            if problems:
                errors["authors"] = (f"L'autore nuovo «{entities.author_name(author)}» non è corretto: "
                                     f"{' '.join(problems.values())}")
            new_authors.append(author)
            authors.append(author)
        elif to_int(item) is not None and to_int(item) not in authors:
            authors.append(to_int(item))
    if not authors:
        errors["authors"] = "Scegli almeno un autore."
    elif any(isinstance(a, int) and not _exists(db, "authors", a) for a in authors):
        errors["authors"] = "Un autore scelto non esiste più: toglilo e sceglilo di nuovo."
    # optional; a request made before curators and translators existed does not have them
    curators = _named_list(db, "curators", values.get("curators") or [], errors)
    translators = _named_list(db, "translators", values.get("translators") or [], errors)

    edition = to_int(values.get("edition"))
    if edition is None or edition < 1:
        errors["edition"] = "L'edizione deve essere un numero intero maggiore o uguale a 1."

    year = to_int(values.get("year"))
    if year is None:
        errors["year"] = "Scrivi l'anno di pubblicazione con un numero intero."
    elif year < rules.MIN_YEAR:
        errors["year"] = f"L'anno di pubblicazione non può essere precedente al {rules.MIN_YEAR}."
    elif year > rules.current_year():
        errors["year"] = ("L'anno di pubblicazione non può essere successivo all'anno in corso "
                          f"({rules.current_year()}).")

    written_year = None  # optional: it can be missing (empty field, or data saved before it existed)
    if clean_line(values.get("written_year")):
        written_year = to_int(values.get("written_year"))
        if written_year is None:
            errors["written_year"] = ("Scrivi l'anno di scrittura con un numero intero, oppure lascia vuota "
                                      "la casella.")
        elif written_year < rules.MIN_YEAR:
            errors["written_year"] = f"L'anno di scrittura non può essere precedente al {rules.MIN_YEAR}."
        elif "year" not in errors and written_year > year:
            errors["written_year"] = ("L'anno di scrittura non può essere successivo all'anno di pubblicazione "
                                      f"({year}).")

    isbn = clean_line(values.get("isbn")) or None
    if isbn:
        problem = rules.isbn_error(isbn)
        if problem:
            errors["isbn"] = problem
        else:
            isbn = rules.normalize_isbn(isbn)
            other = db.execute("SELECT title FROM books WHERE replace(isbn, '-', '') = ? AND id IS NOT ?",
                               (rules.isbn_digits(isbn), book_id)).fetchone()
            if other:
                errors["isbn"] = f"Un altro libro ha già questo ISBN: «{other['title']}»."

    language = values.get("language")
    if language not in rules.LANGUAGES:
        errors["language"] = "Scegli la lingua."
    book_format = values.get("format")
    if book_format not in rules.FORMATS:
        errors["format"] = "Scegli il formato."

    publisher = _named(db, "publisher", values.get("publisher"), errors)
    location = _named(db, "location", values.get("location"), errors)
    donor = _named(db, "donor", values.get("donor"), errors)
    if publisher is None:
        errors["publisher"] = "Scegli l'editore."
    if location is None:
        errors["location"] = "Scegli la locazione."
    elif "location" not in errors and (problem := _location_error(db, book_format, location)):
        errors["location"] = problem

    original = to_int(values.get("original"))
    if original is not None:
        if not _exists(db, "books", original):
            errors["original"] = "Il libro scelto in «Traduzione di» non esiste più."
        elif book_id is not None and original == book_id:
            errors["original"] = "Un libro non può essere la traduzione di sé stesso."
        elif book_id is not None and original in translations_of(db, book_id):
            errors["original"] = ("Il libro scelto è già, direttamente o attraverso altre traduzioni, "
                                  "una traduzione di questo libro.")

    tags = sorted(int_list(values.get("tags", [])))
    kinds = {row["kind"] for row in db.execute(
        f"SELECT kind FROM tags WHERE id IN ({','.join('?' * len(tags))})", tags)} if tags else set()
    found = db.execute(f"SELECT COUNT(*) FROM tags WHERE id IN ({','.join('?' * len(tags))})",
                       tags).fetchone()[0] if tags else 0
    if found != len(tags):
        errors["tags"] = "Un tag scelto non esiste più: scegli di nuovo i tag."
    elif "argomento" not in kinds:
        errors["tags"] = "Scegli almeno un tag tra gli argomenti."

    periods = []
    for first, last in values.get("periods", []):
        first, last = to_int(first), to_int(last)
        if first is None or last is None:
            errors["periods"] = "Scegli il primo e l'ultimo anno accademico di ogni periodo."
            break
        periods.append([first, last])
    else:
        problems = rules.period_errors(periods, year if "year" not in errors else None)
        if problems:
            errors["periods"] = " ".join(problems)
    periods.sort()

    data = {"title": title, "authors": authors, "curators": curators, "translators": translators, "code": code,
            "edition": edition, "year": year,
            "written_year": written_year, "isbn": isbn, "language": language, "format": book_format,
            "publisher": publisher, "location": location, "donor": donor, "original": original, "tags": tags,
            "periods": periods, "notes": clean_text(values.get("notes")) or None}
    return data, errors


# Data compared to find possible duplicates (section 2.2), with their names in the warning. Curators and translators
# count too, like the authors (asked by the user, in the requirements since 16/11/2026).
DUPLICATE_FIELDS = [("authors", "gli autori"), ("curators", "i curatori"), ("translators", "i traduttori"),
                    ("publisher", "l'editore"), ("edition", "l'edizione"), ("year", "l'anno di pubblicazione"),
                    ("language", "la lingua"), ("format", "il formato")]
_DUPLICATE_NAMES = dict(DUPLICATE_FIELDS)
_PEOPLE = ("authors", "curators", "translators")


def _compared(data):
    """The data compared to find possible duplicates. The order of the authors, curators and translators does not
    matter; a new author, curator, translator or publisher (RF-15) is different from all those in the catalogue."""
    compared = {key: data.get(key) for key, _ in DUPLICATE_FIELDS}
    for key in _PEOPLE:
        compared[key] = frozenset(item if isinstance(item, int) else NEW + json.dumps(item, sort_keys=True)
                                  for item in data.get(key) or [])
    return compared


def possible_duplicates(db, data, book_id=None):
    """Other books that may be the same book (section 2.2), each with the names of the compared data that are
    different ("different"). A book is a possible duplicate of another if:
    - same title (ignoring case, accents and punctuation), authors, curators, translators, edition and year, and
      one of the two has no ISBN;
    - or same title (ignoring only case) and at most two different data among authors, curators, translators,
      publisher, edition, year, language and format."""
    key, folded, mine = title_key(data["title"]), data["title"].casefold(), _compared(data)
    duplicates = []
    for row in db.execute("SELECT * FROM books WHERE id IS NOT ? ORDER BY title, id", (book_id,)):
        same_title_key, same_title = title_key(row["title"]) == key, row["title"].casefold() == folded
        if not same_title_key and not same_title:
            continue
        theirs = _compared(load_data(db, row["id"]))
        changed = [field for field, _ in DUPLICATE_FIELDS if mine[field] != theirs[field]]
        first_case = (same_title_key and not {*_PEOPLE, "edition", "year"} & set(changed)
                      and not (row["isbn"] and data["isbn"]))
        second_case = same_title and len(changed) <= 2
        if first_case or second_case:
            duplicates.append({**dict(row), "different": [_DUPLICATE_NAMES[field] for field in changed]})
    return duplicates


def _join(words):
    """["a", "b", "c"] -> "a, b e c"."""
    return words[0] if len(words) == 1 else f"{', '.join(words[:-1])} e {words[-1]}"


def duplicate_message(db, duplicates, action):
    """Warning shown before the confirmation; `action` is "l'inserimento" or "la modifica"."""
    described = []
    for book in duplicates:
        authors = ", ".join(entities.author_full_name(a) for a in book_authors(db, book["id"]))
        publisher = entities.get_named(db, "publisher", book["publisher_id"])["name"]
        book_format = "a stampa" if book["format"] == "stampa" else book["format"]
        isbn = f"con ISBN {book['isbn']}" if book["isbn"] else "senza ISBN"
        text = (f"«{book['title']}» di {authors} ({publisher}, edizione {book['edition']}, {book['year']}, "
                f"{book['language']}, {book_format}, {isbn})")
        if book["different"]:
            only = "solo " if len(book["different"]) <= 2 else ""
            text += f", diverso {only}per {_join(book['different'])}"
        described.append(text)
    there = "c'è già" if len(described) == 1 else "ci sono già"
    return f"Possibile duplicato: nel catalogo {there} {'; '.join(described)}. Vuoi proseguire con {action}?"


def book_authors(db, book_id):
    return db.execute("SELECT a.* FROM book_authors ba JOIN authors a ON a.id = ba.author_id "
                      "WHERE ba.book_id = ? ORDER BY ba.position", (book_id,)).fetchall()


def _list_ids(db, key, book_id):
    """Ids of the curators or translators of a book, in increasing order (as `validate` gives them)."""
    table, column = f"book_{key}", f"{LIST_KINDS[key]}_id"
    return sorted(row[0] for row in db.execute(f"SELECT {column} FROM {table} WHERE book_id = ?", (book_id,)))


def load_data(db, book_id):
    """Data of a saved book, in the same form as the result of `validate`; None if it does not exist."""
    row = db.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    if row is None:
        return None
    return {
        "title": row["title"], "authors": [a["id"] for a in book_authors(db, book_id)],
        "curators": _list_ids(db, "curators", book_id), "translators": _list_ids(db, "translators", book_id),
        "code": row["code"],
        "edition": row["edition"], "year": row["year"], "written_year": row["written_year"], "isbn": row["isbn"],
        "language": row["language"], "format": row["format"], "publisher": row["publisher_id"],
        "location": row["location_id"],
        "donor": row["donor_id"], "original": row["original_id"],
        "tags": sorted(r["tag_id"] for r in db.execute("SELECT tag_id FROM book_tags WHERE book_id = ?", (book_id,))),
        "periods": sorted([r["first_year"], r["last_year"]] for r in db.execute(
            "SELECT first_year, last_year FROM book_periods WHERE book_id = ?", (book_id,))),
        "notes": row["notes"],
    }


def changes(old, new):
    """Only the data that are different, in the order of FIELDS."""
    return {key: new[key] for key, _ in FIELDS if old[key] != new[key]}


def delete_error(db, book_id):
    """RF-16: a book can be deleted only if no other book is its translation."""
    book = db.execute("SELECT title FROM books WHERE id = ?", (book_id,)).fetchone()
    translations = db.execute("SELECT title FROM books WHERE original_id = ? ORDER BY title", (book_id,)).fetchall()
    if not translations:
        return None
    names = ", ".join(f"«{t['title']}»" for t in translations)
    which = "è una sua traduzione" if len(translations) == 1 else "sono sue traduzioni"
    return f"Il libro «{book['title']}» non può essere eliminato: {names} {which}."


# --- Saving ---------------------------------------------------------------------------

def _columns(data):
    return (data["code"], data["title"], data["edition"], data["year"], data["written_year"], data["isbn"],
            data["language"], data["format"], data["publisher"], data["location"], data["donor"], data["original"],
            data["notes"])


def _insert_new_items(db, data):
    """The new authors, curators, translators, publisher, donor and location of a request (RF-15) are inserted
    now, when the request is approved: the data of the book get their ids."""
    data = dict(data)
    data["authors"] = [entities.insert_author(db, a) if isinstance(a, dict) else a for a in data["authors"]]
    for key, kind in LIST_KINDS.items():
        data[key] = [entities.insert_named(db, kind, item) if isinstance(item, dict) else item for item in data[key]]
    for key, kind in SINGLE_KINDS.items():
        if isinstance(data[key], dict):
            data[key] = entities.insert_named(db, kind, data[key])
    return data


def _save_lists(db, book_id, data):
    for table in ("book_authors", "book_curators", "book_translators", "book_tags", "book_periods"):
        db.execute(f"DELETE FROM {table} WHERE book_id = ?", (book_id,))
    db.executemany("INSERT INTO book_authors (book_id, author_id, position) VALUES (?, ?, ?)",
                   [(book_id, author_id, position) for position, author_id in enumerate(data["authors"])])
    for key, kind in LIST_KINDS.items():
        db.executemany(f"INSERT INTO book_{key} (book_id, {kind}_id) VALUES (?, ?)",
                       [(book_id, item_id) for item_id in data[key]])
    db.executemany("INSERT INTO book_tags (book_id, tag_id) VALUES (?, ?)",
                   [(book_id, tag_id) for tag_id in data["tags"]])
    db.executemany("INSERT INTO book_periods (book_id, first_year, last_year) VALUES (?, ?, ?)",
                   [(book_id, first, last) for first, last in data["periods"]])


def insert(db, data):
    data = _insert_new_items(db, data)
    book_id = db.execute(
        "INSERT INTO books (code, title, edition, year, written_year, isbn, language, format, publisher_id, "
        "location_id, donor_id, original_id, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        _columns(data)).lastrowid
    _save_lists(db, book_id, data)
    return book_id


def update(db, book_id, data):
    data = _insert_new_items(db, data)
    db.execute("UPDATE books SET code = ?, title = ?, edition = ?, year = ?, written_year = ?, isbn = ?, "
               "language = ?, format = ?, publisher_id = ?, location_id = ?, donor_id = ?, original_id = ?, notes = ? "
               "WHERE id = ?",
               _columns(data) + (book_id,))
    _save_lists(db, book_id, data)


def delete(db, book_id):
    db.execute("DELETE FROM books WHERE id = ?", (book_id,))


# --- Showing the data of a book (requests) ------------------------------------------------

def describe(db, key, value):
    """Text that shows one datum of a book; ids become names."""
    if value is None or value == "" or value == []:
        return "—"
    if key == "authors":
        names = []
        for item in value:
            if isinstance(item, dict):
                names.append(f"{entities.author_full_name(item)} (autore nuovo)")
                continue
            author = entities.get_author(db, item)
            names.append(entities.author_full_name(author) if author else "(autore non più presente)")
        return ", ".join(names)
    if key in LIST_KINDS:  # without order: in alphabetical order, as in the detail of a book
        return ", ".join(sorted((_describe_named(db, LIST_KINDS[key], item) for item in value), key=sort_key))
    if key in SINGLE_KINDS:
        return _describe_named(db, key, value)
    if key == "original":
        row = db.execute("SELECT title FROM books WHERE id = ?", (value,)).fetchone()
        return row["title"] if row else "(libro non più presente)"
    if key == "tags":
        placeholders = ",".join("?" * len(value))
        rows = db.execute(f"SELECT name, kind FROM tags WHERE id IN ({placeholders})", value).fetchall()
        rows = sorted(rows, key=lambda r: (r["kind"] != "argomento", sort_key(r["name"])))
        missing = len(value) - len(rows)
        return ", ".join([r["name"] for r in rows] + ["(tag non più presente)"] * missing)
    if key == "periods":
        return ", ".join(rules.period_label(period) for period in value)
    return str(value)


def _describe_named(db, kind, item):
    """The name of a curator, translator, publisher, donor or location; a new one is marked as new."""
    if isinstance(item, dict):
        return f"{item['name']} ({NEW_NAMED_WORDS[kind][1]})"
    row = entities.get_named(db, kind, item)
    return row["name"] if row else "(non più presente)"
