"""UI-2: every page except the home page has a button to go back (asked by the user after trying the application)."""
import re
from pathlib import Path

from helpers import page_text

EXAMPLE = Path(__file__).resolve().parent.parent / "esempi" / "libri-da-importare.xlsx"


def assert_back(html, href, label):
    assert f'<p class="back-link"><a href="{href}">← {label}</a></p>' in html, (href, label)


def test_ui_2_pagina_iniziale_senza_bottone(browser):
    assert 'class="back-link"' not in browser.get("/").get_data(as_text=True)


def test_ui_2_bottone_indietro_visitatore(browser, data):
    book = data.book("Think Python")
    for url in (f"/libri/{book}", "/accedi", "/ricerca", "/libri?q=python", "/pagina-che-non-esiste"):
        assert_back(browser.get(url).get_data(as_text=True), "/", "Pagina iniziale")
    browser.get("/libri?q=python")  # after a search the detail goes back to the selected books
    assert_back(browser.get(f"/libri/{book}").get_data(as_text=True), "/libri?q=python", "Libri selezionati")


def test_ui_2_bottone_indietro_contributore(browser, data):
    browser.login("giulia.bianchi")
    book, author = data.book("The UNIX Programming Environment"), data.author("Bianchi", "Anna")
    expected = {
        "/account": ("/", "Pagina iniziale"),
        "/libri/nuovo": ("/", "Pagina iniziale"),
        f"/libri/{book}/modifica": (f"/libri/{book}", "Dettaglio del libro"),
        f"/libri/{book}/elimina": (f"/libri/{book}", "Dettaglio del libro"),
        "/dati/autori": ("/", "Pagina iniziale"),
        "/dati/autori/nuovo": ("/dati/autori", "Autori"),
        f"/dati/autori/{author}/modifica": ("/dati/autori", "Autori"),
        f"/dati/autori/{author}/elimina": ("/dati/autori", "Autori"),
        "/dati/editori": ("/", "Pagina iniziale"),
        "/dati/editori/nuovo": ("/dati/editori", "Editori"),
        f"/dati/donatori/{data.donor('Mario Rossi')}/elimina": ("/dati/donatori", "Donatori"),
        f"/dati/locazioni/{data.location('Deposito, armadio 1')}/modifica": ("/dati/locazioni", "Locazioni"),
        "/dati/tag": ("/", "Pagina iniziale"),
        "/dati/tag/nuovo": ("/dati/tag", "Tag"),
        "/richieste/mie": ("/", "Pagina iniziale"),
    }
    for url, (href, label) in expected.items():
        assert_back(browser.get(url).get_data(as_text=True), href, label)
    # also when the form is shown again with a message
    html = browser.post("/dati/editori/nuovo", {"name": "Pearson"}).get_data(as_text=True)
    assert_back(html, "/dati/editori", "Editori")


def test_ui_2_bottone_indietro_amministratore(browser, data):
    browser.login("admin")
    tag, user, book = data.tag("Sicurezza informatica"), data.user("luca.neri"), data.book("Think Python")
    expected = {
        "/tag": ("/", "Pagina iniziale"),
        f"/tag/{tag}": ("/tag", "Tutti i tag"),
        f"/tag/{tag}/elimina": (f"/tag/{tag}", "Tag Sicurezza informatica"),
        "/richieste": ("/", "Pagina iniziale"),
        "/richieste?contributore=giulia.bianchi": ("/richieste", "Tutte le richieste"),
        "/importa": ("/", "Pagina iniziale"),
        "/contributori": ("/", "Pagina iniziale"),
        "/contributori/nuovo": ("/contributori", "Contributori"),
        f"/contributori/{user}/email": ("/contributori", "Contributori"),
        f"/contributori/{user}/password": ("/contributori", "Contributori"),
        f"/contributori/{user}/disattiva": ("/contributori", "Contributori"),
        f"/libri/{book}/evidenza": (f"/libri/{book}", "Dettaglio del libro"),
        "/account": ("/", "Pagina iniziale"),
    }
    for url, (href, label) in expected.items():
        assert_back(browser.get(url).get_data(as_text=True), href, label)
    response = browser.post("/importa", {"azione": "carica", "file": (EXAMPLE.open("rb"), "libri.xlsx")},
                            content_type="multipart/form-data")
    token = re.search(r'name="token" value="([0-9a-f]{32})"', response.get_data(as_text=True)).group(1)
    report = browser.post("/importa", {"azione": "conferma", "token": token})
    assert "Resoconto dell'importazione" in page_text(report)
    assert_back(report.get_data(as_text=True), "/importa", "Importa da Excel")


NOT_TEXT = {"hidden", "checkbox", "radio", "file"}


def assert_no_browser_suggestions(html, url):
    """UI-3: forms, text fields and text areas ask the browser not to propose what was typed before."""
    for tag in re.findall(r"<form\b[^>]*>", html):
        assert 'autocomplete="off"' in tag, (url, tag)
    for tag in re.findall(r"<input\b[^>]*>", html):
        kind = re.search(r'\btype="([^"]+)"', tag)
        if kind and kind.group(1) in NOT_TEXT:
            continue
        if kind and kind.group(1) == "password":  # the browser's password manager decides
            assert re.search(r'autocomplete="(current|new)-password"', tag), (url, tag)
            continue
        assert 'autocomplete="off"' in tag, (url, tag)
    for tag in re.findall(r"<textarea\b[^>]*>", html):
        assert 'autocomplete="off"' in tag, (url, tag)


def test_ui_3_niente_suggerimenti_del_browser(browser, other_browser, data):
    book, user = data.book("Think Python"), data.user("luca.neri")
    pages = {browser: ["/", "/libri?q=python", "/ricerca", "/accedi", f"/libri/{book}"]}
    browser.login("giulia.bianchi")
    pages[browser] += ["/libri/nuovo", f"/libri/{book}/modifica", "/dati/autori/nuovo", "/dati/editori/nuovo",
                       "/dati/tag/nuovo", "/account", f"/richieste/mie?ritira={data.request_id('Il linguaggio C')}"]
    other_browser.login("admin")
    pages[other_browser] = [f"/tag/{data.tag('Python')}", "/importa", "/contributori/nuovo",
                            f"/contributori/{user}/email", f"/contributori/{user}/password",
                            f"/richieste?rifiuta={data.request_id('Rust')}", "/account"]
    checked = 0
    for client, urls in pages.items():
        for url in urls:
            html = client.get(url).get_data(as_text=True)
            assert_no_browser_suggestions(html, url)
            checked += len(re.findall(r"<(?:input|textarea)\b", html))
    assert checked > 100
