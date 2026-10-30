"""Acceptance tests RF-12 (insert), RF-13 (change) and RF-14 (delete) a book."""
from helpers import page_text


def test_rf12_1_libro_non_corretto(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(year="2033", isbn="978-1-7185-0270-4", period_first=["2025"], period_last=["2024"],
                              tag=[data.tag("Liceo scientifico"), data.tag("Laurea triennale")])
    response = browser.post("/libri/nuovo", form)
    page = page_text(response)
    for message in ("Il libro non è corretto: correggi i dati segnalati.",
                    "L'anno di pubblicazione non può essere successivo all'anno in corso (2026).",
                    "L'ISBN non è valido: la cifra di controllo non è corretta.",
                    "Scegli almeno un tag tra gli argomenti.",
                    "In ogni periodo il primo anno accademico non può essere successivo all'ultimo."):
        assert message in page
    html = response.get_data(as_text=True)
    assert 'value="Python Crash Course"' in html and 'value="2033"' in html and 'value="978-1-7185-0270-4"' in html
    assert data.count("requests") == 7


def test_rf12_2_duplicato_conferma_richiesta(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form()
    page = page_text(browser.post("/libri/nuovo", form))
    assert ("Possibile duplicato: nel catalogo c'è già «Python Crash Course» di Eric Matthes, edizione 3, 2023, "
            "senza ISBN, con lo stesso titolo, gli stessi autori, la stessa edizione e lo stesso anno. "
            "Vuoi proseguire con l'inserimento?") in page
    assert "Torna al modulo" in page and "Prosegui" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "prosegui"}))
    assert ("Vuoi chiedere di inserire il libro «Python Crash Course» (2023)? Il libro sarà inserito quando "
            "l'amministratore approverà la richiesta.") in page
    assert "Chiedi l'inserimento" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert ("Richiesta registrata: il libro «Python Crash Course» sarà inserito quando l'amministratore approverà "
            "la richiesta.") in page
    pending = page.split("Richieste concluse")[0]
    assert pending.index("Sala riunioni, armadio 2") < pending.index("Aggiunta di un libro Python Crash Course")
    assert data.count("books") == 14
    request = data.request_data(data.request_id("Python Crash Course"))
    assert request["isbn"] == "978-1-7185-0270-3" and request["periods"] == [[2024, 2025]]


def test_rf12_3_annulla(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form()
    response = browser.post("/libri/nuovo", {**form, "azione": "modifica"})
    page = page_text(response)
    assert "Possibile duplicato" not in page and "Vuoi chiedere" not in page
    assert 'value="Python Crash Course"' in response.get_data(as_text=True)
    browser.post("/libri/nuovo", {**form, "azione": "prosegui"})
    response = browser.post("/libri/nuovo", {**form, "azione": "modifica"})  # «Annulla» of the confirmation
    assert 'value="978-1-7185-0270-3"' in response.get_data(as_text=True)
    assert data.count("requests") == 7


def test_rf12_4_isbn_anno_edizione(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(isbn="978-0-262-03384-8", edition="0", year="1941", period_first=[], period_last=[])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Un altro libro ha già questo ISBN: «Introduction to Algorithms»." in page
    assert "L'edizione deve essere un numero intero maggiore o uguale a 1." in page
    assert "L'anno di pubblicazione non può essere precedente al 1942." in page
    # the same ISBN written as ISBN-10 is the same book
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(isbn="0-262-03384-4")))
    assert "Un altro libro ha già questo ISBN: «Introduction to Algorithms»." in page


def test_rf12_5_periodi(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Libro di prova", isbn="", period_first=["2020", "2023", "2024"],
                              period_last=["2021", "2025", "2024"])
    page = page_text(browser.post("/libri/nuovo", form))
    assert ("Il primo anno accademico di ogni periodo deve finire nell'anno di pubblicazione (2023) o dopo."
            in page)
    assert "I periodi di utilizzo non possono sovrapporsi." in page
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(period_first=["2025"], period_last=["2026"])))
    assert "Nessun periodo può finire dopo l'anno accademico in corso (2025/26)." in page
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert ">2025/26</option>" in html and ">2026/27</option>" not in html and ">1942/43</option>" in html


def test_rf12_6_libro_corretto(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.author("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Possibile duplicato" not in page
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Algoritmi e programmazione» sarà inserito" in page


def test_rf12_isbn10_salvato_come_isbn13(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Un libro nuovo", isbn="0-13-110363-6", period_first=[], period_last=[])
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    assert data.request_data(data.request_id("Un libro nuovo"))["isbn"] == "978-0-13-110363-4"


def test_rf13_1_modifica(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    assert 'value="Modern Operating Systems"' in browser.get(f"/libri/{book}/modifica").get_data(as_text=True)
    form = data.book_form(book, location=data.location("Sala lettura, scaffale A3"), notes="Copia con dedica")
    page = page_text(browser.post(f"/libri/{book}/modifica", form))
    assert ("Vuoi chiedere di modificare il libro «Modern Operating Systems» (2014)? Il libro sarà modificato quando "
            "l'amministratore approverà la richiesta.") in page
    page = page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}))
    assert ("Richiesta registrata: il libro «Modern Operating Systems» sarà modificato quando l'amministratore "
            "approverà la richiesta.") in page
    assert "Dato Prima Dopo Locazione Sala lettura, scaffale B3 Sala lettura, scaffale A3 Note — Copia con dedica" in page
    assert data.request_data(data.request_id("Modern Operating Systems")) == {
        "location": data.location("Sala lettura, scaffale A3"), "notes": "Copia con dedica"}
    assert data.book_data(book)["location"] == data.location("Sala lettura, scaffale B3")  # not changed yet


def test_rf13_2_traduzione_circolare(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The C Programming Language")
    page = page_text(browser.post(f"/libri/{book}/modifica",
                                  data.book_form(book, original=data.book("Il linguaggio C"))))
    assert ("Il libro scelto è già, direttamente o attraverso altre traduzioni, una traduzione di questo libro."
            in page)
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, original=book)))
    assert "Un libro non può essere la traduzione di sé stesso." in page
    assert data.count("requests") == 7


def test_rf13_3_duplicato(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("JavaScript: The Good Parts")
    form = data.book_form(book, title="Python Crash Course", author=[data.author("Matthes", "Eric")], edition="3",
                          year="2023", isbn="")
    page = page_text(browser.post(f"/libri/{book}/modifica", form))
    assert "Possibile duplicato: nel catalogo c'è già «Python Crash Course»" in page
    assert "Vuoi proseguire con la modifica?" in page
    page = page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di modificare il libro «JavaScript: The Good Parts» (2008)?" in page


def test_rf13_4_nessun_cambiamento(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Think Python")
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book)))
    assert "Non hai cambiato nessun dato del libro." in page
    assert data.count("requests") == 7


def test_rf14_1_eliminazione(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The UNIX Programming Environment")
    page = browser.text(f"/libri/{book}/elimina")
    assert ("Vuoi chiedere di eliminare il libro «The UNIX Programming Environment» (1984)? Il libro sarà eliminato "
            "quando l'amministratore approverà la richiesta.") in page
    page = page_text(browser.post(f"/libri/{book}/elimina"))
    assert ("Richiesta registrata: il libro «The UNIX Programming Environment» sarà eliminato quando "
            "l'amministratore approverà la richiesta.") in page
    assert data.count("books") == 14


def test_rf14_2_libro_con_traduzione(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The C Programming Language")
    message = "Il libro «The C Programming Language» non può essere eliminato: «Il linguaggio C» è una sua traduzione."
    assert message in browser.text(f"/libri/{book}/elimina")
    assert message in page_text(browser.post(f"/libri/{book}/elimina"))
    assert data.count("requests") == 7


def test_rf14_3_solo_contributori(browser, data):
    book = data.book("Think Python")
    html = browser.get(f"/libri/{book}").get_data(as_text=True)
    assert f"/libri/{book}/modifica" not in html and f"/libri/{book}/elimina" not in html
    assert "Accedi per continuare." in browser.text(f"/libri/{book}/modifica")
    browser.login("admin")
    html = browser.get(f"/libri/{book}").get_data(as_text=True)
    assert f"/libri/{book}/modifica" not in html
    response = browser.get(f"/libri/{book}/modifica")
    assert response.status_code == 403
    assert "Non hai il permesso di vedere questa pagina." in page_text(response)
    assert browser.get("/libri/nuovo").status_code == 403
