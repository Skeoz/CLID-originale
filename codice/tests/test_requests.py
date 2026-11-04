"""Acceptance tests RF-29..RF-35: requests."""
import re

from helpers import page_text


def test_rf29_1_mie_richieste(browser):
    browser.login("giulia.bianchi")
    response = browser.get("/richieste/mie")
    page = page_text(response)
    assert "Le mie richieste In attesa Esiti Richieste in attesa 2 in attesa" in page  # two tabs, like «Gestione Dati»
    html = response.get_data(as_text=True)
    assert '<a href="/richieste/mie" class="active">In attesa</a>' in html
    assert html.count('href="/richieste/esiti"') == 1  # only the tab: one item of the menu for the requests
    assert page.index("Il linguaggio C") < page.index("Sala riunioni, armadio 2")
    assert "Modifica di un libro Il linguaggio C Chiesta il 24/10/2026 alle 16:05" in page
    assert ("Locazione Sala lettura, scaffale B2 Sala lettura, scaffale B3 Anni accademici di utilizzo "
            "2019/20–2022/23, 2024/25 2019/20–2022/23, 2024/25–2025/26") in page
    assert "Eliminazione di una locazione Sala riunioni, armadio 2" in page and "Nome Sala riunioni, armadio 2" in page
    assert len(re.findall(r"\bRitira\b", page)) == 2
    for concluded in ("Apogeo", "McGraw Hill", "Approvata", "Rifiutata"):
        assert concluded not in page  # they are in the tab «Esiti»
    assert not re.search(r"\bElimina\b", page)
    assert "Zanichelli" not in page and "Rust" not in page  # requests of other contributors


def test_rf31_1_esiti(browser):
    browser.login("giulia.bianchi")
    response = browser.get("/richieste/esiti")
    page = page_text(response)
    assert "Le mie richieste In attesa Esiti Esiti delle richieste 3 concluse" in page
    assert "Esito: Approvata Rifiutata" in page
    html = response.get_data(as_text=True)
    assert '<a href="/richieste/esiti" class="active">Esiti</a>' in html
    assert '<a href="/richieste/mie" class="active">Le mie richieste</a>' in html  # the item of the menu
    assert page.index("Apogeo") < page.index("McGraw Hill") < page.index("Mario Rossi")
    assert "Aggiunta di un editore Apogeo Chiesta il 21/10/2026 alle 15:40 Approvata il 23/10/2026" in page
    assert "Modifica di un editore McGraw Hill Chiesta il 19/10/2026 alle 10:05 Rifiutata il 22/10/2026" in page
    assert ("Messaggio dell'amministratore Sui libri del catalogo l'editore è stampato come «McGraw Hill»: lasciamo "
            "il nome com'è.") in page
    assert "Eliminazione di un donatore Mario Rossi Chiesta il 15/10/2026 alle 17:30 Rifiutata il 16/10/2026" in page
    assert len(re.findall(r"\bElimina\b", page)) == 3
    assert "Il linguaggio C" not in page and "Ritira" not in page  # the pending requests are not here
    assert "Zanichelli" not in page and "Rust" not in page  # requests of other contributors
    assert '<p class="back-link"><a href="/">← Pagina iniziale</a></p>' in html


def test_rf30_1_ritira(browser, other_browser, data):
    browser.login("giulia.bianchi")
    request_id = data.request_id("Sala riunioni, armadio 2")
    page = browser.text(f"/richieste/mie?ritira={request_id}")
    assert ("Vuoi ritirare la richiesta «Eliminazione di una locazione: Sala riunioni, armadio 2»? La richiesta sarà "
            "scartata.") in page
    page = page_text(browser.post(f"/richieste/{request_id}/ritira"))
    assert "Richiesta ritirata." in page
    assert "1 in attesa" in page and "Sala riunioni, armadio 2" not in page
    other_browser.login("admin")
    assert "Sala riunioni, armadio 2" not in other_browser.text("/richieste")


def test_rf32_1_elimina_conclusa(browser, data):
    browser.login("giulia.bianchi")
    request_id = data.request_id("Apogeo", status="approved")
    assert "Vuoi eliminare la richiesta conclusa «Aggiunta di un editore: Apogeo»?" in browser.text(
        f"/richieste/esiti?elimina={request_id}")
    page = page_text(browser.post(f"/richieste/{request_id}/elimina"))
    assert "Richiesta eliminata." in page
    assert "Esiti delle richieste 2 concluse" in page and "Apogeo" not in page
    # a pending request cannot be deleted as concluded, nor a concluded one withdrawn
    assert browser.post(f"/richieste/{data.request_id('Il linguaggio C')}/elimina").status_code == 404
    rejected = data.request_id("Mario Rossi", status="rejected")
    assert browser.post(f"/richieste/{rejected}/ritira").status_code == 404


def test_rf33_1_richieste_in_attesa(browser):
    browser.login("admin")
    page = browser.text("/richieste")
    assert "Richieste in attesa 4 richieste" in page
    order = [page.index(name) for name in ("Il linguaggio C", "Rust", "Zanichelli", "Sala riunioni, armadio 2")]
    assert order == sorted(order)
    assert "Chiesta da giulia.bianchi il 24/10/2026 alle 16:05" in page
    assert "Chiesta da luca.neri il 25/10/2026 alle 09:30" in page
    assert "Nome Rust Tipo argomento Super-tag Linguaggi di programmazione" in page
    assert "Dato Prima Dopo Locazione Sala lettura, scaffale B2 Sala lettura, scaffale B3" in page
    assert "Contributore: Tutti" in page
    assert "giulia.bianchi (2)" in page and "luca.neri (1)" in page and "sara.gialli (1)" in page
    assert len(re.findall(r"\bApprova\b", page)) == 4 and len(re.findall(r"\bRifiuta\b", page)) == 4
    page = browser.text("/richieste?contributore=giulia.bianchi")
    assert "← Tutte le richieste" in page
    assert "Richieste di giulia.bianchi 2 richieste" in page
    assert "Rust" not in page and "Zanichelli" not in page


def test_rf34_1_approva(browser, other_browser, data):
    browser.login("admin")
    zanichelli = data.request_id("Zanichelli")
    page = browser.text(f"/richieste?approva={zanichelli}")
    assert ("Vuoi approvare la richiesta di sara.gialli «Aggiunta di un editore: Zanichelli»? L'editore sarà "
            "inserito e sara.gialli vedrà l'esito in «Le mie richieste».") in page
    page = page_text(browser.post(f"/richieste/{zanichelli}/approva"))
    assert ("Richiesta approvata: l'editore «Zanichelli» è stato inserito. sara.gialli vedrà l'esito in «Le mie "
            "richieste».") in page
    assert "Richieste in attesa 3 richieste" in page
    assert data.publisher("Zanichelli") is not None

    page = page_text(browser.post(f"/richieste/{data.request_id('Il linguaggio C')}/approva"))
    assert "Richiesta approvata: il libro «Il linguaggio C» è stato modificato." in page
    book = data.book_data(data.book("Il linguaggio C"))
    assert book["location"] == data.location("Sala lettura, scaffale B3")
    assert book["periods"] == [[2019, 2022], [2024, 2025]]
    assert book["tags"] == sorted([data.tag("C"), data.tag("Istituto tecnico"), data.tag("Laurea triennale")])

    page = page_text(browser.post(f"/richieste/{data.request_id('Sala riunioni, armadio 2')}/approva"))
    assert "Richiesta approvata: la locazione «Sala riunioni, armadio 2» è stata eliminata." in page
    assert data.location("Sala riunioni, armadio 2") is None

    page = page_text(browser.post(f"/richieste/{data.request_id('Rust')}/approva"))
    assert "Richiesta approvata: il tag «Rust» è stato aggiunto." in page
    assert data.value("SELECT parent_id FROM tag_parents WHERE tag_id = ?", data.tag("Rust")) == \
        data.tag("Linguaggi di programmazione")

    other_browser.login("giulia.bianchi")
    assert "0 in attesa" in other_browser.text("/richieste/mie")
    page = other_browser.text("/richieste/esiti")
    assert "5 concluse" in page
    assert "Il linguaggio C Chiesta il 24/10/2026 alle 16:05 Approvata il 27/10/2026" in page


def test_rf34_2_approva_libro(browser, other_browser, data):
    other_browser.login("giulia.bianchi")
    other_browser.post("/libri/nuovo", {**data.new_book_form(), "azione": "conferma"})
    browser.login("admin")
    request_id = data.request_id("Python Crash Course")
    assert ("Vuoi approvare la richiesta di giulia.bianchi «Aggiunta di un libro: Python Crash Course»? Il libro sarà "
            "inserito nel catalogo e giulia.bianchi vedrà l'esito in «Le mie richieste».") in browser.text(
        f"/richieste?approva={request_id}")
    page = page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert ("Richiesta approvata: il libro «Python Crash Course» è stato inserito nel catalogo. giulia.bianchi vedrà "
            "l'esito in «Le mie richieste».") in page
    assert data.count("books") == 15
    assert "15 libri in totale" in browser.text("/")


def test_rf34_3_dati_non_piu_corretti(browser, other_browser, data):
    other_browser.login("giulia.bianchi")
    other_browser.post("/dati/editori/nuovo", {"name": "Hoepli", "azione": "conferma"})
    other_browser.logout()
    other_browser.login("luca.neri")
    other_browser.post("/dati/editori/nuovo", {"name": "Hoepli", "azione": "conferma"})
    first, second = [row[0] for row in data.all("SELECT id FROM requests WHERE name = 'Hoepli' ORDER BY id")]
    browser.login("admin")
    assert "Richiesta approvata" in page_text(browser.post(f"/richieste/{first}/approva"))
    page = page_text(browser.post(f"/richieste/{second}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: Esiste già un editore con "
            "questo nome. Puoi rifiutarla con un messaggio per il contributore.") in page
    assert data.value("SELECT status FROM requests WHERE id = ?", second) == "pending"
    assert data.count("publishers", "name = 'Hoepli'") == 1


def test_rf34_3_libro_eliminato_nel_frattempo(browser, other_browser, data):
    """A change of a book that does not exist any more cannot be approved."""
    other_browser.login("giulia.bianchi")
    book = data.book("The UNIX Programming Environment")
    other_browser.post(f"/libri/{book}/elimina")
    form = data.book_form(book, notes="Da rilegare", azione="conferma")
    other_browser.post(f"/libri/{book}/modifica", form)
    deletion, change = [row[0] for row in data.all(
        "SELECT id FROM requests WHERE name = 'The UNIX Programming Environment' ORDER BY id")]
    browser.login("admin")
    assert "è stato eliminato dal catalogo" in page_text(browser.post(f"/richieste/{deletion}/approva"))
    assert "Il libro non esiste più." in page_text(browser.post(f"/richieste/{change}/approva"))


def test_rf35_1_rifiuta(browser, other_browser, data):
    browser.login("admin")
    rust = data.request_id("Rust")
    page = browser.text(f"/richieste?rifiuta={rust}")
    assert "Messaggio per il contributore (facoltativo)" in page
    assert ("Vuoi rifiutare la richiesta di luca.neri «Aggiunta di un tag: Rust»? luca.neri vedrà l'esito e il "
            "messaggio in «Le mie richieste».") in page
    page = page_text(browser.post(f"/richieste/{rust}/rifiuta",
                                  {"messaggio": "Nessun libro del catalogo parla ancora di Rust."}))
    assert "Richiesta rifiutata: luca.neri vedrà l'esito in «Le mie richieste»." in page
    assert data.tag("Rust") is None
    other_browser.login("luca.neri")
    page = other_browser.text("/richieste/esiti")
    assert "Rust Chiesta il 25/10/2026 alle 09:30 Rifiutata il 27/10/2026" in page
    assert "Messaggio dell'amministratore Nessun libro del catalogo parla ancora di Rust." in page


def test_rf35_rifiuto_senza_messaggio_e_filtro(browser, data):
    browser.login("admin")
    request_id = data.request_id("Il linguaggio C")
    page = page_text(browser.post(f"/richieste/{request_id}/rifiuta",
                                  {"messaggio": "", "contributore": "giulia.bianchi"}))
    assert "Richiesta rifiutata" in page and "Richieste di giulia.bianchi 1 richiesta" in page
    assert data.value("SELECT message FROM requests WHERE id = ?", request_id) is None


def test_richieste_solo_ruoli_giusti(browser, data):
    browser.login("giulia.bianchi")
    assert browser.get("/richieste").status_code == 403
    assert browser.post(f"/richieste/{data.request_id('Rust')}/approva").status_code == 403
    browser.logout()
    browser.login("admin")
    assert browser.get("/richieste/mie").status_code == 403
    assert browser.get("/richieste/esiti").status_code == 403


def test_numero_di_un_libro_eliminato_non_riusato(browser, other_browser, data):
    """The number of a deleted book is never given to a new book (requests refer to it)."""
    browser.login("admin")
    book = data.book("Reti di calcolatori")  # the last book added
    other_browser.login("giulia.bianchi")
    other_browser.post(f"/libri/{book}/elimina")
    browser.post(f"/richieste/{data.request_id('Reti di calcolatori')}/approva")
    assert data.book("Reti di calcolatori") is None
    other_browser.post("/libri/nuovo", {**data.new_book_form(title="Libro nuovo", isbn=""), "azione": "conferma"})
    browser.post(f"/richieste/{data.request_id('Libro nuovo')}/approva")
    assert data.book("Libro nuovo") > book
