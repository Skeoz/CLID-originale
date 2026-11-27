"""SRV-1 (automated part): CLID on a server such as PythonAnywhere; SRV-2..SRV-5: update of an existing database."""
import io
import json
import re
import shutil
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

import pytest
from openpyxl import load_workbook
from pypdf import PdfReader

from clid import books, clock, create_app, db, entities, exporting
from clid.views import auth
from helpers import ADMIN_PASSWORD, Browser, Data, page_text
import server


def test_srv_1_primo_avvio_senza_domande(tmp_path):
    path = tmp_path / "dati" / "clid.sqlite3"
    assert "CLID_ADMIN_PASSWORD non va bene" in server.prepare_database(path, {"CLID_ADMIN_PASSWORD": "debole"})
    assert not path.exists()
    assert server.prepare_database(path, {"CLID_ADMIN_PASSWORD": "Admin.Pass1", "CLID_DATI_ESEMPIO": "si"}) is None
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    browser = Browser(app)
    assert "14 libri in totale" in browser.text("/")
    assert "Accesso effettuato come admin" in page_text(browser.login("admin", "Admin.Pass1"))
    # a second start keeps the data, also if the variables change
    assert server.prepare_database(path, {"CLID_ADMIN_PASSWORD": "Altra.Pass2"}) is None
    browser.logout()
    assert "Accesso effettuato come admin" in page_text(browser.login("admin", "Admin.Pass1"))


def test_srv_1_senza_dati_di_esempio(tmp_path):
    path = tmp_path / "clid.sqlite3"
    assert server.prepare_database(path, {"CLID_ADMIN_PASSWORD": ADMIN_PASSWORD}) is None
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    assert "0 libri in totale" in Browser(app).text("/")


def test_srv_1_visitatori_dietro_il_proxy(sample_database, tmp_path):
    """Behind the proxy of the server each visitor has their own address: the login limit blocks only them."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True, "BEHIND_PROXY": True})
    auth.limiter.failures.clear()
    attacker, visitor = Browser(app), Browser(app)
    attacker.client.environ_base["HTTP_X_FORWARDED_FOR"] = "203.0.113.7"
    visitor.client.environ_base["HTTP_X_FORWARDED_FOR"] = "198.51.100.20"
    for _ in range(auth.MAX_FAILURES):
        attacker.login("admin", "Sbagliata.0")
    assert "Troppi tentativi" in page_text(attacker.login("admin"))
    response = visitor.login("giulia.bianchi")
    assert "Accesso effettuato come giulia.bianchi" in page_text(response)
    # the session cookie travels only over HTTPS
    assert "Secure" in app.test_client().get("/accedi").headers["Set-Cookie"]


def test_srv_2_aggiornamento_del_database(sample_database, tmp_path):
    """A database created before the year of writing (and the code) existed gets the new columns at the start;
    its data stay."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", isbn=None, original=None)
        del request["written_year"], request["code"]  # an addition asked before the year of writing existed
        old.execute("DROP INDEX books_code")
        old.execute("ALTER TABLE books DROP COLUMN code")
        old.execute("ALTER TABLE books DROP COLUMN written_year")
        old.execute("INSERT INTO requests (user_id, created_at, operation, entity, name, data) VALUES "
                    "((SELECT id FROM users WHERE username = 'luca.neri'), '2026-10-27T10:00:00', 'add', 'book', "
                    "'Un libro chiesto prima', ?)", (json.dumps(request),))
    finally:
        old.close()
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    browser = Browser(app)
    assert "14 libri in totale" in browser.text("/")
    assert "Anno di pubblicazione 2004 Anno di scrittura — ISBN" in browser.text(f"/libri/{book}")
    browser.login("admin")
    assert "Anno di pubblicazione 2004 Anno di scrittura — ISBN —" in browser.text("/richieste")
    request_id = Data(app).request_id("Un libro chiesto prima")
    assert "è stato inserito nel catalogo" in page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert Data(app).book_data(Data(app).book("Un libro chiesto prima"))["written_year"] is None
    assert Data(app).book_data(Data(app).book("Un libro chiesto prima"))["code"] == "A015"
    browser.logout()
    browser.login("giulia.bianchi")
    form = Data(app).book_form(book, written_year="1988")
    browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"})
    assert "Anno di scrittura — 1988" in browser.text("/richieste/mie")


def old_database(sample_database, folder, *changes):
    """A copy of the sample database, changed to look like one created before «Archivio digitale» was special."""
    folder.mkdir(exist_ok=True)
    path = folder / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        for change in changes:
            old.execute(change)
    finally:
        old.close()
    return path


def test_srv_3_locazioni_speciali_nel_database_esistente(sample_database, tmp_path):
    # «Archivio digitale» was an ordinary location, with two books
    path = old_database(sample_database, tmp_path / "ordinaria",
                        "UPDATE locations SET special = 0 WHERE name = 'Archivio digitale'")
    data = Data(create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True}))
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    assert [tuple(row) for row in data.all("SELECT name FROM locations WHERE special = 1 ORDER BY name")] == [
        ("Archivio digitale",), ("Non presente al momento",)]
    assert data.count("locations") == 8 and data.count("books") == 14
    assert data.count("books", "location_id = ?", data.location("Archivio digitale")) == 2
    # «Archivio digitale» did not exist (its books were somewhere else)
    path = old_database(sample_database, tmp_path / "mancante",
                        "UPDATE books SET location_id = (SELECT id FROM locations WHERE name = 'Deposito, armadio 1') "
                        "WHERE location_id = (SELECT id FROM locations WHERE name = 'Archivio digitale')",
                        "DELETE FROM locations WHERE name = 'Archivio digitale'")
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    assert Data(app).value("SELECT special FROM locations WHERE name = 'Archivio digitale'") == 1
    assert Data(app).count("books", "location_id = ?", Data(app).location("Deposito, armadio 1")) == 2
    browser = Browser(app)
    browser.login("giulia.bianchi")
    assert browser.text("/dati/locazioni").count("locazione speciale: non si modifica e non si elimina") == 2


def test_srv_4_codici_nel_database_esistente(sample_database, tmp_path):
    """A database created before codes existed: every book gets one, in the order the books were inserted."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", isbn=None, original=None)
        del request["code"]  # an addition asked before codes existed
        old.execute("DROP INDEX books_code")
        old.execute("ALTER TABLE books DROP COLUMN code")
        old.execute("INSERT INTO requests (user_id, created_at, operation, entity, name, data) VALUES "
                    "((SELECT id FROM users WHERE username = 'luca.neri'), '2026-10-27T10:00:00', 'add', 'book', "
                    "'Un libro chiesto prima', ?)", (json.dumps(request),))
        before = [dict(row) for row in old.execute("SELECT * FROM books ORDER BY id")]
    finally:
        old.close()
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    data = Data(app)
    after = [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")]
    assert [row.pop("code") for row in after] == [f"A{number:03d}" for number in range(1, 15)]
    assert after == before  # the other data do not change
    assert data.count("sqlite_master", "type = 'index' AND name = 'books_code'") == 1  # codes stay unique
    browser = Browser(app)
    assert "Codice A003 Edizione 2" in browser.text(f"/libri/{book}")
    browser.login("admin")
    assert "Codice — Edizione 2 Anno di pubblicazione 2004" in browser.text("/richieste")
    request_id = data.request_id("Un libro chiesto prima")
    assert "è stato inserito nel catalogo" in page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert data.book_data(data.book("Un libro chiesto prima"))["code"] == "A015"  # the first free code
    browser.logout()
    browser.login("giulia.bianchi")
    assert 'name="code" value="A016"' in browser.get("/libri/nuovo").get_data(as_text=True)


def test_srv_5_dalla_targa_al_codice(sample_database, tmp_path):
    """A database of the version where the code was called plate («Targa»): the column, its index and the data of
    the requests take the new name at the start; no value changes."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    data, browser = Data(app), Browser(app)
    c_book, os_book = data.book("Il linguaggio C"), data.book("Modern Operating Systems")
    browser.login("giulia.bianchi")  # two pending requests with a code: A015 for a new book, A011 -> B001
    form = data.new_book_form(title="Algoritmi e programmazione")
    assert "Richiesta registrata" in page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    browser.post(f"/libri/{os_book}/modifica", {**data.book_form(os_book, code="B001"), "azione": "conferma"})
    old = db.connect(path)  # the database as the version with the plate left it
    try:
        old.execute("ALTER TABLE books RENAME COLUMN code TO plate")
        old.execute("DROP INDEX books_code")
        old.execute("CREATE UNIQUE INDEX books_plate ON books (plate)")
        for request_id, text in old.execute("SELECT id, data FROM requests WHERE entity = 'book'").fetchall():
            old.execute("UPDATE requests SET data = ? WHERE id = ?", (text.replace('"code"', '"plate"'), request_id))
        books_before = [dict(row) for row in old.execute("SELECT * FROM books ORDER BY id")]
        requests_before = [dict(row) for row in old.execute("SELECT * FROM requests ORDER BY id")]
    finally:
        old.close()
    assert sum('"plate"' in request["data"] for request in requests_before) == 2

    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    data, browser = Data(app), Browser(app)
    books_after = [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")]
    columns = [("code" if column == "plate" else column) for column in books_before[0]]  # in the same place
    assert list(books_after[0]) == columns and books_after[0]["code"] == "A001"
    assert [list(row.values()) for row in books_after] == [list(row.values()) for row in books_before]
    requests_after = [dict(row) for row in data.all("SELECT * FROM requests ORDER BY id")]
    assert requests_after == [{**row, "data": row["data"].replace('"plate"', '"code"')} for row in requests_before]
    schema = data.value("SELECT sql FROM sqlite_master WHERE name = 'books'")
    assert "plate" not in schema and "code" in schema
    assert data.count("sqlite_master", "type = 'index' AND name = 'books_code'") == 1
    assert data.count("sqlite_master", "type = 'index' AND name = 'books_plate'") == 0
    connection = db.connect(path)  # the database still refuses a wrong code and two books with the same code
    try:
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute("UPDATE books SET code = 'AB12' WHERE id = ?", (c_book,))
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute("UPDATE books SET code = 'A001' WHERE id = ?", (c_book,))
    finally:
        connection.close()

    pages = [browser.get(f"/libri/{c_book}")]
    assert "Codice A003 Edizione 2" in page_text(pages[-1])
    browser.login("giulia.bianchi")
    pages.append(browser.get("/libri/nuovo"))
    assert '<label for="f-code">Codice <span class="req">*</span></label>' in pages[-1].get_data(as_text=True)
    assert 'name="code" value="A016"' in pages[-1].get_data(as_text=True)  # A015 is in the pending request
    pages.append(browser.get("/richieste/mie"))
    assert "Codice A015" in page_text(pages[-1]) and "Dato Prima Dopo Codice A011 B001" in page_text(pages[-1])
    pages.append(browser.post(f"/libri/{os_book}/modifica", data.book_form(os_book, code="A001")))
    assert "Un altro libro ha già questo codice: «The Art of Computer Programming." in page_text(pages[-1])
    browser.logout()
    browser.login("admin")
    pages.append(browser.get("/richieste"))
    for name in ("Algoritmi e programmazione", "Modern Operating Systems"):
        pages.append(browser.post(f"/richieste/{data.request_id(name)}/approva"))
        assert "Richiesta approvata" in page_text(pages[-1]), name
    assert data.book_data(data.book("Algoritmi e programmazione"))["code"] == "A015"
    assert data.book_data(os_book)["code"] == "B001"
    pages += [browser.get(url) for url in ("/", "/ricerca", f"/libri/{os_book}")]
    for response in pages:
        assert not re.search(r"targ[ah]", response.get_data(as_text=True), re.IGNORECASE), response.request.path


def test_srv_5_nessuna_targa_nei_testi():
    """No text of the application (pages, messages, Excel, PDF) still says «targa»: the datum is the «codice»."""
    folder = Path(__file__).resolve().parent.parent / "clid"
    found = [f"{path.relative_to(folder)}:{number}"
             for path in sorted(folder.rglob("*")) if path.suffix in (".py", ".html", ".js", ".sql", ".css")
             for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
             if re.search(r"targ[ah]", line, re.IGNORECASE)]
    assert found == []


# The tables of the authors, curators and translators of version 1.2 (until 18/11/2026), as its schema.sql wrote them.
TABLES_1_2 = """
CREATE TABLE authors (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    last_name  TEXT NOT NULL CHECK (last_name <> ''),
    first_name TEXT,
    birth_date TEXT
);
CREATE TABLE book_authors (
    book_id   INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    author_id INTEGER NOT NULL REFERENCES authors (id),
    position  INTEGER NOT NULL,
    PRIMARY KEY (book_id, author_id)
);
"""
CURATORS_1_2 = """
CREATE TABLE curators (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);
CREATE TABLE translators (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
);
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
"""
# The people of the sample data that were curators and translators in version 1.2: the others were authors.
NOT_AUTHORS = ("Valli", "Conti", "Ferri", "Gallo", "Moretti")


def old_version(old, curators=None, translators=None):
    """Turn the sample database (connection `old`) into a database of version 1.2: authors, curators and
    translators in separate tables, curators and translators with only a name ({name: [titles of their books]});
    with curators=None, a database of the versions before curators and translators (before 16/11/2026). The
    deleted authors had the ids up to 40."""
    book = {row["title"]: row["id"] for row in old.execute("SELECT id, title FROM books")}
    authors = old.execute("SELECT * FROM people WHERE last_name NOT IN (?, ?, ?, ?, ?) ORDER BY id",
                          NOT_AUTHORS).fetchall()
    links = old.execute("SELECT book_id, person_id, position FROM book_authors").fetchall()
    requests = [dict(row) for row in old.execute("SELECT * FROM requests ORDER BY id")]
    next_request = old.execute("SELECT seq FROM sqlite_sequence WHERE name = 'requests'").fetchone()[0]
    for table in ("book_authors", "book_curators", "book_translators", "people", "requests"):
        old.execute(f"DROP TABLE {table}")
    old.execute("DELETE FROM sqlite_sequence WHERE name IN ('people', 'requests')")
    old.executescript(TABLES_1_2 + (CURATORS_1_2 if curators is not None else ""))
    old.executemany("INSERT INTO authors (id, last_name, first_name, birth_date) VALUES (?, ?, ?, ?)",
                    [tuple(row) for row in authors])
    old.execute("UPDATE sqlite_sequence SET seq = 40 WHERE name = 'authors'")
    old.executemany("INSERT INTO book_authors (book_id, author_id, position) VALUES (?, ?, ?)",
                    [tuple(row) for row in links])
    kinds = "'book', 'author', 'curator', 'translator'" if curators is not None else "'book', 'author'"
    old.execute(db.schema_statement("requests").replace("'book', 'person'", kinds))
    columns = list(requests[0])
    old.executemany(f"INSERT INTO requests ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})",
                    [[row[column] for column in columns] for row in requests])
    old.execute("UPDATE sqlite_sequence SET seq = ? WHERE name = 'requests'", (next_request,))
    for kind, names in (("curator", curators), ("translator", translators)):
        for number, (name, titles) in enumerate((names or {}).items(), start=1):
            old.execute(f"INSERT INTO {kind}s (id, name) VALUES (?, ?)", (number, name))
            old.executemany(f"INSERT INTO book_{kind}s (book_id, {kind}_id) VALUES (?, ?)",
                            [(book[title], number) for title in titles])


def add_request(old, username, operation, entity, target, name, data, status="pending"):
    old.execute("INSERT INTO requests (user_id, created_at, operation, entity, target_id, name, data, status) VALUES "
                "((SELECT id FROM users WHERE username = ?), '2026-11-17T10:00:00', ?, ?, ?, ?, ?, ?)",
                (username, operation, entity, target, name, json.dumps(data), status))


def dump(path):
    """All the rows of all the tables, and the next ids: to see that a second start changes nothing."""
    connection = db.connect(path)
    try:
        tables = [row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
        return {table: [tuple(row) for row in connection.execute(f"SELECT * FROM {table}")] for table in tables}
    finally:
        connection.close()


def test_srv_6_curatori_e_traduttori_nel_database_esistente(sample_database, tmp_path):
    """A database of the versions without curators and translators (before 16/11/2026): its authors become
    people, with the same ids and data; no other value changes, also in the pending requests."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)  # the database as the versions without curators and translators left it
    try:
        old.execute("DELETE FROM book_curators")
        old.execute("DELETE FROM book_translators")
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", code="B001", isbn=None,
                       original=None)
        del request["curators"], request["translators"]  # an addition asked before curators and translators existed
        old_version(old)
        add_request(old, "luca.neri", "add", "book", None, "Un libro chiesto prima", request)
        old.execute("UPDATE sqlite_sequence SET seq = 20 WHERE name = 'requests'")  # requests deleted before
        with pytest.raises(sqlite3.IntegrityError):  # the old table refuses the requests about a curator
            add_request(old, "luca.neri", "add", "curator", None, "Carlo Fontana", {})
        authors_before = [tuple(row) for row in old.execute("SELECT * FROM authors ORDER BY id")]
        links_before = [tuple(row) for row in old.execute("SELECT * FROM book_authors ORDER BY book_id, position")]
        books_before = [dict(row) for row in old.execute("SELECT * FROM books ORDER BY id")]
        requests_before = [dict(row) for row in old.execute("SELECT * FROM requests ORDER BY id")]
    finally:
        old.close()

    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    after_first_start = dump(path)
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    assert dump(path) == after_first_start
    data, browser = Data(app), Browser(app)
    assert [tuple(row) for row in data.all("SELECT * FROM people ORDER BY id")] == authors_before
    assert [tuple(row) for row in data.all("SELECT * FROM book_authors ORDER BY book_id, position")] == links_before
    assert [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")] == books_before
    assert [dict(row) for row in data.all("SELECT * FROM requests ORDER BY id")] == requests_before
    assert data.count("book_curators") == 0 and data.count("book_translators") == 0
    assert "'person'" in data.value("SELECT sql FROM sqlite_master WHERE name = 'requests'")
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'requests'") == 20  # ids are not used again
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'people'") == 40
    assert data.all("PRAGMA foreign_key_check") == []

    assert "Curatore(i) — Traduttore(i) — Codice A003" in browser.text(f"/libri/{book}")
    browser.login("giulia.bianchi")
    assert "Kernighan Brian W. 3" in browser.text("/dati/persone")
    browser.post("/dati/persone/nuovo", {"last_name": "Fontana", "first_name": "Carlo", "azione": "conferma"})
    assert data.value("SELECT MIN(id) FROM requests WHERE name = 'Fontana, Carlo'") == 21
    translator = browser.post("/libri/persona-nuova", {"last_name": "Neri", "first_name": "Anna"}).get_json()
    os_book = data.book("Modern Operating Systems")
    browser.post(f"/libri/{os_book}/modifica", {**data.book_form(os_book, translator=[translator["option"]["id"]]),
                                                "azione": "conferma"})
    browser.logout()
    browser.login("admin")
    assert "Curatore(i) — Traduttore(i) — Codice B001" in browser.text("/richieste")
    for row in data.all("SELECT id, name FROM requests WHERE status = 'pending' ORDER BY id"):
        page = page_text(browser.post(f"/richieste/{row['id']}/approva"))
        assert "Richiesta approvata" in page, (row["name"], page)
    assert data.count("requests", "status = 'pending'") == 0
    assert data.person("Fontana", "Carlo") > 40  # the ids of the deleted authors are not used again
    assert data.book_data(os_book)["translators"] == [data.person("Neri", "Anna")]
    assert data.book_data(data.book("Un libro chiesto prima"))["translators"] == []


def test_srv_8_persone_dalla_versione_1_2(sample_database, tmp_path):
    """A database of version 1.2, with authors, curators and translators in separate tables and the curators and
    translators with only a name: they all become people, without losing anything (asked by the user)."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        title = {row["title"]: row["id"] for row in old.execute("SELECT id, title FROM books")}
        java, reti, unix = title["Java. Fondamenti di programmazione"], title["Reti di calcolatori"], \
            title["The UNIX Programming Environment"]
        downey = old.execute("SELECT id FROM people WHERE last_name = 'Downey'").fetchone()[0]
        template = dict(books.load_data(old, title["Il linguaggio C"]), isbn=None, original=None)
        old_version(old, curators={"Giorgio Valli": ["Java. Fondamenti di programmazione", "Reti di calcolatori"],
                                   "Paola Conti": [], "Brian W. Kernighan": ["The UNIX Programming Environment"]},
                    translators={"Laura Ferri": ["Il linguaggio C", "Java. Fondamenti di programmazione"],
                                 "Marco Gallo": ["Java. Fondamenti di programmazione", "Reti di calcolatori"],
                                 "Francesca Moretti": [], "Giorgio Valli": ["Modern Operating Systems"],
                                 "De Luca, Maria": ["Basi di dati"], "Zanichelli": ["Think Python"]})
        # requests made with version 1.2 (curator 1 is Giorgio Valli, 2 Paola Conti; translator 1 is Laura Ferri,
        # 2 Marco Gallo)
        add_request(old, "luca.neri", "add", "curator", None, "Carlo Fontana", {"name": "Carlo Fontana"})
        add_request(old, "giulia.bianchi", "edit", "translator", 2, "Marco Gallo", {"name": "Marco A. Gallo"})
        add_request(old, "giulia.bianchi", "delete", "curator", 2, "Paola Conti", {})
        add_request(old, "sara.gialli", "add", "book", None, "Un libro curato",
                    dict(template, title="Un libro curato", code="B001", curators=[1, {"name": "Teresa Galli"}],
                         translators=[1]))
        add_request(old, "giulia.bianchi", "edit", "book", java, "Java. Fondamenti di programmazione",
                    {"translators": [2, {"name": "Anna Neri"}]})
        add_request(old, "giulia.bianchi", "edit", "author", downey, "Downey, Allen B.", {"birth_date": "1967-01-01"})
        add_request(old, "luca.neri", "add", "book", None, "Un libro senza curatore",
                    dict(template, title="Un libro senza curatore", code="B002", curators=[99], translators=[]))
        add_request(old, "giulia.bianchi", "add", "curator", None, "Giorgio Valli", {"name": "Giorgio Valli"},
                    status="approved")
        authors_before = [tuple(row) for row in old.execute("SELECT * FROM authors ORDER BY id")]
        links_before = [tuple(row) for row in old.execute("SELECT * FROM book_authors ORDER BY book_id, position")]
        books_before = [dict(row) for row in old.execute("SELECT * FROM books ORDER BY id")]
        requests_before = {row["id"]: dict(row) for row in old.execute("SELECT * FROM requests")}
        next_request = old.execute("SELECT seq FROM sqlite_sequence WHERE name = 'requests'").fetchone()[0]
    finally:
        old.close()

    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    after_first_start = dump(path)
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    assert dump(path) == after_first_start
    data, browser = Data(app), Browser(app)
    tables = {row[0] for row in data.all("SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert not tables & {"authors", "curators", "translators"} and "people" in tables
    assert data.all("PRAGMA foreign_key_check") == [] and data.value("PRAGMA integrity_check") == "ok"
    # the authors are the same, with the same ids; the books do not change
    assert [tuple(row) for row in data.all("SELECT * FROM people WHERE id <= 40 ORDER BY id")] == authors_before
    assert [tuple(row) for row in data.all("SELECT * FROM book_authors ORDER BY book_id, position")] == links_before
    assert [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")] == books_before
    # the curators and translators, with the rule: the last word is the surname, or "Cognome, Nome"; the same
    # surname and name are the same person (also an author); the ids of the deleted authors are not used
    converted = [tuple(row) for row in data.all("SELECT * FROM people WHERE id > 40 ORDER BY id")]
    assert converted == [(41, "Valli", "Giorgio", None), (42, "Conti", "Paola", None), (43, "Ferri", "Laura", None),
                         (44, "Gallo", "Marco", None), (45, "Moretti", "Francesca", None),
                         (46, "De Luca", "Maria", None), (47, "Zanichelli", None, None)]
    kernighan = data.person("Kernighan", "Brian W.")
    assert kernighan < 40 and data.count("people", "last_name = 'Kernighan'") == 1
    assert data.book_data(unix)["curators"] == [kernighan]
    assert data.book_data(java)["curators"] == [41] and data.book_data(java)["translators"] == [43, 44]
    assert data.book_data(data.book("Modern Operating Systems"))["translators"] == [41]  # curator and translator
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'requests'") == next_request
    pages = {f"/libri/{java}": "Curatore(i) Giorgio Valli Traduttore(i) Laura Ferri, Marco Gallo Codice A013",
             f"/libri/{reti}": "Curatore(i) Giorgio Valli Traduttore(i) Marco Gallo Codice A014",
             f"/libri/{unix}": "Curatore(i) Brian W. Kernighan Traduttore(i) — Codice A007",
             f"/libri/{data.book('Basi di dati')}": "Traduttore(i) Maria De Luca Codice A010",
             f"/libri/{data.book('Think Python')}": "Traduttore(i) Zanichelli Codice A008"}
    for url, text in pages.items():
        assert text in browser.text(url), url

    # the requests: about people, with the same data
    after = {row["id"]: dict(row) for row in data.all("SELECT * FROM requests")}
    assert set(after) == set(requests_before)
    changed = {}
    for request_id, row in after.items():
        before = requests_before[request_id]
        assert {key: value for key, value in row.items() if key not in ("entity", "target_id", "data")} == \
            {key: value for key, value in before.items() if key not in ("entity", "target_id", "data")}
        if row != before:
            changed[row["name"]] = (row["entity"], row["target_id"], json.loads(row["data"]))
    assert changed == {
        "Carlo Fontana": ("person", None, {"last_name": "Fontana", "first_name": "Carlo", "birth_date": None}),
        "Marco Gallo": ("person", 44, {"first_name": "Marco A."}),  # only what changes
        "Paola Conti": ("person", 42, {}),
        "Un libro curato": ("book", None, dict(json.loads(requests_before[max(
            i for i, r in requests_before.items() if r["name"] == "Un libro curato")]["data"]),
            curators=[41, {"last_name": "Galli", "first_name": "Teresa", "birth_date": None}], translators=[43])),
        "Java. Fondamenti di programmazione": ("book", java, {"translators": [
            44, {"last_name": "Neri", "first_name": "Anna", "birth_date": None}]}),
        "Downey, Allen B.": ("person", downey, {"birth_date": "1967-01-01"}),
        "Un libro senza curatore": ("book", None, dict(json.loads(requests_before[max(
            i for i, r in requests_before.items() if r["name"] == "Un libro senza curatore")]["data"]),
            curators=[0])),
        "Giorgio Valli": ("person", None, {"last_name": "Valli", "first_name": "Giorgio", "birth_date": None}),
    }

    browser.login("giulia.bianchi")
    page = browser.text("/richieste/mie")
    assert ("Modifica di una persona Marco Gallo Chiesta il 17/11/2026 alle 10:00 Ritira Dato Prima Dopo "
            "Nome Marco Marco A. Gli altri dati della persona non cambiano.") in page
    assert "Eliminazione di una persona Paola Conti" in page
    page = browser.text("/dati/persone")
    assert "Valli Giorgio 3" in page and "Zanichelli 1" in page and "De Luca Maria 1" in page
    browser.logout()
    browser.login("admin")
    assert "Curatore(i) Teresa Galli (persona nuova), Giorgio Valli Traduttore(i) Laura Ferri" in \
        browser.text("/richieste")
    for row in data.all("SELECT id, name FROM requests WHERE status = 'pending' ORDER BY id"):
        page = page_text(browser.post(f"/richieste/{row['id']}/approva"))
        if row["name"] == "Un libro senza curatore":  # it named a curator deleted before: as before, not approved
            assert "Un curatore scelto non esiste più" in page, page
        else:
            assert "Richiesta approvata" in page, (row["name"], page)
    assert data.person("Fontana", "Carlo") > 47 and data.person("Gallo", "Marco A.") == 44
    assert data.person("Conti", "Paola") is None
    assert data.value("SELECT birth_date FROM people WHERE id = ?", downey) == "1967-01-01"
    assert data.book_data(java)["translators"] == [44, data.person("Neri", "Anna")]
    assert data.book_data(data.book("Un libro curato"))["curators"] == [41, data.person("Galli", "Teresa")]


def test_srv_8_regola_per_i_nomi():
    """The rule that turns the name of a curator or translator of version 1.2 into a person."""
    rule = entities.person_from_name
    assert rule("Giorgio Valli") == {"last_name": "Valli", "first_name": "Giorgio", "birth_date": None}
    assert rule("  Anna   Maria  Neri ") == {"last_name": "Neri", "first_name": "Anna Maria", "birth_date": None}
    assert rule("De Luca, Maria") == {"last_name": "De Luca", "first_name": "Maria", "birth_date": None}
    assert rule("Zanichelli") == {"last_name": "Zanichelli", "first_name": None, "birth_date": None}
    assert rule("Valli,") == {"last_name": "Valli", "first_name": None, "birth_date": None}
    assert rule(", Mario") == {"last_name": ", Mario", "first_name": None, "birth_date": None}
    # a surname of more words without the comma: only the last word is the surname (to correct with «Modifica»)
    assert rule("Maria De Luca") == {"last_name": "Luca", "first_name": "Maria De", "birth_date": None}


# The tables of the people of version 1.3 (until 24/11/2026), as its schema.sql wrote them.
TABLES_1_3 = """
CREATE TABLE professionals (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    last_name  TEXT NOT NULL CHECK (last_name <> ''),
    first_name TEXT,
    birth_date TEXT                  -- YYYY-MM-DD
);
CREATE TABLE book_authors (
    book_id         INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    professional_id INTEGER NOT NULL REFERENCES professionals (id),
    position        INTEGER NOT NULL,
    PRIMARY KEY (book_id, professional_id)
);
CREATE TABLE book_curators (
    book_id         INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    professional_id INTEGER NOT NULL REFERENCES professionals (id),
    PRIMARY KEY (book_id, professional_id)
);
CREATE TABLE book_translators (
    book_id         INTEGER NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    professional_id INTEGER NOT NULL REFERENCES professionals (id),
    PRIMARY KEY (book_id, professional_id)
);
"""
OLD_NAME = re.compile(r"professionist|professional", re.IGNORECASE)


def version_1_3(old):
    """Turn the database of this version (connection `old`) into one of version 1.3, where the people were called
    professionals: the table, the columns of the links and the requests about people."""
    people = [tuple(row) for row in old.execute("SELECT * FROM people ORDER BY id")]
    links = {table: [tuple(row) for row in old.execute(f"SELECT * FROM {table} ORDER BY rowid")]
             for table in ("book_authors", "book_curators", "book_translators")}
    requests = [dict(row) for row in old.execute("SELECT * FROM requests ORDER BY id")]
    sequence = {row["name"]: row["seq"] for row in old.execute("SELECT * FROM sqlite_sequence")}
    for table in (*links, "people", "requests"):
        old.execute(f"DROP TABLE {table}")
    old.execute("DELETE FROM sqlite_sequence WHERE name IN ('people', 'requests')")
    old.executescript(TABLES_1_3)
    old.executemany("INSERT INTO professionals (id, last_name, first_name, birth_date) VALUES (?, ?, ?, ?)", people)
    for table, rows in links.items():
        old.executemany(f"INSERT INTO {table} VALUES ({', '.join('?' * len(rows[0]))})", rows)
    old.execute(db.schema_statement("requests").replace("'person'", "'professional'"))
    columns = list(requests[0])
    old.executemany(f"INSERT INTO requests ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})",
                    [[("professional" if column == "entity" and row[column] == "person" else row[column])
                      for column in columns] for row in requests])
    old.execute("DELETE FROM sqlite_sequence WHERE name IN ('professionals', 'requests')")
    old.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('professionals', 60)")  # people deleted before
    old.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('requests', ?)", (sequence["requests"] + 5,))


def test_srv_9_persone_dalla_versione_1_3(sample_database, tmp_path):
    """A database of version 1.3, where the people were called professionals: the names change in the database too,
    at the start; no value changes, also in the pending and concluded requests (asked by the user)."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    data, browser = Data(app), Browser(app)
    browser.login("giulia.bianchi")  # requests about people, made with version 1.3
    browser.post("/dati/persone/nuovo", {"last_name": "Hopper", "first_name": "Grace", "azione": "conferma"})
    browser.post(f"/dati/persone/{data.person('Gallo', 'Marco')}/modifica",
                 {"last_name": "Gallo", "first_name": "Marco A.", "azione": "conferma"})
    browser.post(f"/dati/persone/{data.person('Bianchi', 'Anna')}/elimina")
    author = browser.post("/libri/persona-nuova", {"last_name": "Martin", "first_name": "Robert C."}).get_json()
    form = data.new_book_form(title="Clean Code", isbn="", author=[author["option"]["id"]])
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    browser.logout()
    connection = db.connect(path)
    try:
        connection.execute("UPDATE requests SET status = 'approved', concluded_at = '2026-10-26T09:00:00' "
                           "WHERE name = 'Hopper, Grace'")  # a concluded request about a person
        version_1_3(connection)
        professionals_before = [tuple(row) for row in connection.execute("SELECT * FROM professionals ORDER BY id")]
        links_before = {table: [tuple(row) for row in connection.execute(f"SELECT * FROM {table} ORDER BY rowid")]
                        for table in ("book_authors", "book_curators", "book_translators")}
        books_before = [dict(row) for row in connection.execute("SELECT * FROM books ORDER BY id")]
        requests_before = [dict(row) for row in connection.execute("SELECT * FROM requests ORDER BY id")]
        next_request = connection.execute("SELECT seq FROM sqlite_sequence WHERE name = 'requests'").fetchone()[0]
    finally:
        connection.close()
    assert sum(row["entity"] == "professional" for row in requests_before) == 3

    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    after_first_start = dump(path)
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    assert dump(path) == after_first_start
    data, browser = Data(app), Browser(app)
    # the names in the database, as in schema.sql; the same values
    for table in ("people", "book_authors", "book_curators", "book_translators"):
        assert data.value("SELECT sql FROM sqlite_master WHERE name = ?", table) == db.schema_statement(table)[:-1]
    assert "'person'" in data.value("SELECT sql FROM sqlite_master WHERE name = 'requests'")
    assert not [row for row in data.all("SELECT name, sql FROM sqlite_master") if OLD_NAME.search(str(tuple(row)))]
    assert data.all("PRAGMA foreign_key_check") == [] and data.value("PRAGMA integrity_check") == "ok"
    assert [tuple(row) for row in data.all("SELECT * FROM people ORDER BY id")] == professionals_before
    for table, rows in links_before.items():
        assert [tuple(row) for row in data.all(f"SELECT * FROM {table} ORDER BY rowid")] == rows, table
    assert [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")] == books_before
    assert [dict(row) for row in data.all("SELECT * FROM requests ORDER BY id")] == [
        {**row, "entity": "person" if row["entity"] == "professional" else row["entity"]} for row in requests_before]
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'people'") == 60  # ids are not used again
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'requests'") == next_request
    assert data.count("sqlite_sequence", "name = 'professionals'") == 0

    pages = [browser.get(f"/libri/{data.book('Java. Fondamenti di programmazione')}")]
    assert ("Autore(i) Paul Deitel, Harvey Deitel Curatore(i) Giorgio Valli Traduttore(i) Laura Ferri, Marco Gallo"
            in page_text(pages[-1]))
    browser.login("giulia.bianchi")
    pages += [browser.get(url) for url in ("/dati/persone", "/richieste/mie", "/richieste/esiti", "/libri/nuovo")]
    assert "Persone" in page_text(pages[1]) and "Valli Giorgio 2" in page_text(pages[1])
    for text in ("Modifica di una persona Gallo, Marco", "Eliminazione di una persona Bianchi, Anna",
                 "Autore(i) Robert C. Martin (persona nuova)"):
        assert text in page_text(pages[2]), text
    assert "Aggiunta di una persona Hopper, Grace Chiesta il 27/10/2026 alle 12:00 Approvata il 26/10/2026" in \
        page_text(pages[3])
    browser.logout()
    browser.login("admin")
    pages.append(browser.get("/richieste"))
    for row in data.all("SELECT id, name FROM requests WHERE status = 'pending' AND user_id = ? ORDER BY id",
                        data.user("giulia.bianchi")):
        pages.append(browser.post(f"/richieste/{row['id']}/approva"))
        assert "Richiesta approvata" in page_text(pages[-1]), (row["name"], page_text(pages[-1]))
    assert data.person("Gallo", "Marco A.") is not None and data.person("Bianchi", "Anna") is None
    assert data.book_data(data.book("Clean Code"))["authors"] == [data.person("Martin", "Robert C.")]
    assert data.person("Martin", "Robert C.") > 60
    for response in pages:
        assert not OLD_NAME.search(response.get_data(as_text=True)), response.request.path
    # the Excel sheet and the PDF of all the books
    sheet = load_workbook(io.BytesIO(browser.get("/libri/excel").data)).active
    assert "Ferri, Laura" in str(list(sheet.values))
    assert not OLD_NAME.search(str(list(sheet.values)))
    pdf = " ".join(page.extract_text() for page in PdfReader(io.BytesIO(browser.get("/libri/pdf").data)).pages)
    assert "Ferri, Laura" in pdf and not OLD_NAME.search(pdf)


def test_srv_9_nome_vecchio_non_compare():
    """No text of the application (pages, messages, Excel, PDF, import) still says «professionista» or
    «professionisti»: the authors, curators and translators are chosen among the people. In the code, the old name
    is used only to update a database of version 1.3."""
    folder = Path(__file__).resolve().parent.parent / "clid"
    found = [f"{path.relative_to(folder)}:{number}"
             for path in sorted(folder.rglob("*")) if path.suffix in (".py", ".html", ".js", ".sql", ".css")
             for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
             if OLD_NAME.search(line) and (path.name != "db.py" or "professionist" in line.lower())]
    assert found == []


def test_srv_7_non_presente_al_momento_nel_database_esistente(sample_database, tmp_path):
    """A database where the special location is written with a small letter: it takes the new name, with the same id
    and the same books; nothing else changes."""
    path = old_database(sample_database, tmp_path / "minuscola",
                        "UPDATE locations SET name = 'non presente al momento' WHERE name = 'Non presente al momento'")
    connection = db.connect(path)
    try:
        locations_before = [dict(row) for row in connection.execute("SELECT * FROM locations ORDER BY id")]
        books_before = [dict(row) for row in connection.execute("SELECT * FROM books ORDER BY id")]
    finally:
        connection.close()
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    data = Data(app)
    expected = [{**row, "name": "Non presente al momento"} if row["name"] == "non presente al momento" else row
                for row in locations_before]
    assert [dict(row) for row in data.all("SELECT * FROM locations ORDER BY id")] == expected
    assert [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")] == books_before
    assert data.count("locations", "special = 1") == 2
    book = data.book("Computer Organization and Design")
    assert "Locazione Non presente al momento" in Browser(app).text(f"/libri/{book}")


def test_srv_10_stesso_isbn_nel_database_esistente(sample_database, tmp_path):
    """A database of version 1.4, where two books could not have the same ISBN, with a pending request for a book
    with the ISBN of a book of the catalogue (it could not be approved then): at the start the rule goes away and
    no value changes; the request can now be approved, after the warning of the possible duplicate."""
    path = old_database(sample_database, tmp_path / "versione-1-4",
                        "CREATE UNIQUE INDEX books_isbn ON books (replace(isbn, '-', '')) WHERE isbn IS NOT NULL")
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Introduction to Algorithms'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Introduction to Algorithms (seconda copia)", code="B001")
        add_request(old, "luca.neri", "add", "book", None, request["title"], request)
        with pytest.raises(sqlite3.IntegrityError):  # the old rule
            old.execute("UPDATE books SET isbn = '978-0-262-03384-8' WHERE title = 'Think Python'")
    finally:
        old.close()
    before = dump(path)
    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    assert dump(path) == before  # all the rows of all the tables, also the pending request
    data, browser = Data(app), Browser(app)
    assert data.value("SELECT COUNT(*) FROM sqlite_master WHERE name = 'books_isbn'") == 0
    browser.login("admin")
    request_id = data.request_id("Introduction to Algorithms (seconda copia)")
    page = browser.text(f"/richieste?approva={request_id}")
    assert "con lo stesso ISBN 978-0-262-03384-8), diverso solo per il titolo." in page
    assert "Richiesta approvata" in page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert data.count("books", "isbn = '978-0-262-03384-8'") == 2


def test_srv_1_orario_italiano(monkeypatch):
    monkeypatch.undo()  # the real clock, not the one fixed for the tests
    from zoneinfo import ZoneInfo
    italy = datetime.now(ZoneInfo("Europe/Rome")).replace(tzinfo=None)
    assert abs((clock.now() - italy).total_seconds()) < 5


def test_pdf_senza_caratteri_unicode():
    document = exporting._Pdf()
    document.has_unicode_font = False
    assert document.safe("2019/20–2022/23 — «Libro» l’autore…") == "2019/20-2022/23 - «Libro» l'autore..."


def test_srv_1_ingresso_wsgi(tmp_path):
    """PythonAnywhere starts the site from wsgi.py: behind its proxy, with the session cookie only over HTTPS."""
    sys.modules.pop("wsgi", None)  # imported now, with the instance folder of the test
    import wsgi
    assert wsgi.application.config["SESSION_COOKIE_SECURE"] is True
    assert wsgi.application.wsgi_app.__class__.__name__ == "ProxyFix"
    # the test does not open the real database (codice/instance), it would update it
    assert Path(wsgi.application.config["DATABASE"]) == tmp_path / "instance" / "clid.sqlite3"
