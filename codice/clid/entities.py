"""Professionals, publishers, donors and locations (section 2.3, RF-17..RF-28).
The authors, curators and translators of the books are chosen among the same professionals."""
from clid import clock
from clid.text import clean_line, format_date, parse_date, similar_key, sort_key

# --- Professionals ------------------------------------------------------------------------

# The roles of a professional in the books: {key in the data of a book: table of the links}.
ROLES = {"authors": "book_authors", "curators": "book_curators", "translators": "book_translators"}
_ROLE_WORDS = {"authors": "autore", "curators": "curatore", "translators": "traduttore"}


def professional_name(person):
    """"Knuth, Donald E." (surname first, as in lists and in the Excel sheet)."""
    if person["first_name"]:
        return f"{person['last_name']}, {person['first_name']}"
    return person["last_name"]


def professional_label(person):
    """Name with the birth date, to tell homonyms apart: "Rossi, Mario (12/03/1960)"."""
    if person["birth_date"]:
        return f"{professional_name(person)} ({format_date(person['birth_date'])})"
    return professional_name(person)


def professional_full_name(person):
    """"Donald E. Knuth" (as on the cover)."""
    return " ".join(part for part in (person["first_name"], person["last_name"]) if part)


def professional_order(person):
    """Alphabetical order: surname, name, birth date."""
    return sort_key(person["last_name"]), sort_key(person["first_name"]), person["birth_date"] or ""


def list_professionals(db):
    """All the professionals, each with the number of books where they are author, curator or translator."""
    rows = db.execute(
        "SELECT p.*, (SELECT COUNT(*) FROM (SELECT book_id FROM book_authors WHERE professional_id = p.id "
        "UNION SELECT book_id FROM book_curators WHERE professional_id = p.id "
        "UNION SELECT book_id FROM book_translators WHERE professional_id = p.id)) AS books "
        "FROM professionals p").fetchall()
    return sorted(rows, key=professional_order)


def get_professional(db, professional_id):
    return db.execute("SELECT * FROM professionals WHERE id = ?", (professional_id,)).fetchone()


def professional_values(form):
    return {key: form.get(key, "") for key in ("last_name", "first_name", "birth_date")}


def professional_data(person):
    return {"last_name": person["last_name"], "first_name": person["first_name"],
            "birth_date": person["birth_date"]}


def clean_professional(values):
    """(data, errors) of the fields of a professional, without looking at the other professionals."""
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


def validate_professional(db, values, professional_id=None, others=()):
    """(data, errors) of a professional; correct if every homonym has a different birth date (RF-17, RF-18).
    `others` are the other new professionals of the same book (RF-15), that will be inserted with it; one with
    the same data is the same professional (in another role of the book), not a homonym."""
    data, errors = clean_professional(values)
    if not errors:
        same_name = (data["last_name"], data["first_name"] or "")
        homonyms = [row["birth_date"] for row in db.execute(
            "SELECT birth_date FROM professionals WHERE last_name = ? AND COALESCE(first_name, '') = ? "
            "AND id IS NOT ?", (*same_name, professional_id))]
        homonyms += [other["birth_date"] for other in others
                     if (other["last_name"], other["first_name"] or "") == same_name and other != data]
        birth_date = data["birth_date"]
        if any(not (birth_date and other and other != birth_date) for other in homonyms):
            errors["last_name"] = ("Esiste già un professionista con lo stesso nome e cognome: due professionisti "
                                   "omonimi devono avere entrambi la data di nascita, e date diverse.")
    return data, errors


def similar_professionals(db, data, professional_id=None, others=()):
    """Professionals with similar surnames and similar names (or both without a name), also among `others`
    (but not the same new professional: see validate_professional)."""
    last_key, first_key = similar_key(data["last_name"]), similar_key(data["first_name"] or "")
    candidates = list(db.execute("SELECT * FROM professionals WHERE id IS NOT ?", (professional_id,)))
    candidates += [other for other in others if other != data]
    return [person for person in candidates
            if similar_key(person["last_name"]) == last_key and similar_key(person["first_name"] or "") == first_key]


def _count(number):
    return f"{number} {'libro' if number == 1 else 'libri'}"


def _join(words):
    """["a", "b", "c"] -> "a, b e c"."""
    return words[0] if len(words) == 1 else f"{', '.join(words[:-1])} e {words[-1]}"


def professional_delete_error(db, person):
    """RF-19: a professional can be deleted only if no book has them as author, curator or translator."""
    roles = []
    for key, table in ROLES.items():
        books = db.execute(f"SELECT COUNT(*) FROM {table} WHERE professional_id = ?", (person["id"],)).fetchone()[0]
        if books:
            roles.append(f"{_ROLE_WORDS[key]} di {_count(books)}")
    if not roles:
        return None
    return f"Il professionista «{professional_name(person)}» non può essere eliminato: è {_join(roles)}."


def insert_professional(db, data):
    return db.execute("INSERT INTO professionals (last_name, first_name, birth_date) VALUES (?, ?, ?)",
                      (data["last_name"], data["first_name"], data["birth_date"])).lastrowid


def update_professional(db, professional_id, data):
    db.execute("UPDATE professionals SET last_name = ?, first_name = ?, birth_date = ? WHERE id = ?",
               (data["last_name"], data["first_name"], data["birth_date"], professional_id))


def delete_professional(db, professional_id):
    db.execute("DELETE FROM professionals WHERE id = ?", (professional_id,))


def professional_from_name(name):
    """The professional of a curator or translator of version 1.2, that had only a name (upgrade of the
    database): "Cognome, Nome" if the name has a comma, otherwise the last word is the surname and the words
    before it are the name; a name of one word is only the surname. There is no birth date."""
    name = clean_line(name)
    if "," in name:
        last_name, _, first_name = name.partition(",")
    else:
        first_name, _, last_name = name.rpartition(" ")
    last_name, first_name = clean_line(last_name), clean_line(first_name) or None
    if not last_name:  # for example ", Mario": all of it is the surname
        last_name, first_name = name, None
    return {"last_name": last_name, "first_name": first_name, "birth_date": None}


# --- Publishers, donors and locations (things that have only a name) ------------------------

NAMED_KINDS = ["publisher", "donor", "location"]
# Special locations: they exist from the installation and can be neither renamed nor deleted (RF-27, RF-28).
NOT_PRESENT = "Non presente al momento"  # with the capital letter, as asked by the user (UI-14)
_OLD_NOT_PRESENT = NOT_PRESENT.lower()  # its name until 16/11/2026, in the databases of older versions
DIGITAL_ARCHIVE = "Archivio digitale"
SPECIAL_LOCATIONS = [NOT_PRESENT, DIGITAL_ARCHIVE]
_TABLES = {"publisher": "publishers", "donor": "donors", "location": "locations"}
# The column of the books that refers to an item.
_BOOKS_OF = {"publisher": "publisher_id", "donor": "donor_id", "location": "location_id"}
_EXISTS = {"publisher": "Esiste già un editore con questo nome.",
           "donor": "Esiste già un donatore con questo nome.",
           "location": "Esiste già una locazione con questo nome."}
# Warning about similar names (RF-20, RF-21, RF-23, RF-24, RF-26, RF-27, RF-15): one name, more names.
SIMILAR = {"publisher": ("Esiste già un editore con un nome simile", "Esistono già editori con un nome simile"),
           "donor": ("Esiste già un donatore con un nome simile", "Esistono già donatori con un nome simile"),
           "location": ("Esiste già una locazione con un nome simile", "Esistono già locazioni con un nome simile")}


def _book_count(db, kind, item_id):
    return db.execute(f"SELECT COUNT(*) FROM books WHERE {_BOOKS_OF[kind]} = ?", (item_id,)).fetchone()[0]


def list_named(db, kind):
    rows = db.execute(f"SELECT t.*, (SELECT COUNT(*) FROM books b WHERE b.{_BOOKS_OF[kind]} = t.id) AS books "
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


def validate_named(db, kind, values, item_id=None):
    """(data, errors): the name is needed and no other item of the same kind has it."""
    name = clean_line(values.get("name"))
    errors = {}
    if not name:
        errors["name"] = "Scrivi il nome."
    elif db.execute(f"SELECT 1 FROM {_TABLES[kind]} WHERE name = ? AND id IS NOT ?", (name, item_id)).fetchone():
        errors["name"] = _EXISTS[kind]
    return {"name": name}, errors


def similar_named(db, kind, name, item_id=None):
    """Items of the same kind with a similar name."""
    key = similar_key(name)
    return [item for item in db.execute(f"SELECT * FROM {_TABLES[kind]} WHERE id IS NOT ?", (item_id,))
            if similar_key(item["name"]) == key]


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
    count = _count(books)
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
