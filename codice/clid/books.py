"""Books: values of the form, rules of a correct book (section 2.2), possible duplicates, changes.
The authors of a book are ids of authors in the catalogue or, for new authors (RF-15), their data."""
import json

from clid import entities, rules
from clid.text import clean_line, clean_text, int_list, sort_key, title_key, to_int

# Data of a book, in the order used to show it. The title is the heading of a request.
FIELDS = [("title", "Titolo"), ("authors", "Autori"), ("edition", "Edizione"),
          ("year", "Anno di pubblicazione"), ("isbn", "ISBN"), ("language", "Lingua"),
          ("format", "Formato"), ("publisher", "Editore"), ("location", "Locazione"),
          ("donor", "Donatore"), ("original", "Traduzione di"), ("tags", "Tag"),
          ("periods", "Anni accademici di utilizzo"), ("notes", "Note")]
LABELS = dict(FIELDS)

NEW_AUTHOR = "nuovo:"  # value of a new author in the form: this prefix and its data in JSON

EMPTY_VALUES = {"title": "", "authors": [], "edition": "", "year": "", "isbn": "", "language": "",
                "format": "", "publisher": None, "location": None, "donor": None, "original": None,
                "tags": [], "periods": [], "notes": ""}


def form_values(form):
    """Values of the book form, kept as typed so that they can be shown again."""
    firsts, lasts = form.getlist("period_first"), form.getlist("period_last")
    periods = [[to_int(first), to_int(last)] for first, last in zip(firsts, lasts)]
    return {
        "title": form.get("title", ""), "authors": parse_authors(form.getlist("author")),
        "edition": form.get("edition", "").strip(), "year": form.get("year", "").strip(),
        "isbn": form.get("isbn", "").strip(), "language": form.get("language", ""),
        "format": form.get("format", ""), "publisher": to_int(form.get("publisher")),
        "location": to_int(form.get("location")), "donor": to_int(form.get("donor")),
        "original": to_int(form.get("original")), "tags": int_list(form.getlist("tag")),
        "periods": periods, "notes": form.get("notes", ""),
    }


def parse_authors(raw_values):
    """Authors chosen in the form, in order: ids of authors in the catalogue and data of new authors."""
    authors = []
    for raw in raw_values:
        if raw.startswith(NEW_AUTHOR):
            try:
                values = json.loads(raw[len(NEW_AUTHOR):])
            except ValueError:
                continue
            if isinstance(values, dict):
                fields = {key: str(values.get(key) or "") for key in ("last_name", "first_name", "birth_date")}
                authors.append(entities.clean_author(fields)[0])
        elif to_int(raw) is not None:
            authors.append(to_int(raw))
    return authors


def new_author_option(data):
    """A new author as shown in the field of the authors: its data are the value sent with the form."""
    return {"id": NEW_AUTHOR + json.dumps(data, ensure_ascii=False, sort_keys=True),
            "label": f"{entities.author_label(data)} · nuovo"}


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
    values["isbn"] = data["isbn"] or ""
    values["notes"] = data["notes"] or ""
    return values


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


def validate(db, values, book_id=None):
    """(data, errors) of a book: correct if it respects all the rules of section 2.2.
    `values` can be the form values or saved data; `book_id` is the book being changed."""
    errors = {}
    title = clean_line(values.get("title"))
    if not title:
        errors["title"] = "Scrivi il titolo."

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

    publisher, location = to_int(values.get("publisher")), to_int(values.get("location"))
    if not _exists(db, "publishers", publisher):
        errors["publisher"] = "Scegli l'editore."
    if not _exists(db, "locations", location):
        errors["location"] = "Scegli la locazione."
    donor = to_int(values.get("donor"))
    if donor is not None and not _exists(db, "donors", donor):
        errors["donor"] = "Il donatore scelto non esiste più."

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

    data = {"title": title, "authors": authors, "edition": edition, "year": year, "isbn": isbn,
            "language": language, "format": book_format, "publisher": publisher, "location": location,
            "donor": donor, "original": original, "tags": tags, "periods": periods,
            "notes": clean_text(values.get("notes")) or None}
    return data, errors


def possible_duplicates(db, data, book_id=None):
    """Other books with the same title, authors, edition and year, if one of the two has no ISBN."""
    if any(isinstance(author, dict) for author in data["authors"]):
        return []  # a new author is not an author of any book yet
    key, authors = title_key(data["title"]), set(data["authors"])
    duplicates = []
    for row in db.execute("SELECT id, title, edition, year, isbn FROM books "
                          "WHERE edition = ? AND year = ? AND id IS NOT ?", (data["edition"], data["year"], book_id)):
        if title_key(row["title"]) != key or (row["isbn"] and data["isbn"]):
            continue
        if {r["author_id"] for r in db.execute("SELECT author_id FROM book_authors WHERE book_id = ?",
                                               (row["id"],))} == authors:
            duplicates.append(row)
    return duplicates


def duplicate_message(db, duplicates, action):
    """Warning shown before the confirmation; `action` is "l'inserimento" or "la modifica"."""
    described = []
    for book in duplicates:
        authors = ", ".join(entities.author_full_name(a) for a in book_authors(db, book["id"]))
        isbn = f"con ISBN {book['isbn']}" if book["isbn"] else "senza ISBN"
        described.append(f"«{book['title']}» di {authors}, edizione {book['edition']}, {book['year']}, {isbn}")
    there = "c'è già" if len(described) == 1 else "ci sono già"
    return (f"Possibile duplicato: nel catalogo {there} {'; '.join(described)}, con lo stesso titolo, gli stessi "
            f"autori, la stessa edizione e lo stesso anno. Vuoi proseguire con {action}?")


def book_authors(db, book_id):
    return db.execute("SELECT a.* FROM book_authors ba JOIN authors a ON a.id = ba.author_id "
                      "WHERE ba.book_id = ? ORDER BY ba.position", (book_id,)).fetchall()


def load_data(db, book_id):
    """Data of a saved book, in the same form as the result of `validate`; None if it does not exist."""
    row = db.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    if row is None:
        return None
    return {
        "title": row["title"], "authors": [a["id"] for a in book_authors(db, book_id)],
        "edition": row["edition"], "year": row["year"], "isbn": row["isbn"], "language": row["language"],
        "format": row["format"], "publisher": row["publisher_id"], "location": row["location_id"],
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
    return (data["title"], data["edition"], data["year"], data["isbn"], data["language"], data["format"],
            data["publisher"], data["location"], data["donor"], data["original"], data["notes"])


def _save_lists(db, book_id, data):
    for table in ("book_authors", "book_tags", "book_periods"):
        db.execute(f"DELETE FROM {table} WHERE book_id = ?", (book_id,))
    # the new authors of the request (RF-15) are inserted now, when the request is approved
    authors = [entities.insert_author(db, a) if isinstance(a, dict) else a for a in data["authors"]]
    db.executemany("INSERT INTO book_authors (book_id, author_id, position) VALUES (?, ?, ?)",
                   [(book_id, author_id, position) for position, author_id in enumerate(authors)])
    db.executemany("INSERT INTO book_tags (book_id, tag_id) VALUES (?, ?)",
                   [(book_id, tag_id) for tag_id in data["tags"]])
    db.executemany("INSERT INTO book_periods (book_id, first_year, last_year) VALUES (?, ?, ?)",
                   [(book_id, first, last) for first, last in data["periods"]])


def insert(db, data):
    book_id = db.execute(
        "INSERT INTO books (title, edition, year, isbn, language, format, publisher_id, location_id, "
        "donor_id, original_id, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", _columns(data)).lastrowid
    _save_lists(db, book_id, data)
    return book_id


def update(db, book_id, data):
    db.execute("UPDATE books SET title = ?, edition = ?, year = ?, isbn = ?, language = ?, format = ?, "
               "publisher_id = ?, location_id = ?, donor_id = ?, original_id = ?, notes = ? WHERE id = ?",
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
    if key in ("publisher", "location", "donor"):
        row = entities.get_named(db, key, value)
        return row["name"] if row else "(non più presente)"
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
