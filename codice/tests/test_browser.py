"""Acceptance tests that need a real browser (the JavaScript of the pages): RF-07.3, RF-11.4, RF-13.7, RF-15, RF-44,
RNF-04, UI-1, UI-4, UI-5, UI-19.
Each test runs in Microsoft Edge and Google Chrome (those installed on the computer) and in Firefox
(installed for the tests with: python -m playwright install firefox). A missing browser is skipped."""
import io
import threading

import pytest
from werkzeug.serving import make_server

from openpyxl import load_workbook
from pypdf import PdfReader

from clid.exporting import COLUMNS
from helpers import ADMIN_PASSWORD, SAMPLE_PASSWORD

sync_api = pytest.importorskip("playwright.sync_api")

BROWSERS = {
    "edge": lambda playwright: playwright.chromium.launch(channel="msedge", headless=True),
    "chrome": lambda playwright: playwright.chromium.launch(channel="chrome", headless=True),
    "firefox": lambda playwright: playwright.firefox.launch(headless=True),
}


@pytest.fixture
def site(app):
    server = make_server("127.0.0.1", 0, app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(params=list(BROWSERS))
def page(request, site):
    with sync_api.sync_playwright() as playwright:
        try:
            browser = BROWSERS[request.param](playwright)
        except Exception as error:  # the browser is not installed
            pytest.skip(f"{request.param} non disponibile: {error}")
        tab = browser.new_page(viewport={"width": 1280, "height": 900})
        tab.errors = []
        tab.on("pageerror", lambda error: tab.errors.append(str(error)))
        tab.site = site
        yield tab
        browser.close()
        assert tab.errors == []  # no JavaScript error in the pages


def row(page, name, index=0):
    return page.locator(f'.tree-row[data-tag-name="{name}"]').nth(index)


def pressed(page, name, sign):
    """aria-pressed of the + or − button of every place where the tag appears."""
    buttons = page.locator(f'.tree-row[data-tag-name="{name}"] .pm-{"plus" if sign == "+" else "minus"}')
    return [buttons.nth(i).get_attribute("aria-pressed") for i in range(buttons.count())]


def test_rf07_3_pulsanti_piu_meno(page):
    page.goto(page.site + "/")
    selection = page.locator("[data-selection]")
    assert selection.inner_text() == "nessun tag scelto"
    assert row(page, "Programmazione web").is_hidden()  # the trees start closed
    row(page, "Programmazione").locator(".tree-toggle").click()
    row(page, "Reti").locator(".tree-toggle").click()
    assert row(page, "Programmazione web", 0).is_visible() and row(page, "Programmazione web", 1).is_visible()
    assert "anche sotto Reti" in row(page, "Programmazione web", 0).inner_text()
    row(page, "Programmazione web", 0).locator(".pm-plus").click()
    assert pressed(page, "Programmazione web", "+") == ["true", "true"]  # the same choice in both places
    assert selection.inner_text() == "+Programmazione web"
    row(page, "Programmazione web", 1).locator(".pm-minus").click()
    assert pressed(page, "Programmazione web", "+") == ["false", "false"]  # + and − exclude each other
    assert pressed(page, "Programmazione web", "-") == ["true", "true"]
    assert selection.inner_text() == "−Programmazione web"
    row(page, "Programmazione web", 0).locator(".pm-minus").click()
    assert selection.inner_text() == "nessun tag scelto"

    row(page, "Programmazione").locator(".pm-plus").click()
    row(page, "Università").locator(".pm-plus").click()
    row(page, "Linguaggi di programmazione").locator(".tree-toggle").click()
    row(page, "Java").locator(".pm-minus").click()
    assert selection.inner_text() == "+Programmazione +Università −Java"
    page.locator("form[data-tag-search] button[type=submit]").click()
    page.wait_for_url("**/libri?*")
    assert "7 libri" in page.locator("h1").inner_text()
    assert "+Programmazione +Università −Java" in page.locator(".summary").inner_text()


def login(page, username, password=SAMPLE_PASSWORD):
    page.goto(page.site + "/accedi")
    page.fill("#username", username)
    page.fill("#password", password)
    page.click("form.card button[type=submit]")
    page.wait_for_url(page.site + "/")


def choose(page, field, text):
    page.fill(field, text)
    page.wait_for_selector(".picker-list:not([hidden]) li[role=option]")
    page.keyboard.press("Enter")


def test_rf13_7_scelte_nel_modulo(page):
    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    chosen = page.locator("#f-authors").locator("xpath=../..").locator(".picker-chosen .chip-label")
    choose(page, "#f-authors", "ker")
    choose(page, "#f-authors", "ritc")
    assert chosen.all_inner_texts() == ["Kernighan, Brian W.", "Ritchie, Dennis M."]
    page.locator(".picker-chosen .chip").nth(1).locator('[data-move="up"]').click()
    assert chosen.all_inner_texts() == ["Ritchie, Dennis M.", "Kernighan, Brian W."]
    page.locator(".picker-chosen .chip").nth(1).locator("[data-remove]").click()
    assert chosen.all_inner_texts() == ["Ritchie, Dennis M."]

    row(page, "Programmazione").locator(".tree-toggle").click()
    row(page, "Linguaggi di programmazione").locator(".tree-toggle").click()
    row(page, "Python").locator("input").check()
    row(page, "Università").locator(".tree-toggle").click()
    row(page, "Laurea triennale").locator("input").check()
    assert page.locator("#book-form [data-chosen]").inner_text().split() == ["Python", "Laurea", "triennale"]

    page.click("[data-add-period]")
    page.click("[data-add-period]")
    assert page.locator(".period-rows .period-row").count() == 2
    page.locator(".period-rows .period-row").nth(0).locator("[data-remove-period]").click()
    assert page.locator(".period-rows .period-row").count() == 1

    choose(page, "#f-original", "the c")
    assert "The C Programming Language (1988)" in page.locator('[data-name="original"] .picker-chosen').inner_text()
    assert page.locator("#f-original").is_hidden()  # only one book


def test_rf13_2_inserimento_dal_browser(page):
    """The whole insertion of the mockups, as a user does it."""
    login(page, "giulia.bianchi")
    page.click(".menu-items >> text=Inserisci libro")
    page.fill("#f-title", "Python Crash Course")
    choose(page, "#f-authors", "matth")
    page.fill("#f-edition", "3")
    page.fill("#f-year", "2023")
    page.fill("#f-isbn", "978-1-7185-0270-3")
    page.select_option("#f-language", "inglese")
    page.check('input[name="format"][value="stampa"]')
    page.select_option("#f-publisher", label="No Starch Press")
    page.select_option("#f-location", label="Sala lettura, scaffale A2")
    row(page, "Programmazione").locator(".tree-toggle").click()
    row(page, "Linguaggi di programmazione").locator(".tree-toggle").click()
    row(page, "Python").locator("input").check()
    page.click('button[name="azione"][value="verifica"]')
    assert is_modal(page) and "Possibile duplicato" in page.locator("dialog[data-modal]").inner_text()
    page.click('dialog[data-modal] button[value="prosegui"]')
    question = page.locator("dialog[data-modal]").inner_text()
    assert is_modal(page) and "Vuoi chiedere di inserire il libro «Python Crash Course» (2023)?" in question
    page.click('dialog[data-modal] button[value="conferma"]')
    page.wait_for_selector(".alert-success")  # the contributor stays on the (empty) form of the insertion
    assert "Richiesta registrata" in page.locator(".alert-success").inner_text()
    assert page.url == page.site + "/libri/nuovo" and page.input_value("#f-title") == ""


def test_rf15_1_finestra_nuovo_autore(page):
    """RF-15: new authors written in the window «Nuovo autore», without leaving the form of the book."""
    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    page.fill("#f-title", "Clean Code")
    window = page.locator("#new-author")
    add = window.locator('button[type="submit"]')
    page.click('[aria-controls="new-author"]')
    assert window.evaluate("dialog => dialog.open && dialog.matches(':modal')")
    add.click()
    error = window.locator('[data-error="last_name"]')
    error.wait_for()
    assert error.inner_text() == "Scrivi il cognome."  # RF-15.2
    page.fill("#new-author-last", "knuth")
    page.fill("#new-author-first", "donald e")
    add.click()
    window.locator("[data-warning]").wait_for()  # RF-15.3
    assert ("Esiste già una persona simile: «Knuth, Donald E. (10/01/1938)»"
            in window.locator("[data-warning]").inner_text())
    assert add.inner_text() == "Prosegui"
    page.fill("#new-author-last", "Martin")  # changed data are checked again
    page.fill("#new-author-first", "Robert C.")
    page.fill("#new-author-birth", "1952-12-05")
    assert window.locator("[data-warning]").is_hidden() and add.inner_text() == "Aggiungi l'autore"
    add.click()
    window.wait_for(state="hidden")  # the window closes
    page.click('[aria-controls="new-author"]')
    assert page.input_value("#new-author-last") == ""  # the window starts empty
    page.fill("#new-author-last", "Elkner")
    page.keyboard.press("Enter")  # Enter adds the author, it does not send the book
    window.wait_for(state="hidden")  # the window closes
    chips = page.locator('[data-name="author"] .picker-chosen .chip-label')
    assert chips.all_inner_texts() == ["Martin, Robert C. (05/12/1952) · nuovo", "Elkner · nuovo"]
    assert page.input_value("#f-title") == "Clean Code" and page.url.endswith("/libri/nuovo")

    page.fill("#f-edition", "1")
    page.fill("#f-year", "2008")
    page.select_option("#f-language", "inglese")
    page.check('input[name="format"][value="stampa"]')
    page.select_option("#f-publisher", label="Prentice Hall")
    page.select_option("#f-location", label="Sala lettura, scaffale A2")
    row(page, "Programmazione").locator("input").check()
    page.click('button[name="azione"][value="verifica"]')
    assert "Vuoi chiedere di inserire il libro «Clean Code» (2008)?" in page.locator("dialog[data-modal]").inner_text()
    page.click('dialog[data-modal] button[value="conferma"]')
    page.wait_for_selector(".alert-success")
    page.goto(page.site + "/richieste/mie")
    assert ("Robert C. Martin (persona nuova), Elkner (persona nuova)"
            in page.locator("main").inner_text())


def chosen_option(page, select):
    return page.eval_on_selector(select, "field => field.selectedOptions[0].textContent")


def test_rf15_6_finestre_editore_locazione_donatore(page):
    """RF-15: a new publisher, location and donor written in their windows, without leaving the form of the book."""
    expect = sync_api.expect
    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    page.fill("#f-title", "Programmare in Python")

    window = page.locator("#new-publisher")
    add, error, warning = (window.locator(selector) for selector in
                           ('button[type="submit"]', '[data-error="name"]', "[data-warning]"))
    page.click('[aria-controls="new-publisher"]')
    assert window.evaluate("dialog => dialog.open && dialog.matches(':modal')")
    add.click()
    expect(error).to_have_text("Scrivi il nome.")  # RF-15.7
    page.fill("#new-publisher-name", "Pearson")
    add.click()
    expect(error).to_have_text("Esiste già un editore con questo nome.")
    page.fill("#new-publisher-name", "oreilly media")
    add.click()
    expect(warning).to_have_text("Esiste già un editore con un nome simile: «O'Reilly Media». Vuoi proseguire?")
    assert add.inner_text() == "Prosegui" and error.is_hidden()  # RF-15.8
    page.fill("#new-publisher-name", "Hoepli Editore")  # changed data are checked again
    assert warning.is_hidden() and add.inner_text() == "Aggiungi l'editore"
    add.click()
    window.wait_for(state="hidden")  # the window closes
    assert chosen_option(page, "#f-publisher") == "Hoepli Editore · nuovo"
    page.click('[aria-controls="new-publisher"]')
    assert page.input_value("#new-publisher-name") == ""  # the window starts empty
    page.fill("#new-publisher-name", "Hoepli")
    page.keyboard.press("Enter")  # Enter adds the publisher, it does not send the book
    window.wait_for(state="hidden")
    assert chosen_option(page, "#f-publisher") == "Hoepli · nuovo"  # it takes the place of the other new one
    assert page.locator("#f-publisher option[data-new]").count() == 1

    window = page.locator("#new-location")
    page.click('[aria-controls="new-location"]')
    page.fill("#new-location-name", "archivio digitale")
    page.keyboard.press("Enter")
    expect(window.locator("[data-warning]")).to_have_text(
        "Esiste già una locazione con un nome simile: «Archivio digitale». Vuoi proseguire?")
    page.fill("#new-location-name", "Sala lettura, scaffale C1")
    page.keyboard.press("Enter")
    window.wait_for(state="hidden")
    assert chosen_option(page, "#f-location") == "Sala lettura, scaffale C1 · nuova"

    window = page.locator("#new-donor")
    page.click('[aria-controls="new-donor"]')
    page.fill("#new-donor-name", "Mario Rossi")
    page.keyboard.press("Enter")
    expect(window.locator('[data-error="name"]')).to_have_text("Esiste già un donatore con questo nome.")
    window.locator("[data-cancel]").click()  # «Annulla»: nothing is added
    window.wait_for(state="hidden")
    assert chosen_option(page, "#f-donor") == "nessuno"
    page.click('[aria-controls="new-donor"]')
    page.fill("#new-donor-name", "Associazione Amici della Biblioteca")
    window.locator('button[type="submit"]').click()
    window.wait_for(state="hidden")
    assert chosen_option(page, "#f-donor") == "Associazione Amici della Biblioteca · nuovo"
    assert page.input_value("#f-title") == "Programmare in Python" and page.url.endswith("/libri/nuovo")

    choose(page, "#f-authors", "bianchi")
    page.fill("#f-edition", "1")
    page.fill("#f-year", "2024")
    page.select_option("#f-language", "italiano")
    page.check('input[name="format"][value="stampa"]')
    row(page, "Programmazione").locator("input").check()
    page.click('button[name="azione"][value="verifica"]')
    assert "Vuoi chiedere di inserire il libro «Programmare in Python» (2024)?" in \
        page.locator("dialog[data-modal]").inner_text()
    assert chosen_option(page, "#f-publisher") == "Hoepli · nuovo"  # still chosen in the form below
    page.click('dialog[data-modal] button[value="conferma"]')
    page.wait_for_selector(".alert-success")
    page.goto(page.site + "/richieste/mie")
    main = page.locator("main").inner_text()
    for text in ("Hoepli (editore nuovo)", "Sala lettura, scaffale C1 (locazione nuova)",
                 "Associazione Amici della Biblioteca (donatore nuovo)"):
        assert text in main, text


def is_modal(page):
    """The window is open in front of the page, and the page below cannot be used."""
    return page.locator("dialog[data-modal]").evaluate("dialog => dialog.open && dialog.matches(':modal')")


def logout(page):
    page.click("details.account-menu summary")
    page.click("text=Esci")


def test_ui_4_mostra_password(page, data):
    page.goto(page.site + "/accedi")
    field, button = page.locator("#password"), page.locator('[aria-controls="password"]')
    page.fill("#username", "giulia.bianchi")
    field.fill(SAMPLE_PASSWORD)
    assert (field.get_attribute("type"), button.inner_text()) == ("password", "Mostra")
    button.click()
    assert (field.get_attribute("type"), button.inner_text()) == ("text", "Nascondi")
    assert field.input_value() == SAMPLE_PASSWORD
    button.click()
    assert (field.get_attribute("type"), button.inner_text()) == ("password", "Mostra")
    button.click()  # the login works also with the password shown
    page.click("form.card button[type=submit]")
    page.wait_for_url(page.site + "/")

    page.goto(page.site + "/account")
    page.fill("#new", "Nuova.Password1")
    page.click('[aria-controls="new"]')
    assert [page.locator(f"#{name}").get_attribute("type") for name in ("current", "new", "repeat")] == \
        ["password", "text", "password"]  # each button shows only its field
    assert page.locator('[aria-controls="new"]').inner_text() == "Nascondi"
    logout(page)

    login(page, "admin", ADMIN_PASSWORD)
    for url in ("/contributori/nuovo", f"/contributori/{data.user('luca.neri')}/password"):
        page.goto(page.site + url)
        page.fill("#u-password", "Libri.2026")
        page.click('[aria-controls="u-password"]')
        assert page.locator("#u-password").get_attribute("type") == "text", url


def test_ui_5_finestra_in_primo_piano(page, data):
    login(page, "giulia.bianchi")
    book = data.book("Think Python")
    page.goto(f"{page.site}/libri/{book}")
    page.click(".book-detail >> text=Elimina")
    window = page.locator("dialog[data-modal]")
    assert is_modal(page)
    assert window.locator("h2").inner_text() == "Eliminazione di un libro"
    assert page.locator("h1.book-title").inner_text() == "Think Python"  # the page from which the user comes
    edit = page.locator(".book-detail >> text=Modifica").bounding_box()
    page.mouse.click(edit["x"] + edit["width"] / 2, edit["y"] + edit["height"] / 2)  # the page below does not react
    assert page.url.endswith(f"/libri/{book}/elimina") and is_modal(page)
    with page.expect_navigation():
        page.keyboard.press("Escape")  # the same as «Annulla»
    assert page.url.endswith(f"/libri/{book}") and page.locator("dialog[data-modal]").count() == 0

    page.click(".book-detail >> text=Elimina")
    window.locator("button[type=submit]").click()
    page.wait_for_url(page.site + "/")  # the detail was opened after the home page: back there (RF-16.4)
    assert "Richiesta registrata" in page.locator(".alert-success").inner_text()

    page.goto(page.site + "/dati/persone/nuovo")
    page.fill("#p-last", "knuth")
    page.fill("#p-first", "donald e")
    page.click('button[name="azione"][value="verifica"]')
    assert is_modal(page) and window.locator("h2").inner_text() == "Attenzione"
    with page.expect_navigation():
        page.keyboard.press("Escape")  # the same as «Torna al modulo»: the data written stay
    assert page.locator("dialog[data-modal]").count() == 0
    assert (page.input_value("#p-last"), page.input_value("#p-first")) == ("knuth", "donald e")
    logout(page)

    login(page, "admin", ADMIN_PASSWORD)
    page.goto(page.site + "/richieste")
    page.click(f"#richiesta-{data.request_id('Rust')} >> text=Rifiuta")
    assert is_modal(page) and window.locator("h2").inner_text() == "Rifiuto di una richiesta"
    page.fill("#messaggio", "Non serve ancora.")
    window.locator("button[type=submit]").click()
    assert "Richiesta rifiutata" in page.locator(".alert-success").inner_text()
    assert data.value("SELECT message FROM requests WHERE name = 'Rust'") == "Non serve ancora."


def test_ui_1_finestre_centrate(page, data):
    """The pages with a small form show it in the middle of the page, with its title."""
    def centered(url):
        page.goto(page.site + url)
        form = page.locator("form.card").last.bounding_box()
        title = page.locator("h1").bounding_box()
        width = page.evaluate("document.documentElement.clientWidth")
        return abs(form["x"] + form["width"] / 2 - width / 2) <= 2 and abs(title["x"] - form["x"]) <= 2

    assert centered("/accedi")
    login(page, "giulia.bianchi")
    assert centered("/account")
    page.click("details.account-menu summary")
    page.click("text=Esci")
    login(page, "admin", ADMIN_PASSWORD)
    user = data.user("luca.neri")
    for url in ("/account", "/contributori/nuovo", f"/contributori/{user}/email", f"/contributori/{user}/password"):
        assert centered(url), url


def test_ui_9_menu_inserisci_libro(page):
    """«Inserisci libro» looks like the other items of the menu (white text on the blue menu)."""
    login(page, "giulia.bianchi")

    def look(name):
        item = page.locator(".menu-items a", has_text=name)
        return item.evaluate("a => [getComputedStyle(a).color, getComputedStyle(a).backgroundColor]")

    assert look("Inserisci libro") == look("Gestione Dati") == look("Le mie richieste")
    page.click(".menu-items >> text=Inserisci libro")
    page.wait_for_url("**/libri/nuovo")
    assert look("Inserisci libro") != look("Gestione Dati")  # its own page: highlighted like the active items


def chips(page, name):
    return page.locator(f'[data-name="{name}"] .picker-chosen .chip-label').all_inner_texts()


def test_rf15_11_finestre_curatore_traduttore(page):
    """RF-15: new curators and translators (people) written in their windows, the same as «Nuovo autore»,
    without leaving the form of the book; more of them can be chosen, also among those in the catalogue. A new
    person of the book can be chosen also in the other roles (RF-15.14)."""
    expect = sync_api.expect
    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    page.fill("#f-title", "Algoritmi e programmazione")

    window = page.locator("#new-curator")
    add, error, warning = (window.locator(selector) for selector in
                           ('button[type="submit"]', '[data-error="last_name"]', "[data-warning]"))
    page.click('[aria-controls="new-curator"]')
    assert window.evaluate("dialog => dialog.open && dialog.matches(':modal')")
    assert window.locator("h2").inner_text() == "Nuovo curatore"
    add.click()
    expect(error).to_have_text("Scrivi il cognome.")  # RF-15.12
    page.fill("#new-curator-last", "Valli")
    page.fill("#new-curator-first", "Giorgio")
    add.click()
    expect(error).to_contain_text("Esiste già una persona con lo stesso nome e cognome")
    page.fill("#new-curator-first", "giorgio.")
    add.click()
    expect(warning).to_have_text("Esiste già una persona simile: «Valli, Giorgio». Vuoi proseguire?")
    assert add.inner_text() == "Prosegui"
    page.fill("#new-curator-last", "Fontana")  # changed data are checked again
    page.fill("#new-curator-first", "Carlo")
    assert warning.is_hidden() and add.inner_text() == "Aggiungi il curatore"
    add.click()
    window.wait_for(state="hidden")  # the window closes
    assert chips(page, "curator") == ["Fontana, Carlo · nuovo"]

    choose(page, "#f-translators", "ferri")  # one in the catalogue
    window = page.locator("#new-translator")
    page.click('[aria-controls="new-translator"]')
    assert page.input_value("#new-translator-last") == ""
    page.fill("#new-translator-last", "Galli")
    page.fill("#new-translator-first", "Teresa")
    page.keyboard.press("Enter")  # Enter adds the translator, it does not send the book
    window.wait_for(state="hidden")
    page.click('[aria-controls="new-translator"]')
    page.fill("#new-translator-last", "Galli")  # a homonym of the new translator, with a birth date
    page.fill("#new-translator-first", "Teresa")
    page.fill("#new-translator-birth", "1970-02-01")
    page.keyboard.press("Enter")
    expect(window.locator('[data-error="last_name"]')).to_contain_text("due persone omonime")
    window.locator("[data-cancel]").click()  # «Annulla»: nothing is added
    window.wait_for(state="hidden")
    assert chips(page, "translator") == ["Ferri, Laura", "Galli, Teresa · nuovo"]
    page.locator('[data-name="translator"] .chip').nth(0).locator("[data-remove]").click()
    assert chips(page, "translator") == ["Galli, Teresa · nuovo"]
    assert page.input_value("#f-title") == "Algoritmi e programmazione" and page.url.endswith("/libri/nuovo")

    # RF-15.14: a new author can be chosen also among the translators, without writing it again
    page.click('[aria-controls="new-author"]')
    page.fill("#new-author-last", "Neri")
    page.fill("#new-author-first", "Anna")
    page.keyboard.press("Enter")
    page.locator("#new-author").wait_for(state="hidden")
    choose(page, "#f-translators", "neri")
    assert chips(page, "author") == ["Neri, Anna · nuovo"]
    assert chips(page, "translator") == ["Galli, Teresa · nuovo", "Neri, Anna · nuovo"]
    page.click('[aria-controls="new-curator"]')  # written again: the same person, chosen once
    page.fill("#new-curator-last", "Neri")
    page.fill("#new-curator-first", "Anna")
    page.keyboard.press("Enter")
    page.locator("#new-curator").wait_for(state="hidden")
    assert chips(page, "curator") == ["Fontana, Carlo · nuovo", "Neri, Anna · nuovo"]

    page.fill("#f-edition", "1")
    page.fill("#f-year", "2020")
    page.select_option("#f-language", "italiano")
    page.check('input[name="format"][value="stampa"]')
    page.select_option("#f-publisher", label="Apogeo")
    page.select_option("#f-location", label="Sala lettura, scaffale A2")
    row(page, "Programmazione").locator("input").check()
    page.click('button[name="azione"][value="verifica"]')
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in \
        page.locator("dialog[data-modal]").inner_text()
    page.click('dialog[data-modal] button[value="conferma"]')
    page.wait_for_selector(".alert-success")
    page.goto(page.site + "/richieste/mie")
    main = page.locator("main").inner_text()
    assert "Carlo Fontana (persona nuova)" in main and "Teresa Galli (persona nuova)" in main
    assert main.count("Anna Neri (persona nuova)") == 3  # author, curator and translator


def test_rf44_finestra_informazioni(page):
    """RF-44: the «i» button under «Accedi» (or under the name and the role) opens the window of the information,
    in front of the page; «Chiudi» and the Esc key close it and the page below does not change. UI-13: the «i» is
    below the line of the header, in the row of the menu, at the height of «Tutti i libri»."""
    info, button = page.locator("dialog#info"), page.locator("[data-open-info]")

    def is_open():
        return info.evaluate("dialog => dialog.open && dialog.matches(':modal')")

    def below(upper):
        """The «i» is in the row of the menu (below the line), at the height of «Tutti i libri», and on the right
        side, aligned with `upper` («Accedi» or the menu of the account)."""
        top, low = page.locator(upper).bounding_box(), button.bounding_box()
        menu = page.locator("nav.main-menu").bounding_box()
        item = page.locator(".menu-items a", has_text="Tutti i libri").bounding_box()
        return (menu["y"] <= low["y"] and low["y"] + low["height"] <= menu["y"] + menu["height"]
                and abs((low["y"] + low["height"] / 2) - (item["y"] + item["height"] / 2)) <= 1
                and abs((low["x"] + low["width"]) - (top["x"] + top["width"])) < 2)

    def in_view(locator):
        box, view = locator.bounding_box(), page.viewport_size
        return box["y"] >= 0 and box["y"] + box["height"] <= view["height"]

    page.goto(page.site + "/")
    assert button.is_visible() and button.inner_text() == "i" and below(".header-top .btn-on-dark")
    page.fill('.search-bar input[name="q"]', "knuth")  # written, but not searched
    assert not is_open()
    button.click()
    assert is_open()
    assert info.locator("h2").inner_text() == "Informazioni su CLID"
    assert ("è il catalogo dei libri di informatica di cui l'università è in possesso e che usa per insegnare la "
            "materia.") in info.locator(".modal-text").first.inner_text()
    assert info.locator("dt").all_inner_texts() == COLUMNS
    assert all(text.strip() for text in info.locator("dd").all_inner_texts())
    close = info.locator("[data-close-info]")
    assert close.inner_text() == "Chiudi" and in_view(close)  # also with the long list, «Chiudi» can be seen
    assert in_view(info.locator("h2"))  # the window starts from the beginning
    close.click()
    assert not is_open() and info.is_hidden()
    assert page.input_value('.search-bar input[name="q"]') == "knuth" and page.url == page.site + "/"
    button.click()
    assert is_open()
    page.keyboard.press("Escape")
    info.wait_for(state="hidden")
    assert not is_open()

    for url in ("/libri", "/ricerca", "/accedi", "/pagina-che-non-esiste"):  # in every page
        page.goto(page.site + url)
        assert button.is_visible() and below(".header-top .btn-on-dark"), url
    page.set_viewport_size({"width": 390, "height": 760})  # a phone: still in the row of the menu, on the right
    page.goto(page.site + "/")
    assert below(".header-top .btn-on-dark")
    page.set_viewport_size({"width": 1280, "height": 900})

    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    assert below("details.account-menu summary")
    page.fill("#f-title", "Un titolo scritto")
    button.click()
    assert is_open()
    info.locator("[data-close-info]").click()
    assert not is_open() and page.input_value("#f-title") == "Un titolo scritto"
    logout(page)
    login(page, "admin", ADMIN_PASSWORD)
    for url in ("/richieste", "/importa", "/contributori"):
        page.goto(page.site + url)
        assert button.is_visible() and below("details.account-menu summary"), url
    button.click()
    assert is_open() and info.locator("dt").count() == len(COLUMNS)


def test_rnf03_etichette_maiuscole(page, data):
    """RNF-03: where the names of the data are in capital letters (detail of a book, requests) the «(i)» of
    Autore(i), Curatore(i) and Traduttore(i) stays small."""
    page.goto(page.site + f"/libri/{data.book('Java. Fondamenti di programmazione')}")
    assert page.locator(".fields-grid dt").all_inner_texts()[:4] == ["AUTORE(i)", "CURATORE(i)", "TRADUTTORE(i)",
                                                                     "CODICE"]


def test_rnf04_riga_in_fondo_alla_pagina(page, data):
    """RNF-04: the line with who created the application, the tool and the version is at the bottom of every page,
    also of a short page (at the bottom of the window), and on a phone."""
    line = "Applicazione creata da Peri Andrea · Sviluppata con Claude Code · Versione 1.5"
    footer = page.locator("footer.site-footer")
    for width, height in ((1280, 900), (390, 800)):
        page.set_viewport_size({"width": width, "height": height})
        for url in ("/accedi", "/", f"/libri/{data.book('Think Python')}", "/libri?q="):
            page.goto(page.site + url)
            assert footer.inner_text().strip() == line, url
            box, main = footer.bounding_box(), page.locator("main").bounding_box()
            document = page.evaluate("document.documentElement.scrollHeight")
            assert box["y"] >= main["y"] + main["height"] - 1, url  # below the content
            assert abs(box["y"] + box["height"] - max(document, height)) <= 1, (url, width)  # at the bottom
            assert page.evaluate("document.documentElement.scrollWidth") <= width, url  # no side scrolling


def test_rf11_4_scelta_ordine_nel_browser(page):
    """RF-11, RF-12: next to the buttons of the exports the order is chosen; the file has the books in that order."""
    page.goto(page.site + "/libri?q=kernighan&ordine=anno&verso=asc")
    assert page.locator("#export-order").input_value() == "lista"
    with page.expect_download() as download:
        page.click("text=Esporta in Excel")
    rows = list(load_workbook(io.BytesIO(download.value.path().read_bytes())).active.iter_rows(values_only=True))
    assert [row[0] for row in rows[1:]] == ["A007", "A002", "A003"]  # the order of the list
    page.select_option("#export-order", "codice")
    with page.expect_download() as download:
        page.click("text=Esporta in Excel")
    rows = list(load_workbook(io.BytesIO(download.value.path().read_bytes())).active.iter_rows(values_only=True))
    assert [row[0] for row in rows[1:]] == ["A002", "A003", "A007"]  # the order of the codes
    with page.expect_download() as download:
        page.click("text=Esporta in PDF")
    assert download.value.suggested_filename == "libri-selezionati.pdf"
    text = "\n".join(pdf_page.extract_text() for pdf_page in PdfReader(download.value.path()).pages)
    assert text.index("1. The C Programming Language") < text.index("3. The UNIX Programming Environment")
    assert "in ordine di codice" in text
    assert page.url.endswith("/libri?q=kernighan&ordine=anno&verso=asc")  # the page stays the same


def test_rf15_15_finestra_nuovo_tag(page):
    """RF-15 (requirements of 24/11/2026): a new tag written in its window, with name, kind and super-tags, without
    leaving the form of the book; it is among the chosen tags and can be taken away."""
    expect = sync_api.expect
    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    page.fill("#f-title", "Algoritmi e programmazione")
    chosen = page.locator("#book-form .selection-line .tag")  # the chosen tags, the new ones last
    assert chosen.count() == 0 and page.locator("#book-form [data-chosen]").inner_text() == "nessun tag scelto"

    window = page.locator("#new-tag")
    add = window.locator('button[type="submit"]')
    page.click('[aria-controls="new-tag"]')
    assert window.evaluate("dialog => dialog.open && dialog.matches(':modal')")
    add.click()
    expect(window.locator('[data-error="name"]')).to_have_text("Scrivi il nome.")  # RF-15.16
    expect(window.locator('[data-error="kind"]')).to_have_text("Scegli il tipo.")
    page.fill("#new-tag-name", "Python")
    window.locator('input[name="kind"][value="argomento"]').check()
    add.click()
    expect(window.locator('[data-error="name"]')).to_have_text("Esiste già un tag con questo nome.")
    assert window.locator('[data-error="kind"]').is_hidden()
    # the super-tags of the chosen kind only, as in «Gestione Dati» → «Tag»
    assert window.locator('.tag-block[data-kind="tipo di istruzione"]').is_hidden()
    page.fill("#new-tag-name", "Robotica")
    window.locator('.tree-row[data-tag-name="Programmazione"] input').check()
    expect(window.locator(".selection-line")).to_have_text("Super-tag scelti: Programmazione")
    add.click()
    window.wait_for(state="hidden")  # the window closes
    expect(chosen).to_have_text(["Robotica · nuovo"])
    assert page.input_value("#f-title") == "Algoritmi e programmazione" and page.url.endswith("/libri/nuovo")

    page.click('[aria-controls="new-tag"]')  # the window starts empty again
    assert page.input_value("#new-tag-name") == "" and window.locator("input:checked").count() == 0
    expect(window.locator(".selection-line")).to_have_text("Super-tag scelti: nessuno")
    assert window.locator('.tag-block[data-kind="tipo di istruzione"]').is_visible()
    page.fill("#new-tag-name", "Robotica")
    window.locator('input[name="kind"][value="tipo di istruzione"]').check()
    add.click()
    expect(window.locator('[data-error="name"]')).to_have_text("Esiste già un tag con questo nome.")  # 2 new tags
    window.locator("[data-cancel]").click()
    window.wait_for(state="hidden")
    page.click('[aria-controls="new-tag"]')
    page.fill("#new-tag-name", "Corsi serali")
    window.locator('input[name="kind"][value="tipo di istruzione"]').check()
    page.keyboard.press("Enter")  # Enter adds the tag, it does not send the book
    window.wait_for(state="hidden")
    expect(chosen).to_have_text(["Robotica · nuovo", "Corsi serali · nuovo"])
    page.click('[aria-label="Togli Corsi serali · nuovo"]')  # × takes a new tag away
    expect(chosen).to_have_text(["Robotica · nuovo"])
    assert "nessun tag scelto" not in page.locator("#book-form [data-chosen]").inner_text()
    row(page, "Università").locator("input").check()
    expect(chosen).to_have_text(["Università", "Robotica · nuovo"])

    choose(page, "#f-authors", "bianchi")
    page.fill("#f-edition", "1")
    page.fill("#f-year", "2020")
    page.select_option("#f-language", "italiano")
    page.check('input[name="format"][value="stampa"]')
    page.select_option("#f-publisher", label="Apogeo")
    page.select_option("#f-location", label="Sala lettura, scaffale A2")
    page.click('button[name="azione"][value="verifica"]')
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in \
        page.locator("dialog[data-modal]").inner_text()
    expect(chosen).to_have_text(["Università", "Robotica · nuovo"])  # still chosen in the form below
    page.click('dialog[data-modal] button[value="conferma"]')
    page.wait_for_selector(".alert-success")
    page.goto(page.site + "/richieste/mie")
    assert "TAG\nRobotica (tag nuovo), Università" in page.locator("main").inner_text()  # names in capitals


def test_rf32_2_finestra_elimina_tutte(page):
    """RF-32 (requirements of 24/11/2026): «Elimina tutte» asks in a window; Esc is «Annulla»."""
    login(page, "giulia.bianchi")
    page.goto(page.site + "/richieste/esiti")
    page.click("text=Elimina tutte")
    assert is_modal(page)
    assert "Vuoi eliminare tutte le tue 3 richieste concluse?" in page.locator("dialog[data-modal]").inner_text()
    page.keyboard.press("Escape")  # the same as «Annulla»
    page.wait_for_url(page.site + "/richieste/esiti")
    assert "3 concluse" in page.locator("main").inner_text()
    page.click("text=Elimina tutte")
    page.click('dialog[data-modal] button[type="submit"]')
    page.wait_for_selector(".alert-success")
    main = page.locator("main").inner_text()
    assert "Richieste concluse eliminate: 3." in main and "Non hai richieste concluse." in main


def test_ui_19_moduli_scorrevoli(page):
    """UI-19 (asked by the user on 27/11/2026). Search by conditions: for edition and years only the values that the
    chosen condition needs (none for «qualsiasi», one for «uguale a», two for «compreso tra»); a hidden value is not
    sent. Book form: «Inserisci» and «Annulla» stay visible at the bottom of the window while scrolling."""
    page.goto(page.site + "/ricerca")
    first, second = page.locator('input[name="anno"]'), page.locator('input[name="anno_a"]')
    assert first.is_hidden() and second.is_hidden()
    page.select_option("#c-anno-op", "uguale")
    assert first.is_visible() and second.is_hidden()
    page.select_option("#c-anno-op", "tra")
    assert first.is_visible() and second.is_visible()
    first.fill("1980")
    second.fill("1990")
    page.select_option("#c-anno-op", "maggiore")  # the second value is not needed any more
    assert second.is_hidden()
    page.click("button:has-text('Cerca')")
    page.wait_for_url("**/libri?**")
    assert "anno_a=" not in page.url and "anno=1980" in page.url
    assert "L'anno di pubblicazione è maggiore di 1980" in page.inner_text("main")
    page.goto(page.site + "/ricerca?anno_op=tra&anno=1980&anno_a=2000")  # a search to change: values visible
    assert first.is_visible() and second.is_visible() and second.input_value() == "2000"

    login(page, "giulia.bianchi")
    page.goto(page.site + "/libri/nuovo")
    button = page.locator("button[value=verifica]")
    box = button.bounding_box()
    assert box["y"] + box["height"] <= 900  # visible at the top of the long form
    page.locator("#f-title").focus()
    assert page.locator("#f-notes").bounding_box()["y"] > 900  # the form is longer than the window
    page.mouse.wheel(0, 700)
    page.wait_for_timeout(200)
    box = button.bounding_box()
    assert 0 <= box["y"] and box["y"] + box["height"] <= 900
