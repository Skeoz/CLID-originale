-- CLID database schema (SQLite).
-- Ids are never reused (AUTOINCREMENT): pending requests refer to them.
-- Names of enumerations (languages, formats, roles, tag kinds) are the
-- Italian values of the class diagram, because they are shown to the users.

CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL UNIQUE COLLATE NOCASE,
    email         TEXT,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL CHECK (role IN ('contributore', 'amministratore')),
    active        INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
    session_token TEXT    NOT NULL   -- changes with the password: older sessions stop working
);

-- There is exactly one administrator.
CREATE UNIQUE INDEX users_one_admin ON users (role) WHERE role = 'amministratore';

CREATE TABLE authors (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    last_name  TEXT NOT NULL CHECK (last_name <> ''),
    first_name TEXT,
    birth_date TEXT                  -- YYYY-MM-DD
);

CREATE TABLE curators (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);

CREATE TABLE translators (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);

CREATE TABLE publishers (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);

CREATE TABLE donors (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);

CREATE TABLE locations (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    name    TEXT    NOT NULL UNIQUE CHECK (name <> ''),
    special INTEGER NOT NULL DEFAULT 0  -- 1 only for "Non presente al momento" and "Archivio digitale"
);

CREATE TABLE tags (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> ''),
    kind TEXT NOT NULL CHECK (kind IN ('argomento', 'tipo di istruzione'))
);

CREATE TABLE tag_parents (
    tag_id    INTEGER NOT NULL REFERENCES tags (id) ON DELETE CASCADE,
    parent_id INTEGER NOT NULL REFERENCES tags (id),
    PRIMARY KEY (tag_id, parent_id)
);

CREATE TABLE books (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    code         TEXT CHECK (code GLOB '[A-Z][0-9][0-9][0-9]'),  -- A001..Z999, every book has one
    title        TEXT    NOT NULL CHECK (title <> ''),
    edition      INTEGER NOT NULL CHECK (edition >= 1),
    year         INTEGER NOT NULL CHECK (year >= 1942),
    written_year INTEGER CHECK (written_year >= 1942 AND written_year <= year),  -- optional
    isbn         TEXT,               -- ISBN-13, with the hyphens written by the user
    language     TEXT    NOT NULL CHECK (language IN ('italiano', 'inglese', 'francese', 'tedesco', 'spagnolo')),
    format       TEXT    NOT NULL CHECK (format IN ('stampa', 'digitale')),
    publisher_id INTEGER NOT NULL REFERENCES publishers (id),
    location_id  INTEGER NOT NULL REFERENCES locations (id),
    donor_id     INTEGER REFERENCES donors (id),
    original_id  INTEGER REFERENCES books (id),   -- the book this one is a translation of
    notes        TEXT
);

-- Two books never have the same ISBN (compared without hyphens).
CREATE UNIQUE INDEX books_isbn ON books (replace(isbn, '-', '')) WHERE isbn IS NOT NULL;

-- Two books never have the same code.
CREATE UNIQUE INDEX books_code ON books (code);

CREATE TABLE book_authors (
    book_id   INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    author_id INTEGER NOT NULL REFERENCES authors (id),
    position  INTEGER NOT NULL,
    PRIMARY KEY (book_id, author_id)
);

-- Curators and translators of a book: they have no order (class diagram).
CREATE TABLE book_curators (
    book_id    INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    curator_id INTEGER NOT NULL REFERENCES curators (id),
    PRIMARY KEY (book_id, curator_id)
);

CREATE TABLE book_translators (
    book_id       INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    translator_id INTEGER NOT NULL REFERENCES translators (id),
    PRIMARY KEY (book_id, translator_id)
);

CREATE TABLE book_tags (
    book_id INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    tag_id  INTEGER NOT NULL REFERENCES tags (id),
    PRIMARY KEY (book_id, tag_id)
);

-- A period of use goes from the academic year first_year/first_year+1
-- to the academic year last_year/last_year+1.
CREATE TABLE book_periods (
    book_id    INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    first_year INTEGER NOT NULL,
    last_year  INTEGER NOT NULL
);

-- Insertions, changes and deletions asked by contributors.
-- data is JSON: all the data for an addition, only the changed data for an edit.
CREATE TABLE requests (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id      INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    created_at   TEXT    NOT NULL,
    operation    TEXT    NOT NULL CHECK (operation IN ('add', 'edit', 'delete')),
    entity       TEXT    NOT NULL CHECK (entity IN ('book', 'author', 'curator', 'translator', 'publisher', 'donor',
                                                    'location', 'tag')),
    target_id    INTEGER,
    name         TEXT    NOT NULL,
    data         TEXT    NOT NULL,
    status       TEXT    NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected')),
    concluded_at TEXT,
    message      TEXT
);

