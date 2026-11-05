"""SRV-1 (automated part): CLID on a server such as PythonAnywhere; SRV-2: update of an existing database."""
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
    """A database created before the year of writing existed gets the new column at the start; its data stay."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    old = db.connect(path)
    try:
        book = old.execute("SELECT id FROM books WHERE title = 'Il linguaggio C'").fetchone()[0]
        request = dict(books.load_data(old, book), title="Un libro chiesto prima", isbn=None, original=None)
        del request["written_year"]  # an addition asked before the year of writing existed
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
    browser.logout()
    browser.login("giulia.bianchi")
    form = Data(app).book_form(book, written_year="1988")
    assert "Anno di scrittura — 1988" in page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}))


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
