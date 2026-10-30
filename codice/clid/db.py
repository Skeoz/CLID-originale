"""SQLite database: connection, transactions and creation at installation."""
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from flask import current_app, g

from clid import users

SCHEMA = Path(__file__).with_name("schema.sql")
ADMIN_USERNAME = "admin"
FEATURED_KEY = "featured_book"  # setting with the id of the book chosen by the administrator
SPECIAL_LOCATION = "non presente al momento"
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


def create_database(path, admin_password):
    """Create the database with what exists at installation: tags, special location, administrator."""
    db = connect(path)
    try:
        db.executescript(SCHEMA.read_text(encoding="utf-8"))
        with transaction(db):
            db.execute("INSERT INTO locations (name, special) VALUES (?, 1)", (SPECIAL_LOCATION,))
            for kind, names in INITIAL_TAGS.items():
                for name in names:
                    db.execute("INSERT INTO tags (name, kind) VALUES (?, ?)", (name, kind))
            db.execute(
                "INSERT INTO users (username, email, password_hash, role, active, session_token) "
                "VALUES (?, NULL, ?, 'amministratore', 1, ?)",
                (ADMIN_USERNAME, users.hash_password(admin_password), secrets.token_hex(16)))
    finally:
        db.close()


def get_setting(db, key):
    row = db.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else None


def set_setting(db, key, value):
    db.execute("INSERT INTO settings (key, value) VALUES (?, ?) "
               "ON CONFLICT (key) DO UPDATE SET value = excluded.value", (key, value))
