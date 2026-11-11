"""SQLite database: connection, transactions and creation at installation."""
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
    ("books", "plate", "TEXT CHECK (plate GLOB '[A-Z][0-9][0-9][0-9]')"),
]


def upgrade_database(path):
    """A database created by an older version gets the columns and the special locations added since then,
    and its books get a plate (in the order they were inserted); the other data do not change."""
    if not Path(path).exists():
        return
    db = connect(path)
    try:
        with transaction(db):
            tables = {row["name"] for row in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
            for table, column, definition in ADDED_COLUMNS:
                columns = {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
                if table in tables and column not in columns:
                    db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")
            if "locations" in tables:
                entities.add_special_locations(db)
            if "books" in tables:
                books.add_missing_plates(db)
                db.execute("CREATE UNIQUE INDEX IF NOT EXISTS books_plate ON books (plate)")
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

