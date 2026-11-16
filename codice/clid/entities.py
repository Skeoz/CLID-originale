"""Authors, curators, translators, publishers, donors and locations (section 2.3, RF-17..RF-28)."""
from clid import clock
from clid.text import clean_line, format_date, parse_date, similar_key, sort_key

# --- Authors ---------------------------------------------------------------------------


def author_name(author):
    """"Knuth, Donald E." (surname first, as in lists and in the Excel sheet)."""
    if author["first_name"]:
        return f"{author['last_name']}, {author['first_name']}"
    return author["last_name"]


def author_label(author):
    """Name with the birth date, to tell homonyms apart: "Rossi, Mario (12/03/1960)"."""
    if author["birth_date"]:
        return f"{author_name(author)} ({format_date(author['birth_date'])})"
    return author_name(author)


def author_full_name(author):
    """"Donald E. Knuth" (as on the cover)."""
    return " ".join(part for part in (author["first_name"], author["last_name"]) if part)


def _author_order(author):
    return sort_key(author["last_name"]), sort_key(author["first_name"]), author["birth_date"] or ""


def list_authors(db):
    rows = db.execute("SELECT a.*, COUNT(ba.book_id) AS books FROM authors a "
                      "LEFT JOIN book_authors ba ON ba.author_id = a.id GROUP BY a.id").fetchall()
    return sorted(rows, key=_author_order)


def get_author(db, author_id):
    return db.execute("SELECT * FROM authors WHERE id = ?", (author_id,)).fetchone()


def author_values(form):
    return {key: form.get(key, "") for key in ("last_name", "first_name", "birth_date")}


def author_data(author):
    return {"last_name": author["last_name"], "first_name": author["first_name"],
            "birth_date": author["birth_date"]}


def clean_author(values):
    """(data, errors) of the fields of an author, without looking at the other authors."""
    last_name = clean_line(values.get("last_name"))
    first_name = clean_line(values.get("first_name")) or None
    typed_date = clean_line(values.get("birth_date"))
    birth_date = None
    errors = {}
    if not last_name:
        errors["last_name"] = "Scrivi il cognome."
    if typed_date:
        parsed = parse_date(typed_date)
        if parsed is None:
            errors["birth_date"] = "Scrivi una data valida (giorno/mese/anno)."
        elif parsed > clock.today():
            errors["birth_date"] = "La data di nascita non può essere nel futuro."
        else:
            birth_date = parsed.isoformat()
    return {"last_name": last_name, "first_name": first_name, "birth_date": birth_date}, errors


def validate_author(db, values, author_id=None, others=()):
    """(data, errors) of an author; correct if every homonym has a different birth date (RF-17, RF-18).
    `others` are the other new authors of the same book (RF-15), that will be inserted with it."""
    data, errors = clean_author(values)
    if not errors:
        same_name = (data["last_name"], data["first_name"] or "")
        homonyms = [row["birth_date"] for row in db.execute(
            "SELECT birth_date FROM authors WHERE last_name = ? AND COALESCE(first_name, '') = ? AND id IS NOT ?",
            (*same_name, author_id))]
        homonyms += [other["birth_date"] for other in others
                     if (other["last_name"], other["first_name"] or "") == same_name]
        birth_date = data["birth_date"]
        if any(not (birth_date and other and other != birth_date) for other in homonyms):
            errors["last_name"] = ("Esiste già un autore con lo stesso nome e cognome: due autori omonimi devono avere "
                                   "entrambi la data di nascita, e date diverse.")
    return data, errors


def similar_authors(db, data, author_id=None, others=()):
    """Authors with similar surnames and similar names (or both without a name), also among `others`."""
    last_key, first_key = similar_key(data["last_name"]), similar_key(data["first_name"] or "")
    candidates = list(db.execute("SELECT * FROM authors WHERE id IS NOT ?", (author_id,))) + list(others)
    return [author for author in candidates
            if similar_key(author["last_name"]) == last_key and similar_key(author["first_name"] or "") == first_key]


def author_delete_error(db, author):
    books = db.execute("SELECT COUNT(*) FROM book_authors WHERE author_id = ?", (author["id"],)).fetchone()[0]
    if books:
        return (f"L'autore «{author_name(author)}» non può essere eliminato: è autore di {books} "
                f"{'libro' if books == 1 else 'libri'}.")
    return None


def insert_author(db, data):
    return db.execute("INSERT INTO authors (last_name, first_name, birth_date) VALUES (?, ?, ?)",
                      (data["last_name"], data["first_name"], data["birth_date"])).lastrowid


def update_author(db, author_id, data):
    db.execute("UPDATE authors SET last_name = ?, first_name = ?, birth_date = ? WHERE id = ?",
               (data["last_name"], data["first_name"], data["birth_date"], author_id))


def delete_author(db, author_id):
    db.execute("DELETE FROM authors WHERE id = ?", (author_id,))


# --- Curators, translators, publishers, donors and locations (things that have only a name) --

NAMED_KINDS = ["curator", "translator", "publisher", "donor", "location"]
# Special locations: they exist from the installation and can be neither renamed nor deleted (RF-27, RF-28).
NOT_PRESENT = "Non presente al momento"  # with the capital letter, as asked by the user (UI-14)
_OLD_NOT_PRESENT = NOT_PRESENT.lower()  # its name until 16/11/2026, in the databases of older versions
DIGITAL_ARCHIVE = "Archivio digitale"
SPECIAL_LOCATIONS = [NOT_PRESENT, DIGITAL_ARCHIVE]
_TABLES = {"curator": "curators", "translator": "translators", "publisher": "publishers", "donor": "donors",
           "location": "locations"}
# Where the books of an item are: (table, column). A book has many curators and translators, one publisher...
_BOOKS_OF = {"curator": ("book_curators", "curator_id"), "translator": ("book_translators", "translator_id"),
             "publisher": ("books", "publisher_id"), "donor": ("books", "donor_id"),
             "location": ("books", "location_id")}
_EXISTS = {"curator": "Esiste già un curatore con questo nome.",
           "translator": "Esiste già un traduttore con questo nome.",
           "publisher": "Esiste già un editore con questo nome.",
           "donor": "Esiste già un donatore con questo nome.",
           "location": "Esiste già una locazione con questo nome."}
# Warning about similar names (RF-20, RF-21, RF-23, RF-24, RF-26, RF-27, RF-15): one name, more names.
SIMILAR = {"curator": ("Esiste già un curatore con un nome simile", "Esistono già curatori con un nome simile"),
           "translator": ("Esiste già un traduttore con un nome simile",
                          "Esistono già traduttori con un nome simile"),
           "publisher": ("Esiste già un editore con un nome simile", "Esistono già editori con un nome simile"),
           "donor": ("Esiste già un donatore con un nome simile", "Esistono già donatori con un nome simile"),
           "location": ("Esiste già una locazione con un nome simile", "Esistono già locazioni con un nome simile")}


def _book_count(db, kind, item_id):
    table, column = _BOOKS_OF[kind]
    return db.execute(f"SELECT COUNT(*) FROM {table} WHERE {column} = ?", (item_id,)).fetchone()[0]


def list_named(db, kind):
    table, column = _BOOKS_OF[kind]
    rows = db.execute(f"SELECT t.*, (SELECT COUNT(*) FROM {table} x WHERE x.{column} = t.id) AS books "
                      f"FROM {_TABLES[kind]} t").fetchall()
    return sorted(rows, key=lambda row: sort_key(row["name"]))


def get_named(db, kind, item_id):
    return db.execute(f"SELECT * FROM {_TABLES[kind]} WHERE id = ?", (item_id,)).fetchone()


def find_named(db, kind, name):
    return db.execute(f"SELECT * FROM {_TABLES[kind]} WHERE name = ?", (name,)).fetchone()


def is_special(item):
    """The special locations ("Non presente al momento", "Archivio digitale") can be neither renamed nor deleted."""
    return "special" in item.keys() and bool(item["special"])


def special_location_name(db, location_id):
    """The name of the location if it is one of the special locations, otherwise None."""
    row = db.execute("SELECT name FROM locations WHERE id = ? AND special = 1", (location_id,)).fetchone()
    return row["name"] if row else None


def find_special_location(db, name):
    """The special location with this name, ignoring case (import of an Excel sheet), or None."""
    return next((row for row in db.execute("SELECT * FROM locations WHERE special = 1")
                 if row["name"].casefold() == name.casefold()), None)


def add_special_locations(db):
    """Make sure the special locations exist and are marked as special (installation and older databases).
    In an older database "Non presente al momento" was written with a small letter: it takes the new name, with
    the same id, so its books stay there."""
    db.execute("UPDATE locations SET name = ? WHERE name = ? AND NOT EXISTS (SELECT 1 FROM locations WHERE name = ?)",
               (NOT_PRESENT, _OLD_NOT_PRESENT, NOT_PRESENT))
    for name in SPECIAL_LOCATIONS:
        if db.execute("UPDATE locations SET special = 1 WHERE name = ?", (name,)).rowcount == 0:
            db.execute("INSERT INTO locations (name, special) VALUES (?, 1)", (name,))


def validate_named(db, kind, values, item_id=None, others=()):
    """(data, errors): the name is needed and no other item of the same kind has it.
    `others` are the other new curators or translators of the same book (RF-15), inserted with it."""
    name = clean_line(values.get("name"))
    errors = {}
    if not name:
        errors["name"] = "Scrivi il nome."
    elif (any(other["name"] == name for other in others)
          or db.execute(f"SELECT 1 FROM {_TABLES[kind]} WHERE name = ? AND id IS NOT ?", (name, item_id)).fetchone()):
        errors["name"] = _EXISTS[kind]
    return {"name": name}, errors


def similar_named(db, kind, name, item_id=None, others=()):
    """Items with a similar name, also among `others` (see validate_named)."""
    key = similar_key(name)
    candidates = list(db.execute(f"SELECT * FROM {_TABLES[kind]} WHERE id IS NOT ?", (item_id,))) + list(others)
    return [item for item in candidates if similar_key(item["name"]) == key]


def named_edit_error(item):
    if is_special(item):
        return f"La locazione «{item['name']}» non si può modificare."
    return None


def named_delete_error(db, kind, item):
    if is_special(item):
        return f"La locazione «{item['name']}» non si può eliminare."
    books = _book_count(db, kind, item["id"])
    if not books:
        return None
    count = f"{books} {'libro' if books == 1 else 'libri'}"
    if kind == "curator":
        return f"Il curatore «{item['name']}» non può essere eliminato: è curatore di {count}."
    if kind == "translator":
        return f"Il traduttore «{item['name']}» non può essere eliminato: è traduttore di {count}."
    if kind == "publisher":
        return f"L'editore «{item['name']}» non può essere eliminato: è editore di {count}."
    if kind == "donor":
        return f"Il donatore «{item['name']}» non può essere eliminato: ha donato {count}."
    verb = "trova" if books == 1 else "trovano"
    return f"La locazione «{item['name']}» non può essere eliminata: vi si {verb} {count}."


def insert_named(db, kind, data):
    return db.execute(f"INSERT INTO {_TABLES[kind]} (name) VALUES (?)", (data["name"],)).lastrowid


def update_named(db, kind, item_id, data):
    db.execute(f"UPDATE {_TABLES[kind]} SET name = ? WHERE id = ?", (data["name"], item_id))


def delete_named(db, kind, item_id):
    db.execute(f"DELETE FROM {_TABLES[kind]} WHERE id = ?", (item_id,))
