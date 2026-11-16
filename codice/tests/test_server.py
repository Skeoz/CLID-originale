"""SRV-1 (automated part): CLID on a server such as PythonAnywhere; SRV-2..SRV-5: update of an existing database."""
import json
import re
import shutil
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

import pytest

from clid import books, clock, create_app, db, exporting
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


def test_srv_6_curatori_e_traduttori_nel_database_esistente(sample_database, tmp_path):
    """A database of the version without curators and translators gets their tables, and its table of the requests
    accepts requests about them; no value changes, also in the pending requests."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)  # the database as the version without curators and translators left it
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", code="B001", isbn=None, original=None)
        del request["curators"], request["translators"]  # an addition asked before curators and translators existed
        old.execute("INSERT INTO requests (user_id, created_at, operation, entity, name, data) VALUES "
                    "((SELECT id FROM users WHERE username = 'luca.neri'), '2026-10-27T10:00:00', 'add', 'book', "
                    "'Un libro chiesto prima', ?)", (json.dumps(request),))
        for table in ("book_curators", "book_translators", "curators", "translators"):
            old.execute(f"DROP TABLE {table}")
        statement = db.schema_statement("requests")
        old_statement = statement.replace("'curator', 'translator', ", "")
        assert old_statement != statement
        old.execute(old_statement.replace("CREATE TABLE requests", "CREATE TABLE requests_old"))
        old.execute("INSERT INTO requests_old SELECT * FROM requests")
        old.execute("DROP TABLE requests")
        old.execute("ALTER TABLE requests_old RENAME TO requests")
        old.execute("DELETE FROM sqlite_sequence WHERE name LIKE 'requests%'")
        old.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('requests', 20)")  # requests deleted before
        with pytest.raises(sqlite3.IntegrityError):  # the old table refuses the requests about a curator
            old.execute("INSERT INTO requests (user_id, created_at, operation, entity, name, data) VALUES "
                        "(1, '2026-10-27T10:00:00', 'add', 'curator', 'Carlo Fontana', '{}')")
        books_before = [dict(row) for row in old.execute("SELECT * FROM books ORDER BY id")]
        requests_before = [dict(row) for row in old.execute("SELECT * FROM requests ORDER BY id")]
    finally:
        old.close()

    app = create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})
    create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True})  # a second start changes nothing
    data, browser = Data(app), Browser(app)
    assert [dict(row) for row in data.all("SELECT * FROM books ORDER BY id")] == books_before
    assert [dict(row) for row in data.all("SELECT * FROM requests ORDER BY id")] == requests_before
    for table in ("curators", "translators", "book_curators", "book_translators"):
        assert data.count(table) == 0, table
    assert "'curator', 'translator'" in data.value("SELECT sql FROM sqlite_master WHERE name = 'requests'")
    assert data.value("SELECT seq FROM sqlite_sequence WHERE name = 'requests'") == 20  # ids are not used again
    assert data.all("PRAGMA foreign_key_check") == []

    assert "Curatore(i) — Traduttore(i) — Codice A003" in browser.text(f"/libri/{book}")
    browser.login("giulia.bianchi")
    assert "Nessun dato." in browser.text("/dati/curatori") and "Nessun dato." in browser.text("/dati/traduttori")
    browser.post("/dati/curatori/nuovo", {"name": "Carlo Fontana", "azione": "conferma"})
    browser.post("/dati/traduttori/nuovo", {"name": "Teresa Galli", "azione": "conferma"})
    assert data.value("SELECT MIN(id) FROM requests WHERE name = 'Carlo Fontana'") == 21
    translator = browser.post("/libri/traduttore-nuovo", {"name": "Anna Neri"}).get_json()["option"]["id"]
    os_book = data.book("Modern Operating Systems")
    browser.post(f"/libri/{os_book}/modifica", {**data.book_form(os_book, translator=[translator]), "azione": "conferma"})
    browser.logout()
    browser.login("admin")
    assert "Un libro chiesto prima" in browser.text("/richieste")
    assert "Curatore(i) — Traduttore(i) — Codice B001" in browser.text("/richieste")
    for row in data.all("SELECT id, name FROM requests WHERE status = 'pending' ORDER BY id"):
        page = page_text(browser.post(f"/richieste/{row['id']}/approva"))
        assert "Richiesta approvata" in page, (row["name"], page)
    assert data.count("requests", "status = 'pending'") == 0
    assert data.curator("Carlo Fontana") and data.translator("Teresa Galli")
    assert data.book_data(os_book)["translators"] == [data.translator("Anna Neri")]
    assert data.book_data(data.book("Un libro chiesto prima"))["translators"] == []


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
