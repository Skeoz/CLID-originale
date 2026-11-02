"""SRV-1 (automated part): CLID on a server such as PythonAnywhere."""
import shutil
from datetime import datetime

from clid import clock, create_app, exporting
from clid.views import auth
from helpers import ADMIN_PASSWORD, Browser, page_text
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
