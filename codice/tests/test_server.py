"""SRV-1 (automated part): CLID on a server such as PythonAnywhere; SRV-2..SRV-4: update of an existing database."""
import json
import shutil
from datetime import datetime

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
    """A database created before the year of writing (and the plate) existed gets the new columns at the start;
    its data stay."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", isbn=None, original=None)
        del request["written_year"], request["plate"]  # an addition asked before the year of writing existed
        old.execute("DROP INDEX books_plate")
        old.execute("ALTER TABLE books DROP COLUMN plate")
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
    assert Data(app).book_data(Data(app).book("Un libro chiesto prima"))["plate"] == "A015"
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
        ("Archivio digitale",), ("non presente al momento",)]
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


def test_srv_4_targhe_nel_database_esistente(sample_database, tmp_path):
    """A database created before plates existed: every book gets one, in the order the books were inserted."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", isbn=None, original=None)
        del request["plate"]  # an addition asked before plates existed
        old.execute("DROP INDEX books_plate")
        old.execute("ALTER TABLE books DROP COLUMN plate")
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
    assert [row.pop("plate") for row in after] == [f"A{number:03d}" for number in range(1, 15)]
    assert after == before  # the other data do not change
    assert data.count("sqlite_master", "type = 'index' AND name = 'books_plate'") == 1  # plates stay unique
    browser = Browser(app)
    assert "Targa A003 Edizione 2" in browser.text(f"/libri/{book}")
    browser.login("admin")
    assert "Targa — Edizione 2 Anno di pubblicazione 2004" in browser.text("/richieste")
    request_id = data.request_id("Un libro chiesto prima")
    assert "è stato inserito nel catalogo" in page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert data.book_data(data.book("Un libro chiesto prima"))["plate"] == "A015"  # the first free plate
    browser.logout()
    browser.login("giulia.bianchi")
    assert 'name="plate" value="A016"' in browser.get("/libri/nuovo").get_data(as_text=True)


def test_srv_1_orario_italiano(monkeypatch):
    monkeypatch.undo()  # the real clock, not the one fixed for the tests
    from zoneinfo import ZoneInfo
    italy = datetime.now(ZoneInfo("Europe/Rome")).replace(tzinfo=None)
    assert abs((clock.now() - italy).total_seconds()) < 5


def test_pdf_senza_caratteri_unicode():
    document = exporting._Pdf()
    document.has_unicode_font = False
    assert document.safe("2019/20–2022/23 — «Libro» l’autore…") == "2019/20-2022/23 - «Libro» l'autore..."


def test_srv_1_ingresso_wsgi():
    """PythonAnywhere starts the site from wsgi.py: behind its proxy, with the session cookie only over HTTPS."""
    import wsgi
    assert wsgi.application.config["SESSION_COOKIE_SECURE"] is True
    assert wsgi.application.wsgi_app.__class__.__name__ == "ProxyFix"
