"""Changes of the interface asked after trying the application: UI-2 (button to go back), UI-3 (no suggestions
of the browser), UI-4 (password that can be shown), UI-5 (questions in a window in front of the page)."""
import re
from html import unescape
from pathlib import Path

from helpers import page_text

EXAMPLE = Path(__file__).resolve().parent.parent / "esempi" / "libri-da-importare.xlsx"


def assert_back(html, href, label):
    assert f'<p class="back-link"><a href="{href}">← {label}</a></p>' in html, (href, label)


def test_ui_2_pagina_iniziale_senza_bottone(browser):
    assert 'class="back-link"' not in browser.get("/").get_data(as_text=True)


def test_ui_2_bottone_indietro_visitatore(browser, data):
    book = data.book("Think Python")
    for url in (f"/libri/{book}", "/accedi", "/ricerca", "/libri", "/libri?q=python", "/pagina-che-non-esiste"):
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
        "/dati/autori": ("/", "Pagina iniziale"),
        "/dati/autori/nuovo": ("/dati/autori", "Autori"),
        f"/dati/autori/{author}/modifica": ("/dati/autori", "Autori"),
        "/dati/editori": ("/", "Pagina iniziale"),
        "/dati/editori/nuovo": ("/dati/editori", "Editori"),
        f"/dati/locazioni/{data.location('Deposito, armadio 1')}/modifica": ("/dati/locazioni", "Locazioni"),
        "/dati/tag": ("/", "Pagina iniziale"),
        "/dati/tag/nuovo": ("/dati/tag", "Tag"),
        "/richieste/mie": ("/", "Pagina iniziale"),
        "/richieste/esiti": ("/", "Pagina iniziale"),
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
        "/richieste": ("/", "Pagina iniziale"),
        "/richieste?contributore=giulia.bianchi": ("/richieste", "Tutte le richieste"),
        "/importa": ("/", "Pagina iniziale"),
        "/contributori": ("/", "Pagina iniziale"),
        "/contributori/nuovo": ("/contributori", "Contributori"),
        f"/contributori/{user}/email": ("/contributori", "Contributori"),
        f"/contributori/{user}/password": ("/contributori", "Contributori"),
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


def test_ui_2_dettaglio_dal_resoconto_dell_importazione(browser, data):
    """A book opened from the report of the import goes back to the home page, also after a search."""
    browser.login("admin")
    browser.get("/libri?q=python")
    response = browser.post("/importa", {"azione": "carica", "file": (EXAMPLE.open("rb"), "libri.xlsx")},
                            content_type="multipart/form-data")
    token = re.search(r'name="token" value="([0-9a-f]{32})"', response.get_data(as_text=True)).group(1)
    report = browser.post("/importa", {"azione": "conferma", "token": token}).get_data(as_text=True)
    book = data.book("Programmare in Python")
    assert f'<a href="/libri/{book}">Programmare in Python</a>' in report
    assert_back(browser.get(f"/libri/{book}").get_data(as_text=True), "/", "Pagina iniziale")


def test_ui_7_autori_non_ripetuti_nel_dettaglio(browser, data):
    """The authors are shown once, in the row «Autori», not also under the title."""
    response = browser.get(f"/libri/{data.book('Basi di dati')}")
    page = page_text(response)
    assert ("Basi di dati Autori Paolo Atzeni, Stefano Ceri, Stefano Paraboschi, Riccardo Torlone Codice A010 "
            "Edizione 5") in page
    assert page.count("Paolo Atzeni") == 1
    assert "featured-authors" not in response.get_data(as_text=True)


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
                       "/dati/tag/nuovo", "/account", f"/richieste/mie?ritira={data.request_id('Il linguaggio C')}",
                       f"/richieste/esiti?elimina={data.request_id('Apogeo', status='approved')}"]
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


def password_toggles(html):
    """UI-4: every password field has its «Mostra» button; returns how many fields there are."""
    fields = re.findall(r'<input id="([^"]+)" name="[^"]+" type="password"', html)
    for field in fields:
        button = (f'<button type="button" class="btn btn-outline password-toggle" data-password-toggle '
                  f'aria-controls="{field}" aria-label="Mostra la password" hidden>Mostra</button>')
        assert button in html, field
    return len(fields)


def test_ui_4_bottone_mostra_password(browser, other_browser, data):
    assert password_toggles(browser.get("/accedi").get_data(as_text=True)) == 1
    browser.login("giulia.bianchi")
    assert password_toggles(browser.get("/account").get_data(as_text=True)) == 3
    # also when the form is shown again with an error, with the passwords written
    html = browser.post("/account", {"current": "Prova.2026", "new": "corta", "repeat": "corta"}).get_data(as_text=True)
    assert password_toggles(html) == 3 and 'value="corta"' in html
    other_browser.login("admin")
    user = data.user("luca.neri")
    for url in ("/account", "/contributori/nuovo", f"/contributori/{user}/password"):
        assert password_toggles(other_browser.get(url).get_data(as_text=True)) >= 1, url


def window(html):
    """UI-5: the text of the window in front of the page; there is exactly one, with a button to cancel."""
    found = re.findall(r'<dialog class="modal[^"]*" data-modal .*?</dialog>', html, re.S)
    assert len(found) == 1, len(found)
    assert "data-modal-cancel" in found[0]
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", found[0])).split())


def test_ui_5_conferme_in_finestra(browser, other_browser, data):
    """Every question before an operation is in a window over the page the user comes from (the page is below)."""
    browser.login("giulia.bianchi")
    form, book = data.new_book_form(), data.book("The UNIX Programming Environment")
    book_page = '<h1 class="book-title">The UNIX Programming Environment</h1>'
    cases = [
        (browser.post("/libri/nuovo", form), 'id="book-form"',
         "Attenzione Possibile duplicato: nel catalogo c'è già «Python Crash Course»"),
        (browser.post("/libri/nuovo", {**form, "azione": "prosegui"}), 'id="book-form"',
         "Conferma Vuoi chiedere di inserire il libro «Python Crash Course» (2023)?"),
        (browser.get(f"/libri/{book}/elimina"), book_page,
         "Eliminazione di un libro Vuoi chiedere di eliminare il libro «The UNIX Programming Environment» (1984)?"),
        (browser.get(f"/dati/autori/{data.author('Bianchi', 'Anna')}/elimina"), "Bianchi",
         "Eliminazione di un autore Vuoi chiedere di eliminare l'autore «Bianchi, Anna»?"),
        (browser.get(f"/dati/editori/{data.publisher('Jackson Libri')}/elimina"), "Jackson Libri",
         "Eliminazione di un editore Vuoi chiedere di eliminare l'editore «Jackson Libri»?"),
        (browser.post("/dati/editori/nuovo", {"name": "oreilly media"}), 'id="named-form"',
         "Attenzione Esiste già un editore con un nome simile: «O'Reilly Media». Vuoi proseguire?"),
        (browser.get(f"/richieste/mie?ritira={data.request_id('Il linguaggio C')}"), "Le mie richieste",
         "Ritiro di una richiesta Vuoi ritirare la richiesta «Modifica di un libro: Il linguaggio C»?"),
        (browser.get(f"/richieste/esiti?elimina={data.request_id('Apogeo', status='approved')}"),
         '<a href="/richieste/esiti" class="active">Esiti</a>',
         "Eliminazione di una richiesta Vuoi eliminare la richiesta conclusa «Aggiunta di un editore: Apogeo»?"),
        (browser.post("/account", {"current": "Prova.2026", "new": "Nuova.Password1", "repeat": "Nuova.Password1"}),
         'id="password-form"', "Conferma Vuoi cambiare la tua password?"),
    ]
    other_browser.login("admin")
    user, tag = data.user("luca.neri"), data.tag("Sicurezza informatica")
    upload = {"azione": "carica", "file": (EXAMPLE.open("rb"), "libri-da-importare.xlsx")}
    cases += [
        (other_browser.get(f"/richieste?approva={data.request_id('Zanichelli')}"), "Richieste in attesa",
         "Approvazione di una richiesta Vuoi approvare la richiesta di sara.gialli «Aggiunta di un editore: "
         "Zanichelli»?"),
        (other_browser.get(f"/richieste?rifiuta={data.request_id('Rust')}"), "Richieste in attesa",
         "Rifiuto di una richiesta Vuoi rifiutare la richiesta di luca.neri «Aggiunta di un tag: Rust»? luca.neri "
         "vedrà l'esito e il messaggio in «Le mie richieste». Messaggio per il contributore (facoltativo)"),
        (other_browser.get(f"/contributori/{user}/disattiva"), '<h1 class="page-title">Contributori</h1>',
         "Disattivazione di un contributore Vuoi disattivare luca.neri?"),
        (other_browser.get(f"/contributori/{user}/password"), 'id="password-form"', None),
        (other_browser.post(f"/contributori/{user}/password", {"password": "Ciao.Luca1"}), 'id="password-form"',
         "Conferma Vuoi reimpostare la password di luca.neri?"),
        (other_browser.post("/contributori/nuovo", {"username": "paolo.blu", "email": "paolo.blu@example.it",
                                                    "password": "Libri.2026"}), 'id="contributor-form"',
         "Conferma Vuoi creare il contributore «paolo.blu» (paolo.blu@example.it)?"),
        (other_browser.get(f"/tag/{tag}/elimina"), 'id="rename-form"',
         "Eliminazione di un tag Vuoi eliminare il tag «Sicurezza informatica»?"),
        (other_browser.post(f"/tag/{data.tag('Unix e Linux')}", {"operazione": "rinomina", "name": "Unix e GNU/Linux"}),
         'id="rename-form"', "Conferma Vuoi rinominare il tag «Unix e Linux» in «Unix e GNU/Linux»?"),
        (other_browser.post("/importa", upload, content_type="multipart/form-data"), "Importa da Excel",
         "Importazione da Excel Vuoi importare le 8 righe del file «libri-da-importare.xlsx»?"),
    ]
    for response, page_below, question in cases:
        html = response.get_data(as_text=True)
        assert page_below in html, page_below
        assert 'class="alert alert-warning"' not in html  # no question left in the page
        if question is None:  # a form before it is sent: no window yet
            assert "<dialog" not in html
        else:
            assert window(html).startswith(question), (question, window(html))
    # the messages of a done operation and of an error stay at the top of the page
    page = browser.post(f"/libri/{book}/elimina").get_data(as_text=True)
    assert 'class="alert alert-success"' in page and "<dialog" not in page
    page = browser.post("/dati/editori/nuovo", {"name": "Pearson"}).get_data(as_text=True)
    assert "Esiste già un editore con questo nome." in page and "<dialog" not in page


# --- Last changes asked by the user ------------------------------------------------------------------------

def test_ui_8_ricerca_per_testo(browser, data):
    """The box to search a text in the selected books is called «Ricerca per testo», like «Ricerca per condizioni»."""
    browser.login("giulia.bianchi")  # the contributor sees every page of a visitor and more
    for url in ("/libri", "/libri?q=python", "/"):
        assert "Cerca per testo" not in browser.text(url), url
    page = browser.text("/libri?q=python")
    assert "Ricerca per testo «python» Modifica la ricerca" in page
    assert "Ricerca per testo Cerca" in browser.text("/libri")


def test_ui_12_ricerca_per_testo_una_sola_volta(browser, data):
    """After a search with a text, «Ricerca per testo» is shown once: the summary, without the box to search."""
    for url in ("/libri?q=p", f"/libri?q=python&richiesto={data.tag('Università')}"):
        html = browser.get(url).get_data(as_text=True)
        page = page_text(browser.get(url))
        assert page.count("Ricerca per testo") == 1, url
        assert 'class="card text-search"' not in html and 'class="summary-row summary-only"' in html
        assert "Modifica la ricerca" in page
    assert "Ricerca per tag +Università" in browser.text(f"/libri?q=python&richiesto={data.tag('Università')}")
    for url in (f"/libri?richiesto={data.tag('Reti')}", "/libri?lingua=italiano", "/libri"):
        html = browser.get(url).get_data(as_text=True)
        assert 'class="card text-search"' in html and 'class="summary-row"' in html, url
        assert page_text(browser.get(url)).count("Ricerca per testo") == 1, url


def test_ui_10_ricerca_per_tag(browser):
    """The search by tags on the home page is called «Ricerca per tag», like the other searches."""
    page = browser.text("/")
    assert "Cerca per tag" not in page
    assert "Ricerca per tag Accanto a ogni tag scegli + se è richiesto" in page


def test_ui_9_inserisci_libro_come_le_altre_voci(browser):
    """«Inserisci libro» is a menu item like the others: no special style, highlighted only on its own page."""
    browser.login("giulia.bianchi")
    html = browser.get("/").get_data(as_text=True)
    assert '<a href="/libri/nuovo" class="">Inserisci libro</a>' in html
    assert "menu-cta" not in html and "+ Inserisci libro" not in html
    assert '<a href="/libri/nuovo" class="active">Inserisci libro</a>' in browser.get("/libri/nuovo").get_data(
        as_text=True)


def test_ui_11_dopo_una_richiesta_si_resta_dove_si_e(browser, data):
    """After every request the contributor stays where they were working, with the message of the request;
    the requests are in «Le mie richieste» (asked by the user: never sent to the page of the requests)."""
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    cases = [  # address, form, where the contributor stays
        ("/libri/nuovo", data.new_book_form(title="Un libro nuovo", isbn=""), "/libri/nuovo"),
        (f"/libri/{book}/modifica", data.book_form(book, notes="Copia con dedica"), f"/libri/{book}"),
        ("/dati/autori/nuovo", {"last_name": "Hopper", "first_name": "Grace", "birth_date": ""}, "/dati/autori"),
        (f"/dati/autori/{data.author('Bianchi', 'Anna')}/modifica",
         {"last_name": "Bianchi", "first_name": "Anna Maria", "birth_date": ""}, "/dati/autori"),
        (f"/dati/autori/{data.author('Bianchi', 'Anna')}/elimina", {}, "/dati/autori"),
        ("/dati/editori/nuovo", {"name": "Hoepli"}, "/dati/editori"),
        (f"/dati/editori/{data.publisher('Jackson Libri')}/modifica", {"name": "Jackson"}, "/dati/editori"),
        (f"/dati/editori/{data.publisher('Green Tea Press')}/elimina", {}, "/dati/editori"),
        ("/dati/donatori/nuovo", {"name": "Anna Verdi"}, "/dati/donatori"),
        (f"/dati/donatori/{data.donor('Mario Rossi')}/modifica", {"name": "Mario Rossi jr"}, "/dati/donatori"),
        (f"/dati/donatori/{data.donor('Mario Rossi')}/elimina", {}, "/dati/donatori"),
        ("/dati/locazioni/nuovo", {"name": "Sala lettura, scaffale C1"}, "/dati/locazioni"),
        (f"/dati/locazioni/{data.location('Deposito, armadio 1')}/modifica", {"name": "Deposito, armadio 3"},
         "/dati/locazioni"),
        (f"/dati/locazioni/{data.location('Deposito, armadio 1')}/elimina", {}, "/dati/locazioni"),
        ("/dati/tag/nuovo", {"name": "Go", "kind": "argomento", "parent": [data.tag("Programmazione")]}, "/dati/tag"),
    ]
    for count, (url, form, place) in enumerate(cases, start=8):
        response = browser.post(url, {**form, "azione": "conferma"}, follow=False)
        assert response.status_code == 302 and response.location == place, (url, response.location)
        assert "Richiesta registrata:" in page_text(browser.get(place)), url
        assert data.count("requests") == count, url
    assert browser.text("/richieste/mie").count("Ritira") == 2 + len(cases)
