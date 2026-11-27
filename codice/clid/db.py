"""SQLite database: connection, transactions and creation at installation."""
import json
import re
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from flask import current_app, g

from clid import books, change_requests, entities, users

SCHEMA = Path(__file__).with_name("schema.sql")
ADMIN_USERNAME = "admin"
INITIAL_TAGS = {
    "argomento": ["Programmazione", "Basi di dati", "Reti", "Sistemi operativi",
                  "Architettura degli elaboratori"],
    "tipo di istruzione": ["Scuola primaria", "Scuola secondaria di primo grado",
                           "Scuola secondaria di secondo grado", "Università"],
}


def connect(path):
    """Connection in autocommit mode: writes are grouped with `transaction`."""
    connection = sqlite3.connect(path, timeout=10, isolation_level=None)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def get_db():
    """The connection of the current web request."""
    if "db" not in g:
        g.db = connect(current_app.config["DATABASE"])
    return g.db


def close_db(_error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


@contextmanager
def transaction(db):
    """All the writes inside happen together, or none of them if there is an error."""
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
    except BaseException:
        db.execute("ROLLBACK")
        raise
    db.execute("COMMIT")


# Columns added to schema.sql after the first installations: (table, column, definition as in schema.sql).
ADDED_COLUMNS = [
    ("books", "written_year", "INTEGER CHECK (written_year >= 1942 AND written_year <= year)"),
    ("books", "code", "TEXT CHECK (code GLOB '[A-Z][0-9][0-9][0-9]')"),
]


def _columns(db, table):
    return {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}


def schema_statement(table):
    """The CREATE TABLE statement of a table, as written in schema.sql."""
    return re.search(rf"CREATE TABLE {table} \(.*?\n\);", SCHEMA.read_text(encoding="utf-8"), re.S).group(0)


def _table_sql(db, table):
    return db.execute("SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)).fetchone()["sql"]


def _next_id(db, table):
    """The last id given by an AUTOINCREMENT table (ids are never used again), or 0."""
    row = db.execute("SELECT seq FROM sqlite_sequence WHERE name = ?", (table,)).fetchone()
    return row["seq"] if row else 0


def _set_next_id(db, table, seq):
    db.execute("DELETE FROM sqlite_sequence WHERE name = ?", (table,))
    if seq:
        db.execute("INSERT INTO sqlite_sequence (name, seq) VALUES (?, ?)", (table, seq))


def rebuild_requests(db, convert=None):
    """The table of the requests of an older version accepts only the kinds of data of that time: it is created
    again as in schema.sql, with the same rows, ids and next id. `convert` gives each row as this version writes
    it (the requests about authors, curators and translators, and about professionals, become requests about
    people)."""
    columns = [row["name"] for row in db.execute("PRAGMA table_info(requests)")]
    rows = [dict(row) for row in db.execute("SELECT * FROM requests ORDER BY id")]
    next_id = _next_id(db, "requests")
    db.execute(schema_statement("requests").replace("CREATE TABLE requests", "CREATE TABLE requests_new", 1))
    db.executemany(f"INSERT INTO requests_new ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})",
                   [[(convert(row) if convert else row)[column] for column in columns] for row in rows])
    db.execute("DROP TABLE requests")
    db.execute("ALTER TABLE requests_new RENAME TO requests")
    _set_next_id(db, "requests_new", 0)
    _set_next_id(db, "requests", next_id)  # the ids of deleted requests are not used again


def _person_id(db, person):
    """The person with the same surname and name (the first inserted, if there are more), added if there is
    none: a curator or a translator of version 1.2 that is also an author (or both curator and translator) is the
    same person."""
    row = db.execute("SELECT id FROM people WHERE last_name = ? AND COALESCE(first_name, '') = ? "
                     "ORDER BY id LIMIT 1", (person["last_name"], person["first_name"] or "")).fetchone()
    return row["id"] if row else entities.insert_person(db, person)


def merge_people(db, tables):
    """Since version 1.3: the authors, curators and translators of version 1.2 (or the authors of the versions
    without curators and translators) become people (called professionals in version 1.3). The authors keep their ids and data; every curator and
    translator, that had only a name, becomes a person with entities.person_from_name (or the
    person with the same surname and name). Every book keeps its authors (in order), curators and
    translators. Returns {old id: id of the person} of the curators and of the translators."""
    db.execute(schema_statement("people"))
    db.execute("INSERT INTO people (id, last_name, first_name, birth_date) "
               "SELECT id, last_name, first_name, birth_date FROM authors ORDER BY id")
    # the ids of deleted authors are not used again: a pending request may still refer to them
    _set_next_id(db, "people", max(_next_id(db, "authors"), _next_id(db, "people")))
    links = {"book_authors": [tuple(row) for row in db.execute(
        "SELECT book_id, author_id, position FROM book_authors ORDER BY book_id, position")]}
    maps = {}
    for kind in ("curator", "translator"):
        maps[kind], links[f"book_{kind}s"] = {}, []
        if f"{kind}s" in tables:
            for row in db.execute(f"SELECT id, name FROM {kind}s ORDER BY id").fetchall():
                maps[kind][row["id"]] = _person_id(db, entities.person_from_name(row["name"]))
            links[f"book_{kind}s"] = [(row[0], maps[kind][row[1]]) for row in db.execute(
                f"SELECT book_id, {kind}_id FROM book_{kind}s ORDER BY book_id, {kind}_id")]
    for table in links:  # the links first: they refer to the old tables
        db.execute(f"DROP TABLE IF EXISTS {table}")
    for table in ("authors", "curators", "translators"):
        db.execute(f"DROP TABLE IF EXISTS {table}")
        _set_next_id(db, table, 0)
    for table, rows in links.items():
        db.execute(schema_statement(table))
        columns = "book_id, person_id, position" if table == "book_authors" else "book_id, person_id"
        # two curators (translators) of a book may now be the same person: they count once
        db.executemany(f"INSERT OR IGNORE INTO {table} ({columns}) VALUES ({', '.join('?' * len(columns.split(',')))})",
                       rows)
    return maps["curator"], maps["translator"]


def rename_professionals_to_people(db):
    """Version 1.4: the professionals of version 1.3 are called people again (requirements of 24/11/2026). The
    table and the columns of the links take the new names, as in schema.sql; ids, data and links do not change,
    and the ids of deleted professionals are not used again."""
    db.execute(schema_statement("people"))
    db.execute("INSERT INTO people (id, last_name, first_name, birth_date) "
               "SELECT id, last_name, first_name, birth_date FROM professionals ORDER BY id")
    _set_next_id(db, "people", max(_next_id(db, "professionals"), _next_id(db, "people")))
    columns = {"book_authors": "book_id, {}, position", "book_curators": "book_id, {}",
               "book_translators": "book_id, {}"}
    links = {table: db.execute(f"SELECT {names.format('professional_id')} FROM {table} ORDER BY rowid").fetchall()
             for table, names in columns.items()}
    for table in links:  # the links first: they refer to the old table
        db.execute(f"DROP TABLE {table}")
    db.execute("DROP TABLE professionals")
    _set_next_id(db, "professionals", 0)
    for table, rows in links.items():
        db.execute(schema_statement(table))
        names = columns[table].format("person_id")
        db.executemany(f"INSERT INTO {table} ({names}) VALUES ({', '.join('?' * len(names.split(',')))})",
                       [tuple(row) for row in rows])


def _people_ids(items, ids):
    """Curators or translators in the data of a request of version 1.2: an id becomes the id of the person
    (0, that is never an id, for one that does not exist any more: the request still cannot be approved), a new
    one (only a name) becomes a new person."""
    converted = []
    for item in items:
        if isinstance(item, dict) and "name" in item:
            converted.append(entities.person_from_name(item["name"]))
        elif isinstance(item, int) and not isinstance(item, bool):
            converted.append(ids.get(item, 0))
        else:
            converted.append(item)
    return converted


def convert_request(db, row, curators, translators):
    """A request of an older version (a row of the table) as this version writes it: the requests about authors,
    curators and translators (version 1.2) and about professionals (version 1.3) are about people; the curators and
    translators in the data of a book of version 1.2 are people. The other requests and data do not change."""
    row = dict(row)
    data = json.loads(row["data"])
    if row["entity"] in ("author", "professional"):
        row["entity"] = "person"
    elif row["entity"] in ("curator", "translator"):
        ids = curators if row["entity"] == "curator" else translators
        row["entity"] = "person"
        if row["target_id"] is not None:
            row["target_id"] = ids.get(row["target_id"], 0)
        if "name" in data:
            person = entities.person_from_name(data["name"])
            if row["operation"] == "edit":
                # a change keeps only what changes, as the changes of this version: the surname and the name
                # (the birth date of the person stays)
                current = entities.get_person(db, row["target_id"])
                person = {key: person[key] for key in ("last_name", "first_name")
                          if current is None or current[key] != person[key]}
            row["data"] = json.dumps(person)
    elif row["entity"] == "book":
        new = {**data, **{key: _people_ids(data[key], ids) for key, ids in (("curators", curators),
                                                                            ("translators", translators))
                          if isinstance(data.get(key), list)}}
        if new != data:
            row["data"] = json.dumps(new)
    return row


def rename_plate_to_code(db):
    """In an older version the code of a book was called plate: the column of the books, its index and the data
    of the requests about books take the new name. The values do not change."""
    db.execute("ALTER TABLE books RENAME COLUMN plate TO code")  # also in its CHECK and in its index
    db.execute("DROP INDEX IF EXISTS books_plate")  # created again with the new name by upgrade_database
    for row in db.execute("SELECT id, data FROM requests WHERE entity = 'book'").fetchall():
        data = json.loads(row["data"])
        if "plate" in data:
            data = {("code" if key == "plate" else key): value for key, value in data.items()}  # same order
            db.execute("UPDATE requests SET data = ? WHERE id = ?", (json.dumps(data), row["id"]))


def upgrade_database(path):
    """A database created by an older version gets the tables, the columns and the special locations added since
    then, its authors, curators and translators (or its professionals) become people, and its books get a code (in
    the order they were inserted) and may have the same ISBN; the other data do not change. The concluded requests
    older than a month are deleted (RF-32)."""
    if not Path(path).exists():
        return
    db = connect(path)
    try:
        with transaction(db):
            tables = {row["name"] for row in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
            if "books" in tables and "plate" in _columns(db, "books"):
                rename_plate_to_code(db)
            for table, column, definition in ADDED_COLUMNS:
                if table in tables and column not in _columns(db, table):
                    db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
            curators, translators = merge_people(db, tables) if "authors" in tables else ({}, {})
            if "professionals" in tables:
                rename_professionals_to_people(db)
            if "requests" in tables and "'person'" not in _table_sql(db, "requests"):
                rebuild_requests(db, lambda row: convert_request(db, row, curators, translators))
            if "locations" in tables:
                entities.add_special_locations(db)
            if "books" in tables:
                books.add_missing_codes(db)
                db.execute("CREATE UNIQUE INDEX IF NOT EXISTS books_code ON books (code)")
                # since 27/11/2026 two books may have the same ISBN: the index that forbade it goes away
                db.execute("DROP INDEX IF EXISTS books_isbn")
            if "requests" in tables:
                change_requests.delete_old_concluded(db)
    finally:
        db.close()


def create_database(path, admin_password):
    """Create the database with what exists at installation: tags, special locations, administrator."""
    db = connect(path)
    try:
        db.executescript(SCHEMA.read_text(encoding="utf-8"))
        with transaction(db):
            entities.add_special_locations(db)
            for kind, names in INITIAL_TAGS.items():
                for name in names:
                    db.execute("INSERT INTO tags (name, kind) VALUES (?, ?)", (name, kind))
            db.execute(
                "INSERT INTO users (username, email, password_hash, role, active, session_token) "
                "VALUES (?, NULL, ?, 'amministratore', 1, ?)",
                (ADMIN_USERNAME, users.hash_password(admin_password), secrets.token_hex(16)))
    finally:
        db.close()

