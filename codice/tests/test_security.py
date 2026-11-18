"""Security checks (not requirements, but always guaranteed) and RNF-01 (Italian interface)."""
import io

from openpyxl import load_workbook

from clid import db
from clid.views import auth
from helpers import page_text

CONTRIBUTOR_PAGES = ["/libri/nuovo", "/dati/professionisti", "/dati/editori/nuovo", "/dati/tag", "/richieste/mie"]
ADMIN_PAGES = ["/tag", "/richieste", "/importa", "/contributori", "/contributori/nuovo"]


def test_visitatore_deve_fare_il_login(browser):
    for url in CONTRIBUTOR_PAGES + ADMIN_PAGES + ["/account"]:
        response = browser.get(url, follow=False)
        assert response.status_code == 302 and "/accedi" in response.headers["Location"], url


def test_ogni_ruolo_solo_le_sue_pagine(browser, other_browser):
    browser.login("giulia.bianchi")
    for url in ADMIN_PAGES:
        assert browser.get(url).status_code == 403, url
    other_browser.login("admin")
    for url in CONTRIBUTOR_PAGES:
        assert other_browser.get(url).status_code == 403, url


def test_richieste_di_altri_contributori(browser, data):
    browser.login("giulia.bianchi")
    rust = data.request_id("Rust")  # a request of luca.neri
    assert browser.post(f"/richieste/{rust}/ritira").status_code == 404
    assert "Rust" not in browser.text(f"/richieste/mie?ritira={rust}")
    assert data.request_id("Rust") == rust


def test_moduli_senza_token_rifiutati(app, data):
    client = app.test_client()
    response = client.post("/accedi", data={"username": "admin", "password": "Admin.Pass1"})
    assert response.status_code == 400
    assert "La richiesta non è valida" in page_text(response)
    with client.session_transaction() as session:
        session["csrf"] = "giusto"
    assert client.post("/accedi", data={"username": "admin", "password": "Admin.Pass1",
                                        "csrf_token": "sbagliato"}).status_code == 400


def test_password_salvate_solo_come_hash(data):
    for row in data.all("SELECT password_hash FROM users"):
        assert "Prova.2026" not in row[0] and "Admin.Pass1" not in row[0]
        assert row[0].startswith(("scrypt:", "pbkdf2:"))


def test_testi_degli_utenti_non_diventano_codice(app, browser, data):
    connection = db.connect(app.config["DATABASE"])
    connection.execute("UPDATE books SET title = ? WHERE title = 'Think Python'", ("<script>alert(1)</script>",))
    connection.close()
    html = browser.get("/libri?q=").get_data(as_text=True)
    assert "<script>alert(1)</script>" not in html and "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    browser.login("giulia.bianchi")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert "<script>alert(1)</script>" not in html  # also inside the options of the form
    name = '"><img src=x onerror=alert(1)>'
    response = browser.post("/dati/editori/nuovo", {"name": name})
    assert "<img src=x" not in response.get_data(as_text=True)
    # also a new publisher of a book (RF-15), shown again in the form and in the requests
    option = browser.post("/libri/editore-nuovo", {"name": name}).get_json()["option"]
    form = data.new_book_form(title="Libro di prova", isbn="", publisher=option["id"])
    html = browser.post("/libri/nuovo", form).get_data(as_text=True)
    assert "<img src=x" not in html and "&lt;img src=x" in html
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    html = browser.get("/richieste/mie").get_data(as_text=True)
    assert "<img src=x" not in html and "&lt;img src=x" in html
    # also new professionals of a book (RF-15), in their fields and in the requests
    curator = browser.post("/libri/professionista-nuovo", {"last_name": name}).get_json()["option"]
    translator = browser.post("/libri/professionista-nuovo", {"last_name": "Neri", "first_name": name}).get_json()
    form = data.new_book_form(title="Libro curato", code="A016", isbn="", curator=[curator["id"]],
                              translator=[translator["option"]["id"]])
    html = browser.post("/libri/nuovo", form).get_data(as_text=True)
    assert "<img src=x" not in html and html.count("&lt;img src=x") >= 2
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    html = browser.get("/richieste/mie").get_data(as_text=True)
    assert "<img src=x" not in html and "&lt;img src=x onerror=alert(1)&gt; (professionista nuovo)" in html
    # in the message of the request and in «Gestione Dati» → «Professionisti», after the approval
    html = browser.post("/dati/professionisti/nuovo", {"last_name": name, "azione": "conferma"}).get_data(as_text=True)
    assert "<img src=x" not in html and "&lt;img src=x" in html
    browser.logout()
    browser.login("admin")
    browser.post(f"/richieste/{data.request_id(name)}/approva")
    browser.logout()
    browser.login("giulia.bianchi")
    html = browser.get("/dati/professionisti").get_data(as_text=True)
    assert "<img src=x" not in html and "&lt;img src=x" in html
    # also in the windows of the questions (UI-5)
    html = browser.get(f"/libri/{data.book('<script>alert(1)</script>')}/elimina").get_data(as_text=True)
    assert "data-modal" in html and "<script>alert(1)</script>" not in html
    browser.post("/dati/editori/nuovo", {"name": name, "azione": "conferma"})
    html = browser.get(f"/richieste/mie?ritira={data.request_id(name)}").get_data(as_text=True)
    assert "data-modal" in html and "<img src=x" not in html and "&lt;img src=x" in html


def test_excel_senza_formule(app, browser):
    connection = db.connect(app.config["DATABASE"])
    connection.execute("UPDATE books SET title = '=HYPERLINK(\"http://example.com\")' WHERE title = 'Think Python'")
    connection.close()
    sheet = load_workbook(io.BytesIO(browser.get("/libri/excel?q=hyperlink").data)).active
    assert sheet["B2"].data_type == "s"
    assert sheet["B2"].value == '=HYPERLINK("http://example.com")'


def test_troppi_tentativi_di_login(browser):
    for _ in range(auth.MAX_FAILURES):
        assert "Username o password sbagliati." in page_text(browser.login("giulia.bianchi", "Sbagliata.0"))
    page = page_text(browser.login("giulia.bianchi"))
    assert "Troppi tentativi di accesso sbagliati. Riprova tra qualche minuto." in page
    assert "Le mie richieste" not in page


def test_intestazioni_di_sicurezza(browser):
    response = browser.get("/")
    assert "frame-ancestors 'none'" in response.headers["Content-Security-Policy"]
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["Cache-Control"] == "no-store"


def test_cambio_password_chiude_le_altre_sessioni(browser, other_browser):
    browser.login("giulia.bianchi")
    other_browser.login("giulia.bianchi")
    browser.post("/account", {"current": "Prova.2026", "new": "Nuova.Password1", "repeat": "Nuova.Password1",
                              "azione": "conferma"})
    assert "giulia.bianchi · contributore" in browser.text("/")
    assert "giulia.bianchi · contributore" not in other_browser.text("/")


def test_uscita_solo_con_il_modulo(browser):
    browser.login("giulia.bianchi")
    assert browser.get("/esci").status_code == 405
    assert "giulia.bianchi · contributore" in browser.text("/")


def test_rnf01_1_italiano(browser, other_browser, data):
    pages = ["/", "/libri?q=", "/ricerca", f"/libri/{data.book('Think Python')}", "/accedi"]
    browser.login("giulia.bianchi")
    pages_contributor = ["/libri/nuovo", "/dati/professionisti", "/dati/editori", "/dati/tag/nuovo", "/richieste/mie",
                         "/account"]
    other_browser.login("admin")
    pages_admin = ["/tag", f"/tag/{data.tag('Python')}", "/richieste", "/importa", "/contributori",
                   "/contributori/nuovo"]
    for client, urls in ((browser, pages + pages_contributor), (other_browser, pages_admin)):
        for url in urls:
            html = client.get(url).get_data(as_text=True)
            assert '<html lang="it">' in html, url
            for english in (">Search<", ">Login<", ">Logout<", ">Submit<", ">Cancel<", ">Delete<", ">Edit<"):
                assert english not in html, (url, english)
    response = browser.get("/pagina-che-non-esiste")
    assert response.status_code == 404 and "Pagina non trovata" in page_text(response)


def test_link_senza_parametri_speciali(browser):
    html = browser.get("/libri?q=python&_external=1&_scheme=javascript&_anchor=x").get_data(as_text=True)
    assert "javascript" not in html and "_external" not in html and "_anchor" not in html
    assert 'href="/libri?q=python&amp;ordine=anno&amp;verso=asc"' in html
