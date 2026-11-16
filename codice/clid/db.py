"""SQLite database: connection, transactions and creation at installation."""
import json
import re
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from flask import current_app, g

from clid import books, entities, users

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


# Tables added to schema.sql after the first installations (curators and translators of the books).
ADDED_TABLES = ["curators", "translators", "book_curators", "book_translators"]


def _columns(db, table):
    return {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}


def schema_statement(table):
    """The CREATE TABLE statement of a table, as written in schema.sql."""
    return re.search(rf"CREATE TABLE {table} \(.*?\n\);", SCHEMA.read_text(encoding="utf-8"), re.S).group(0)


def _table_sql(db, table):
    return db.execute("SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)).fetchone()["sql"]


def rebuild_requests(db):
    """The table of the requests of an older version accepts only the kinds of data of that time (no curators and
    translators): it is created again as in schema.sql, with the same rows, ids and next id. The values do not
    change."""
    columns = ", ".join(row["name"] for row in db.execute("PRAGMA table_info(requests)"))
    next_id = db.execute("SELECT seq FROM sqlite_sequence WHERE name = 'requests'").fetchone()
    db.execute(schema_statement("requests").replace("CREATE TABLE requests", "CREATE TABLE requests_new", 1))
    db.execute(f"INSERT INTO requests_new ({columns}) SELECT {columns} FROM requests")
    db.execute("DROP TABLE requests")
    db.execute("ALTER TABLE requests_new RENAME TO requests")
    db.execute("DELETE FROM sqlite_sequence WHERE name IN ('requests', 'requests_new')")
    if next_id is not None:  # the ids of deleted requests are not used again
        db.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('requests', ?)", (next_id["seq"],))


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
    then, and its books get a code (in the order they were inserted); the other data do not change."""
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
            if "books" in tables:
                for table in ADDED_TABLES:
                    if table not in tables:
                        db.execute(schema_statement(table))
            if "requests" in tables and "'curator'" not in _table_sql(db, "requests"):
                rebuild_requests(db)
            if "locations" in tables:
                entities.add_special_locations(db)
            if "books" in tables:
                books.add_missing_codes(db)
                db.execute("CREATE UNIQUE INDEX IF NOT EXISTS books_code ON books (code)")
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

