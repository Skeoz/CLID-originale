"""Changes of the interface asked after trying the application: UI-2 (button to go back), UI-3 (no suggestions
of the browser), UI-4 (password that can be shown), UI-5 (questions in a window in front of the page)...;
RF-44 (information about the application), RNF-03 (names of the data of a book) and RNF-04 (who created the
application, with which tool, and the version)."""
import io
import re
from html import unescape
from pathlib import Path

from openpyxl import load_workbook
from pypdf import PdfReader

from clid import about
from clid.exporting import COLUMNS
from helpers import info_window_removed, page_text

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
    book, person = data.book("The UNIX Programming Environment"), data.person("Bianchi", "Anna")
    expected = {
        "/account": ("/", "Pagina iniziale"),
        "/libri/nuovo": ("/", "Pagina iniziale"),
        f"/libri/{book}/modifica": (f"/libri/{book}", "Dettaglio del libro"),
        "/dati/persone": ("/", "Pagina iniziale"),
        "/dati/persone/nuovo": ("/dati/persone", "Persone"),
        f"/dati/persone/{person}/modifica": ("/dati/persone", "Persone"),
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
    """The authors are shown once, in the row «Autore(i)», not also under the title."""
    response = browser.get(f"/libri/{data.book('Basi di dati')}")
    page = page_text(response)
    assert ("Basi di dati Autore(i) Paolo Atzeni, Stefano Ceri, Stefano Paraboschi, Riccardo Torlone Curatore(i) — "
            "Traduttore(i) — Codice A010 Edizione 5") in page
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
    pages[browser] += ["/libri/nuovo", f"/libri/{book}/modifica", "/dati/persone/nuovo", "/dati/editori/nuovo",
                       "/dati/tag/nuovo", "/account", f"/richieste/mie?ritira={data.request_id('Il linguaggio C')}",
                       f"/richieste/esiti?elimina={data.request_id('Apogeo', status='approved')}",
                       "/richieste/esiti?elimina=tutte"]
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
        (browser.get(f"/dati/persone/{data.person('Bianchi', 'Anna')}/elimina"), "Bianchi",
         "Eliminazione di una persona Vuoi chiedere di eliminare la persona «Bianchi, Anna»?"),
        (browser.get(f"/dati/editori/{data.publisher('Jackson Libri')}/elimina"), "Jackson Libri",
         "Eliminazione di un editore Vuoi chiedere di eliminare l'editore «Jackson Libri»?"),
        (browser.post("/dati/editori/nuovo", {"name": "oreilly media"}), 'id="named-form"',
         "Attenzione Esiste già un editore con un nome simile: «O'Reilly Media». Vuoi proseguire?"),
        (browser.get(f"/richieste/mie?ritira={data.request_id('Il linguaggio C')}"), "Le mie richieste",
         "Ritiro di una richiesta Vuoi ritirare la richiesta «Modifica di un libro: Il linguaggio C»?"),
        (browser.get(f"/richieste/esiti?elimina={data.request_id('Apogeo', status='approved')}"),
         '<a href="/richieste/esiti" class="active">Esiti</a>',
         "Eliminazione di una richiesta Vuoi eliminare la richiesta conclusa «Aggiunta di un editore: Apogeo»?"),
        (browser.get("/richieste/esiti?elimina=tutte"), '<a href="/richieste/esiti" class="active">Esiti</a>',
         "Eliminazione delle richieste concluse Vuoi eliminare tutte le tue 3 richieste concluse? Non compariranno più "
         "nell'elenco."),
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
        html = info_window_removed(response.get_data(as_text=True))  # RF-44: closed until «i» is pressed
        assert page_below in html, page_below
        assert 'class="alert alert-warning"' not in html  # no question left in the page
        if question is None:  # a form before it is sent: no window yet
            assert "<dialog" not in html
        else:
            assert window(html).startswith(question), (question, window(html))
    # the messages of a done operation and of an error stay at the top of the page
    page = info_window_removed(browser.post(f"/libri/{book}/elimina").get_data(as_text=True))
    assert 'class="alert alert-success"' in page and "<dialog" not in page
    page = info_window_removed(browser.post("/dati/editori/nuovo", {"name": "Pearson"}).get_data(as_text=True))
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
        ("/dati/persone/nuovo", {"last_name": "Hopper", "first_name": "Grace", "birth_date": ""},
         "/dati/persone"),
        (f"/dati/persone/{data.person('Bianchi', 'Anna')}/modifica",
         {"last_name": "Bianchi", "first_name": "Anna Maria", "birth_date": ""}, "/dati/persone"),
        (f"/dati/persone/{data.person('Bianchi', 'Anna')}/elimina", {}, "/dati/persone"),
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



# --- RF-44: information about the application, in every page -------------------------------------------------

INFO_BUTTON = ('<button type="button" class="info-button" data-open-info aria-controls="info" '
               'aria-label="Informazioni sull\'applicazione" title="Informazioni" hidden>i</button>')
INFO_WINDOW_RE = re.compile(r'<dialog class="modal modal-info" id="info" aria-labelledby="info-title">.*?</dialog>',
                            re.S)


def info_window(html, url):
    """RF-44: the «i» button and its window are in the page; returns (the part of the header above the line, the row
    of the menu, names and meanings of the data). UI-13: the «i» is in the row of the menu, after its items."""
    top = html[html.index('<header class="site-header">'):html.index('<nav class="main-menu"')]
    menu = html[html.index('<nav class="main-menu"'):html.index("</nav>")]
    assert "data-open-info" not in top and INFO_BUTTON in menu, url
    assert menu.rindex("</a>") < menu.index(INFO_BUTTON), url  # on the right of the items
    found = INFO_WINDOW_RE.findall(html)
    assert len(found) == 1, url
    window = found[0]
    assert '<h2 class="modal-title" id="info-title">Informazioni su CLID</h2>' in window
    assert "<h3 class=\"info-subtitle\">I dati di un libro</h3>" in window
    assert '<button type="button" class="btn btn-primary" data-close-info>Chiudi</button>' in window
    text = " ".join(unescape(re.sub(r"<[^>]+>", " ", window)).split())
    for paragraph in about.DESCRIPTION:  # what the application is and what it is for
        assert paragraph in text, url
    data = [(unescape(name), unescape(meaning)) for name, meaning in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", window)]
    return top, menu, data


def test_rf44_1_informazioni_in_ogni_pagina(browser, data):
    """The visitor finds the «i» under «Accedi» in every page; the window lists all the data a book can have."""
    assert [name for name, _ in about.BOOK_DATA] == COLUMNS  # all the data, in the order of the Excel sheet
    assert all(len(meaning) > 15 and meaning.endswith(".") for _, meaning in about.BOOK_DATA)
    urls = ["/", "/libri", "/libri?q=python", f"/libri/{data.book('Think Python')}", "/ricerca", "/accedi",
            "/pagina-che-non-esiste"]
    for url in urls:
        top, menu, book_data = info_window(browser.get(url).get_data(as_text=True), url)
        assert "Accedi</a>" in top and "Tutti i libri</a>" in menu, url  # «Accedi» above, the «i» in the menu
        assert book_data == about.BOOK_DATA, url
    # the description asked by the user
    assert about.DESCRIPTION[0] == ("CLID (Collezione Libri di Informatica per la Didattica) è il catalogo dei libri di "
                                    "informatica di cui l'università è in possesso e che usa per insegnare la materia.")
    page = browser.text("/")  # closed until «i» is pressed: the page shows only the button
    assert "Informazioni su CLID" not in page and "I dati di un libro" not in page


def test_rf44_2_informazioni_dopo_l_accesso(browser, other_browser, data):
    """After the login the «i» is under the name and the role, in every page."""
    browser.login("giulia.bianchi")
    other_browser.login("admin")
    pages = {browser: ["/", "/libri/nuovo", f"/libri/{data.book('Think Python')}/modifica", "/dati/persone",
                       "/dati/editori", "/richieste/mie", "/richieste/esiti", "/account"],
             other_browser: ["/", "/richieste", "/importa", "/contributori", "/tag", "/account"]}
    for client, urls in pages.items():
        for url in urls:
            top, menu, book_data = info_window(client.get(url).get_data(as_text=True), url)
            assert "Accedi" not in top, url
            assert (" · contributore" if client is browser else " · amministratore") in top, url  # above the line
            assert [name for name, _ in book_data] == COLUMNS, url


# --- RNF-03: Autore(i), Curatore(i), Traduttore(i) ------------------------------------------------------------

def test_rnf03_1_nomi_dei_dati(browser, other_browser, data):
    """In every page the authors, curators and translators of a book are called Autore(i), Curatore(i) and
    Traduttore(i); the label «Autori» of the authors of a book is not used any more, and since 18/11/2026 not even
    in «Gestione Dati», where they are all in the tab «Persone»."""
    java = data.book("Java. Fondamenti di programmazione")
    ferri = data.person("Ferri", "Laura")
    every = ("Autore(i)", "Curatore(i)", "Traduttore(i)")
    browser.login("giulia.bianchi")
    form = data.book_form(java, notes="Con dedica")
    browser.post(f"/libri/{java}/modifica", {**form, "azione": "conferma"})
    new_book = data.new_book_form(title="Un libro nuovo", isbn="", translator=[ferri])
    browser.post("/libri/nuovo", {**new_book, "azione": "conferma"})
    other_browser.login("admin")
    pages = [  # client, address, labels that must be there
        (browser, "/libri", ("Autore(i)",)),
        (browser, f"/libri/{java}", every),
        (browser, "/ricerca", ("Autore(i) comprende", "Curatore(i) comprende", "Traduttore(i) comprende")),
        (browser, f"/libri?autore={data.person('Deitel', 'Paul')}&traduttore={ferri}",
         ("Autore(i) comprende Deitel, Paul", "Traduttore(i) comprende Ferri, Laura")),
        (browser, "/libri/nuovo", every),
        (browser, f"/libri/{java}/modifica", every),
        (browser, "/richieste/mie", every),
        (other_browser, "/richieste", every),
        (other_browser, "/importa", ("Codice, Titolo, Autore(i), Curatore(i), Traduttore(i), Edizione",)),
        (browser, "/", ()),
        (browser, "/dati/persone", ()),
    ]
    for client, url, labels in pages:
        html = client.get(url).get_data(as_text=True)
        page = page_text(client.get(url))
        for label in labels:
            assert label in page, (url, label)
        assert not re.search(r"\bAutori\b", unescape(html)), url  # also not in the window «Informazioni»
    # «Gestione Dati»: the authors, curators and translators of the catalogue are all in «Persone»
    page = browser.text("/dati/persone")
    assert "Persone Editori Donatori Locazioni Tag" in page
    assert "Curatori" not in page and "Traduttori" not in page


# --- RNF-04: who created the application, with which tool, and the version -----------------------------------

def test_rnf04_1_riga_in_fondo(browser, other_browser, data):
    """At the bottom of every page there is one line with the name of who created the application (Peri Andrea), the
    tool it was developed with (Claude Code) and the version (1.5, decided by the user), as asked by the user (UI-18: «Applicazione creata
    da Peri Andrea»)."""
    line = "Applicazione creata da Peri Andrea · Sviluppata con Claude Code · Versione 1.5"
    assert about.CREDITS == line
    browser_pages = ["/", "/libri", "/libri?q=python", f"/libri/{data.book('Think Python')}", "/ricerca", "/accedi",
                     "/pagina-che-non-esiste"]
    pages = [(browser, url) for url in browser_pages]
    other_browser.login("giulia.bianchi")
    pages += [(other_browser, url) for url in ("/libri/nuovo", "/dati/persone", "/richieste/mie", "/account")]
    for client, url in pages:
        html = info_window_removed(client.get(url).get_data(as_text=True))
        assert html.count(line) == 1, url  # only once
        footer = html[html.index('<footer class="site-footer">'):]
        assert line in footer and "</main>" not in footer, url  # after the content of the page
        assert footer.index("</footer>") > footer.index(line), url
    # not in the exports (the line is a part of the pages of the application)
    sheet = load_workbook(io.BytesIO(browser.get("/libri/excel?q=").data)).active
    assert not any("Claude Code" in str(value) for row in sheet.iter_rows(values_only=True) for value in row)
    pdf = PdfReader(io.BytesIO(browser.get("/libri/pdf?q=").data))
    assert not any("Claude Code" in page.extract_text() for page in pdf.pages)
    assert "Creata da Andrea" not in browser.get("/").get_data(as_text=True)  # the text before UI-18


# --- Changes asked after trying the people (18/11/2026) -----------------------------------------------

def test_ui_15_riquadro_persone(browser, data):
    """UI-15 (asked by the user): the box with the authors, curators and translators is called «Persone», in
    the search by conditions and in the form of the book; the fields inside keep their names (RNF-03)."""
    pages = ["/ricerca"]
    browser.login("giulia.bianchi")
    pages += ["/libri/nuovo", f"/libri/{data.book('Think Python')}/modifica"]
    for url in pages:
        html = browser.get(url).get_data(as_text=True)
        box = html[html.index("<legend>Persone</legend>"):]
        box = box[:box.index("</fieldset>")]
        for label in ("Autore(i)", "Curatore(i)", "Traduttore(i)"):
            assert label in box, (url, label)
        assert html.count("<legend>Persone</legend>") == 1, url
        assert "curatore(i) e traduttore(i)" not in html, url


def test_ui_16_spiegazione_persone(browser):
    """UI-16 (asked by the user): the tab «Persone» says that every person of the list can be an
    author, a curator or a translator; only that tab."""
    line = ("Ogni persona dell'elenco può essere autore, curatore o traduttore di un libro, anche con ruoli "
            "diversi in libri diversi.")
    browser.login("giulia.bianchi")
    page = browser.text("/dati/persone")
    assert page.count(line) == 1
    assert page.index("Persone + Aggiungi una persona") < page.index(line) < page.index("Cognome Nome")
    for url in ("/dati/editori", "/dati/donatori", "/dati/locazioni", "/dati/tag", "/dati/persone/nuovo"):
        assert line not in browser.text(url), url


def test_ui_17_persone_nelle_informazioni(browser):
    """UI-17 (asked by the user): in the window «Informazioni» the authors, curators and translators are chosen from
    the list «Persone»; the meanings of the other data do not say it."""
    _top, _menu, book_data = info_window(browser.get("/").get_data(as_text=True), "/")
    meanings = dict(book_data)
    sentence = "Si scelgono dall'elenco «Persone»."
    for name in ("Autore(i)", "Curatore(i)", "Traduttore(i)"):
        assert meanings[name].endswith(sentence), name
    assert sum(sentence in meaning for meaning in meanings.values()) == 3



# --- UI-14: «Non presente al momento» with the capital letter ------------------------------------------------

def test_ui_14_non_presente_al_momento(browser, data):
    """The special location is written «Non presente al momento» everywhere (asked by the user)."""
    old = "non presente al momento"
    book = data.book("Computer Organization and Design")
    pages = [browser.get(f"/libri/{book}"), browser.get("/libri?q=computer+organization"), browser.get("/ricerca")]
    assert "Locazione Non presente al momento" in page_text(pages[0])
    browser.login("giulia.bianchi")
    pages += [browser.get("/dati/locazioni"), browser.get("/libri/nuovo")]
    assert ("Non presente al momento 1 locazione speciale: non si modifica e non si elimina"
            in page_text(pages[-2]))
    form = data.new_book_form(title="Un libro digitale", isbn="", format="digitale")
    pages.append(browser.post("/libri/nuovo", form))
    assert ("Un libro digitale può avere come locazione solo «Archivio digitale» o «Non presente al momento»."
            in page_text(pages[-1]))
    for response in pages:  # also in the window «Informazioni»
        assert old not in unescape(response.get_data(as_text=True)), response.request.path
    assert "«Non presente al momento» vuol dire" in unescape(pages[0].get_data(as_text=True))


def test_ui_14_nessun_vecchio_nome_nei_testi():
    """No text of the application (pages, messages, Excel, PDF) writes the special location with a small letter."""
    folder = Path(__file__).resolve().parent.parent / "clid"
    found = [f"{path.relative_to(folder)}:{number}"
             for path in sorted(folder.rglob("*")) if path.suffix in (".py", ".html", ".js", ".sql", ".css")
             for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
             if "non presente al momento" in line]
    assert found == []


# --- UI-19: the book form and the search by conditions flow better (asked by the user on 27/11/2026) -------

def legends(html):
    return [" ".join(re.sub(r"<[^>]+>", " ", unescape(text)).split()) for text in re.findall(r"<legend>(.*?)</legend>", html)]


def test_ui_19_meno_sezioni(browser, data):
    """Fewer sections and headings: the search by conditions has «Testo», «Persone» and «Altri dati» (before five
    boxes); the book form «Il libro», «Persone» and «Tag», then the academic years and the notes side by side
    (before six boxes). The sections have no box around them; the buttons stay visible at the bottom."""
    html = browser.get("/ricerca").get_data(as_text=True)
    assert legends(html) == ["Testo maiuscole e minuscole non contano", "Persone", "Altri dati"]
    assert 'class="card form form-flow"' in html and 'class="form-actions sticky-actions"' in html
    assert html.count("data-range>") == 3  # edition, year, year of writing
    assert "Il secondo valore serve solo" not in html  # the second value appears only when it is needed
    browser.login("giulia.bianchi")
    for url in ("/libri/nuovo", f"/libri/{data.book('Think Python')}/modifica"):
        html = browser.get(url).get_data(as_text=True)
        form = html[html.index('<form id="book-form"'):]
        assert legends(form[:form.index("</form>")]) == ["Il libro", "Persone", "Tag * almeno uno tra gli argomenti"], url
        assert 'class="card form form-flow"' in html and 'class="form-actions sticky-actions"' in html, url
        assert '<label for="f-notes">Note</label>' in html and "Anni accademici di utilizzo</span>" in html, url
    # every datum of the book once, in the order of the sections
    page = page_text(browser.get("/libri/nuovo"))
    order = ["Codice", "Titolo", "Edizione", "Anno di pubblicazione", "Anno di scrittura", "ISBN", "Lingua",
             "Formato", "Traduzione di", "Editore", "Locazione", "Donatore", "Autore(i)", "Curatore(i)",
             "Traduttore(i)", "Tag scelti", "Anni accademici di utilizzo", "Note"]
    form = page[page.index("dato obbligatorio"):page.index("Inserisci Annulla")]
    positions = [form.index(label) for label in order]
    assert positions == sorted(positions)
    twice = [label for label in order if len(re.findall(rf"(?<!\w){re.escape(label)}(?!\w)", form)) != 1]
    assert twice == []  # no datum twice
