"""Acceptance tests RF-13 (insert), RF-14 (change), RF-15 (new data of a book) and RF-16 (delete) a book."""
from clid import books, db
from helpers import page_text

TAOCP = "The Art of Computer Programming. Volume 1: Fundamental Algorithms"


def test_rf13_1_libro_non_corretto(browser, data):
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


def test_rf13_2_duplicato_conferma_richiesta(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form()
    page = page_text(browser.post("/libri/nuovo", form))
    assert ("Possibile duplicato: nel catalogo c'è già «Python Crash Course» di Eric Matthes (No Starch Press, "
            "edizione 3, 2023, inglese, a stampa, senza ISBN). Vuoi proseguire con l'inserimento?") in page
    assert "Torna al modulo" in page and "Prosegui" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "prosegui"}))
    assert ("Vuoi chiedere di inserire il libro «Python Crash Course» (2023)? Il libro sarà inserito quando "
            "l'amministratore approverà la richiesta.") in page
    assert "Chiedi l'inserimento" in page
    response = browser.post("/libri/nuovo", {**form, "azione": "conferma"}, follow=False)
    assert response.status_code == 302 and response.location == "/libri/nuovo"  # stays where it is
    response = browser.get(response.location)
    page = page_text(response)
    assert ("Richiesta registrata: il libro «Python Crash Course» sarà inserito quando l'amministratore approverà "
            "la richiesta.") in page
    assert "Inserimento di un libro" in page and 'value="Python Crash Course"' not in response.get_data(as_text=True)
    pending = browser.text("/richieste/mie")
    assert pending.index("Sala riunioni, armadio 2") < pending.index("Aggiunta di un libro Python Crash Course")
    assert data.count("books") == 14
    request = data.request_data(data.request_id("Python Crash Course"))
    assert request["isbn"] == "978-1-7185-0270-3" and request["periods"] == [[2024, 2025]]


def test_rf13_3_annulla(browser, data):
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


def test_rf13_4_isbn_anno_edizione(browser, data):
    """Since 27/11/2026 the same ISBN of another book is not an error (only a possible duplicate, RF-13.17)."""
    browser.login("giulia.bianchi")
    form = data.new_book_form(isbn="978-0-262-03384-8", edition="0", year="1941", period_first=[], period_last=[])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "L'edizione deve essere un numero intero maggiore o uguale a 1." in page
    assert "L'anno di pubblicazione non può essere precedente al 1942." in page
    assert "Un altro libro ha già questo ISBN" not in page and "Il libro non è corretto" in page


def test_rf13_18_stesso_isbn_possibile_duplicato(browser, data):
    """Requirements of 27/11/2026: two books may have the same ISBN (for example two copies); the application
    only says that it is a possible duplicate and asks whether to go on, also if the ISBN is written as ISBN-10."""
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Algoritmi: seconda copia", isbn="0-262-03384-4", period_first=[],
                              period_last=[])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Il libro non è corretto" not in page
    assert ("Possibile duplicato: nel catalogo c'è già «Introduction to Algorithms» di Thomas H. Cormen, "
            "Charles E. Leiserson, Ronald L. Rivest, Clifford Stein (MIT Press, edizione 3, 2009, inglese, a stampa, "
            "con lo stesso ISBN 978-0-262-03384-8), diverso per il titolo, gli autori, l'editore e l'anno di "
            "pubblicazione. Vuoi proseguire con l'inserimento?") in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire il libro «Algoritmi: seconda copia» (2023)?" in page
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    assert data.request_data(data.request_id("Algoritmi: seconda copia"))["isbn"] == "978-0-262-03384-8"
    # the same in the change of a book: «Think Python» gets the ISBN of «Introduction to Algorithms»
    think = data.book("Think Python")
    page = page_text(browser.post(f"/libri/{think}/modifica", data.book_form(think, isbn="978-0-262-03384-8")))
    assert "con lo stesso ISBN 978-0-262-03384-8" in page and "Vuoi proseguire con la modifica?" in page


def test_rf13_5_periodi(browser, data):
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


def test_rf13_6_libro_corretto(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.person("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Possibile duplicato" not in page
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Algoritmi e programmazione» sarà inserito" in page


def test_rf13_isbn10_salvato_come_isbn13(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Un libro nuovo", isbn="0-13-110363-6", period_first=[], period_last=[])
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    assert data.request_data(data.request_id("Un libro nuovo"))["isbn"] == "978-0-13-110363-4"


def test_rf14_1_modifica(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    assert 'value="Modern Operating Systems"' in browser.get(f"/libri/{book}/modifica").get_data(as_text=True)
    form = data.book_form(book, location=data.location("Sala lettura, scaffale A3"), notes="Copia con dedica")
    page = page_text(browser.post(f"/libri/{book}/modifica", form))
    assert ("Vuoi chiedere di modificare il libro «Modern Operating Systems» (2014)? Il libro sarà modificato quando "
            "l'amministratore approverà la richiesta.") in page
    response = browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}, follow=False)
    assert response.status_code == 302 and response.location == f"/libri/{book}"  # the detail of the book
    page = page_text(browser.get(response.location))
    assert ("Richiesta registrata: il libro «Modern Operating Systems» sarà modificato quando l'amministratore "
            "approverà la richiesta.") in page
    assert "Locazione Sala lettura, scaffale B3" in page  # the book does not change until it is approved
    page = browser.text("/richieste/mie")  # the request is in «Le mie richieste»
    assert "Dato Prima Dopo Locazione Sala lettura, scaffale B3 Sala lettura, scaffale A3 Note — Copia con dedica" in page
    assert data.request_data(data.request_id("Modern Operating Systems")) == {
        "location": data.location("Sala lettura, scaffale A3"), "notes": "Copia con dedica"}
    assert data.book_data(book)["location"] == data.location("Sala lettura, scaffale B3")  # not changed yet


def test_rf14_2_traduzione_circolare(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The C Programming Language")
    page = page_text(browser.post(f"/libri/{book}/modifica",
                                  data.book_form(book, original=data.book("Il linguaggio C"))))
    assert ("Il libro scelto è già, direttamente o attraverso altre traduzioni, una traduzione di questo libro."
            in page)
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, original=book)))
    assert "Un libro non può essere la traduzione di sé stesso." in page
    assert data.count("requests") == 7


def test_rf14_3_duplicato(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("JavaScript: The Good Parts")
    form = data.book_form(book, title="Python Crash Course", author=[data.person("Matthes", "Eric")], edition="3",
                          year="2023", isbn="")
    page = page_text(browser.post(f"/libri/{book}/modifica", form))
    assert "Possibile duplicato: nel catalogo c'è già «Python Crash Course»" in page
    assert "Vuoi proseguire con la modifica?" in page
    page = page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di modificare il libro «JavaScript: The Good Parts» (2008)?" in page


def test_rf14_4_nessun_cambiamento(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Think Python")
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book)))
    assert "Non hai cambiato nessun dato del libro." in page
    assert data.count("requests") == 7


# --- Year of writing (optional, from 1942, not after the year of publication) -----------------------------

def test_rf13_8_anno_di_scrittura(browser, other_browser, data):
    browser.login("giulia.bianchi")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert '<label for="f-written-year">Anno di scrittura</label>' in html  # optional: no asterisk
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.person("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    for written, message in (
            ("1941", "L'anno di scrittura non può essere precedente al 1942."),
            ("2021", "L'anno di scrittura non può essere successivo all'anno di pubblicazione (2020)."),
            ("duemila", "Scrivi l'anno di scrittura con un numero intero, oppure lascia vuota la casella.")):
        response = browser.post("/libri/nuovo", {**form, "written_year": written, "azione": "conferma"})
        page = page_text(response)
        assert "Il libro non è corretto: correggi i dati segnalati." in page and message in page, written
        assert f'name="written_year" type="number" min="1942" value="{written}"' in response.get_data(as_text=True)
    assert data.count("requests") == 7
    page = page_text(browser.post("/libri/nuovo", {**form, "written_year": "2020"}))  # same year: correct
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page
    page = page_text(browser.post("/libri/nuovo", {**form, "written_year": "2019", "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Algoritmi e programmazione» sarà inserito" in page
    page = browser.text("/richieste/mie")  # the request is in «Le mie richieste»
    assert "Anno di pubblicazione 2020 Anno di scrittura 2019 ISBN —" in page
    request_id = data.request_id("Algoritmi e programmazione")
    assert data.request_data(request_id)["written_year"] == 2019
    other_browser.login("admin")
    assert "Anno di scrittura 2019" in other_browser.text("/richieste")
    other_browser.post(f"/richieste/{request_id}/approva")
    book = data.book("Algoritmi e programmazione")
    assert data.book_data(book)["written_year"] == 2019
    assert "Anno di pubblicazione 2020 Anno di scrittura 2019" in browser.text(f"/libri/{book}")


def test_rf13_8_senza_anno_di_scrittura(browser, data):
    """The year of writing is optional (RF-13.6 leaves it empty)."""
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Un libro senza anno di scrittura", isbn="", period_first=[], period_last=[])
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata" in page
    assert "Anno di scrittura — ISBN —" in browser.text("/richieste/mie")
    assert data.request_data(data.request_id("Un libro senza anno di scrittura"))["written_year"] is None


def test_rf14_5_anno_di_scrittura(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    page = page_text(browser.post(f"/libri/{book}/modifica",
                                  {**data.book_form(book, written_year="2013"), "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Modern Operating Systems» sarà modificato" in page
    assert "Dato Prima Dopo Anno di scrittura — 2013 Gli altri dati" in browser.text("/richieste/mie")
    assert data.request_data(data.request_id("Modern Operating Systems")) == {"written_year": 2013}
    italian = data.book("Il linguaggio C")
    html = browser.get(f"/libri/{italian}/modifica").get_data(as_text=True)
    assert 'name="written_year" type="number" min="1942" value="1988"' in html
    page = page_text(browser.post(f"/libri/{italian}/modifica", data.book_form(italian, year="1985")))
    assert "L'anno di scrittura non può essere successivo all'anno di pubblicazione (1985)." in page
    assert data.count("requests") == 8
    browser.post(f"/libri/{italian}/modifica", {**data.book_form(italian, written_year=""), "azione": "conferma"})
    assert "Dato Prima Dopo Anno di scrittura 1988 — Gli altri dati" in browser.text("/richieste/mie")
    assert data.request_data(data.request_id("Il linguaggio C")) == {"written_year": None}


def test_rf14_6_anno_di_scrittura_non_piu_corretto(browser, other_browser, data):
    book = data.book("Modern Operating Systems")
    browser.login("giulia.bianchi")
    browser.post(f"/libri/{book}/modifica", {**data.book_form(book, written_year="2013"), "azione": "conferma"})
    first = data.request_id("Modern Operating Systems")
    browser.logout()
    browser.login("luca.neri")
    browser.post(f"/libri/{book}/modifica", {**data.book_form(book, year="2012"), "azione": "conferma"})
    second = data.request_id("Modern Operating Systems")
    assert first != second
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{second}/approva"))
    page = page_text(other_browser.post(f"/richieste/{first}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: L'anno di scrittura non "
            "può essere successivo all'anno di pubblicazione (2012).") in page
    assert data.value("SELECT status FROM requests WHERE id = ?", first) == "pending"
    saved = data.book_data(book)
    assert (saved["year"], saved["written_year"]) == (2012, None)


# --- Possible duplicate with at most two different data -------------------------------------------------

def c_language_form(data, **changes):
    """The first edition of «The C Programming Language»: same title as the book in the catalogue (2nd edition,
    1988, with ISBN), except for the case; same authors, in the other order."""
    return data.new_book_form(title="the c programming language",
                              author=[data.person("Ritchie", "Dennis M."), data.person("Kernighan", "Brian W.")],
                              edition="1", year="1978", isbn="978-0-13-110163-0",
                              publisher=data.publisher("Prentice Hall"), tag=[data.tag("C")],
                              period_first=[], period_last=[], **changes)


def test_rf13_9_duplicato_con_due_dati_diversi(browser, data):
    browser.login("giulia.bianchi")
    form = c_language_form(data)
    page = page_text(browser.post("/libri/nuovo", form))
    assert ("Possibile duplicato: nel catalogo c'è già «The C Programming Language» di Brian W. Kernighan, "
            "Dennis M. Ritchie (Prentice Hall, edizione 2, 1988, inglese, a stampa, con ISBN 978-0-13-110362-7), "
            "diverso solo per l'edizione e l'anno di pubblicazione. Vuoi proseguire con l'inserimento?") in page
    assert "Torna al modulo" in page and "Prosegui" in page and "Vuoi chiedere" not in page
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire il libro «the c programming language» (1978)?" in page
    # three different data (edition, year, language): no warning
    page = page_text(browser.post("/libri/nuovo", {**form, "language": "italiano"}))
    assert "Possibile duplicato" not in page and "Vuoi chiedere di inserire il libro" in page
    # the title must be the same except for the case: punctuation counts (and edition and year are different)
    page = page_text(browser.post("/libri/nuovo", {**form, "title": "The C Programming Language!"}))
    assert "Possibile duplicato" not in page and "Vuoi chiedere di inserire il libro" in page
    assert data.count("requests") == 7


def test_rf13_9_dati_nuovi_sono_diversi(browser, data):
    """A new author or publisher (RF-15) is different from those of every book in the catalogue."""
    browser.login("giulia.bianchi")
    author = new_person(browser, last_name="Matthes", first_name="E.")["option"]["id"]
    publisher = new_named(browser, "/libri/editore-nuovo", "No Starch")["option"]["id"]
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(author=[author])))
    assert ("«Python Crash Course» di Eric Matthes (No Starch Press, edizione 3, 2023, inglese, a stampa, "
            "senza ISBN), diverso solo per gli autori.") in page
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(author=[author], publisher=publisher)))
    assert "diverso solo per gli autori e l'editore." in page
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(author=[author], publisher=publisher,
                                                                    language="italiano")))
    assert "Possibile duplicato" not in page


def test_rf13_9_primo_caso_con_tre_dati_diversi(browser, data):
    """Same title ignoring accents and punctuation, same authors, edition and year, one without ISBN: a possible
    duplicate even if publisher, language and format are different."""
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Python: crash course", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"))
    page = page_text(browser.post("/libri/nuovo", form))
    assert ("Possibile duplicato: nel catalogo c'è già «Python Crash Course» di Eric Matthes (No Starch Press, "
            "edizione 3, 2023, inglese, a stampa, senza ISBN), diverso per l'editore, la lingua e il formato.") in page


def test_rf13_10_libro_a_stampa_in_archivio_digitale(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.person("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="stampa",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    response = browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    page = page_text(response)
    assert "Il libro non è corretto: correggi i dati segnalati." in page
    assert "Un libro a stampa non può avere come locazione «Archivio digitale»." in page
    assert 'value="Algoritmi e programmazione"' in response.get_data(as_text=True)
    assert data.count("requests") == 7
    page = page_text(browser.post("/libri/nuovo", {**form, "format": "digitale"}))
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page


def test_rf14_7_libro_a_stampa_in_archivio_digitale(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Think Python")
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, format="stampa")))
    assert "Un libro a stampa non può avere come locazione «Archivio digitale»." in page
    assert data.count("requests") == 7
    form = data.book_form(book, format="stampa", location=data.location("Sala lettura, scaffale A2"))
    assert "Richiesta registrata" in page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}))
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Formato digitale stampa Locazione Archivio digitale Sala lettura, scaffale A2 "
            "Gli altri dati del libro non cambiano.") in page


def ask_change(browser, data, book, username, **changes):
    """`username` asks to change the data of a book; the id of the request."""
    browser.login(username)
    browser.post(f"/libri/{book}/modifica", {**data.book_form(book, **changes), "azione": "conferma"})
    browser.logout()
    return data.request_id(data.book_data(book)["title"])


def test_rf14_8_archivio_digitale_all_approvazione(browser, other_browser, data):
    book = data.book("JavaScript: The Good Parts")
    away, archive = data.location("Non presente al momento"), data.location("Archivio digitale")
    other_browser.login("admin")
    other_browser.post(f"/richieste/{ask_change(browser, data, book, 'giulia.bianchi', location=away)}/approva")
    assert data.book_data(book)["location"] == away
    to_print = ask_change(browser, data, book, "luca.neri", format="stampa")
    to_archive = ask_change(browser, data, book, "giulia.bianchi", location=archive)
    assert to_print != to_archive
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{to_print}/approva"))
    page = page_text(other_browser.post(f"/richieste/{to_archive}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: Un libro a stampa non può "
            "avere come locazione «Archivio digitale».") in page
    assert data.value("SELECT status FROM requests WHERE id = ?", to_archive) == "pending"
    saved = data.book_data(book)
    assert (saved["format"], saved["location"]) == ("stampa", away)


DIGITAL_LOCATIONS = "Un libro digitale può avere come locazione solo «Archivio digitale» o «Non presente al momento»."


def test_rf13_11_libro_digitale_fuori_dall_archivio(browser, data):
    browser.login("giulia.bianchi")
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.person("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Sala lettura, scaffale A2"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    new_location = new_named(browser, "/libri/locazione-nuova", "Server del dipartimento")["option"]["id"]
    for location in (form["location"], new_location):
        response = browser.post("/libri/nuovo", {**form, "location": location, "azione": "conferma"})
        page = page_text(response)
        assert "Il libro non è corretto: correggi i dati segnalati." in page and DIGITAL_LOCATIONS in page
        assert 'value="Algoritmi e programmazione"' in response.get_data(as_text=True)
    assert data.count("requests") == 7
    for name in ("Non presente al momento", "Archivio digitale"):
        page = page_text(browser.post("/libri/nuovo", {**form, "location": data.location(name)}))
        assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page, name


def test_rf14_9_libro_digitale_fuori_dall_archivio(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The UNIX Programming Environment")
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, format="digitale")))
    assert DIGITAL_LOCATIONS in page
    assert data.count("requests") == 7
    form = data.book_form(book, format="digitale", location=data.location("Archivio digitale"))
    assert "Richiesta registrata" in page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}))
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Formato stampa digitale Locazione Sala lettura, scaffale A2 Archivio digitale "
            "Gli altri dati del libro non cambiano.") in page


def test_rf14_10_libro_digitale_all_approvazione(browser, other_browser, data):
    book = data.book("Computer Organization and Design")
    away = data.location("Non presente al momento")
    assert data.book_data(book)["location"] == away
    to_digital = ask_change(browser, data, book, "luca.neri", format="digitale")
    to_shelf = ask_change(browser, data, book, "giulia.bianchi", location=data.location("Sala lettura, scaffale B2"))
    assert to_digital != to_shelf
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{to_digital}/approva"))
    page = page_text(other_browser.post(f"/richieste/{to_shelf}/approva"))
    assert f"La richiesta non può essere approvata perché i dati non sono più corretti: {DIGITAL_LOCATIONS}" in page
    assert data.value("SELECT status FROM requests WHERE id = ?", to_shelf) == "pending"
    saved = data.book_data(book)
    assert (saved["format"], saved["location"]) == ("digitale", away)


# --- Codes ---------------------------------------------------------------------------------------

def correct_book_form(data, **changes):
    """The book of RF-13.6: correct, not a possible duplicate, with the code suggested for the sample data."""
    form = data.new_book_form(title="Algoritmi e programmazione", author=[data.person("Bianchi", "Anna")],
                              edition="1", year="2020", isbn="", language="italiano", format="digitale",
                              publisher=data.publisher("Apogeo"), location=data.location("Archivio digitale"),
                              donor=data.donor("Mario Rossi"), period_first=[], period_last=[],
                              tag=[data.tag("Algoritmi e strutture dati"), data.tag("Istituto tecnico")])
    form.update(changes)
    return form


def code_field(browser, url):
    """The code written in the field «Codice» of the book form."""
    html = browser.get(url).get_data(as_text=True)
    start = html.index('name="code" value="') + len('name="code" value="')
    return html[start:html.index('"', start)]


def test_rf13_12_codice_proposto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert '<label for="f-code">Codice <span class="req">*</span></label>' in html
    assert html.index('name="code"') < html.index('name="title"')  # the first field of the form
    assert code_field(browser, "/libri/nuovo") == "A015"  # the first code that no book has
    response = browser.post("/libri/nuovo", {**correct_book_form(data), "azione": "conferma"})
    assert "Richiesta registrata" in page_text(response)
    assert 'name="code" value="A016"' in response.get_data(as_text=True)  # A015 is in the pending request
    assert data.request_data(data.request_id("Algoritmi e programmazione"))["code"] == "A015"
    assert "Codice A015" in browser.text("/richieste/mie")
    browser.post(f"/libri/{data.book('JavaScript: The Good Parts')}/elimina")  # code A005
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('JavaScript: The Good Parts')}/approva")
    assert data.book("JavaScript: The Good Parts") is None
    assert code_field(browser, "/libri/nuovo") == "A005"


def test_rf13_12_ordine_dei_codici(app):
    codes = list(books.all_codes())
    assert codes[:3] == ["A001", "A002", "A003"] and codes[997:1000] == ["A998", "A999", "B001"]
    assert codes[-2:] == ["Z998", "Z999"] and len(codes) == 26 * 999
    connection = db.connect(app.config["DATABASE"])
    try:
        assert books.suggested_code(connection) == "A015"
        publisher, location = connection.execute("SELECT publisher_id, location_id FROM books").fetchone()
        connection.executemany(
            "INSERT INTO books (code, title, edition, year, language, format, publisher_id, location_id) "
            "VALUES (?, 'Copia', 1, 2000, 'italiano', 'stampa', ?, ?)",
            [(f"A{number:03d}", publisher, location) for number in range(15, 1000)])
        assert books.suggested_code(connection) == "B001"  # A001...A999 are all used
        connection.execute("DELETE FROM books WHERE code = 'A500'")
        assert books.suggested_code(connection) == "A500"
    finally:
        connection.close()


CODE_RULE = "Il codice deve essere una lettera maiuscola da A a Z seguita da tre cifre (per esempio A001)."


def test_rf13_13_codice_non_corretto(browser, data):
    browser.login("giulia.bianchi")
    form = correct_book_form(data)
    for code, message in (("", "Scrivi il codice."), ("A15", CODE_RULE), ("AB12", CODE_RULE), ("Ä015", CODE_RULE),
                          ("A001", f"Un altro libro ha già questo codice: «{TAOCP}».")):
        response = browser.post("/libri/nuovo", {**form, "code": code})
        page = page_text(response)
        assert "Il libro non è corretto: correggi i dati segnalati." in page and message in page, code
        html = response.get_data(as_text=True)
        assert f'name="code" value="{code}"' in html and 'value="Algoritmi e programmazione"' in html
    assert data.count("requests") == 7
    page = page_text(browser.post("/libri/nuovo", {**form, "code": " b001 ", "azione": "conferma"}))
    assert "Richiesta registrata" in page
    assert data.request_data(data.request_id("Algoritmi e programmazione"))["code"] == "B001"


def test_rf13_14_stesso_codice_in_due_richieste(browser, other_browser, data):
    browser.login("giulia.bianchi")
    browser.post("/libri/nuovo", {**correct_book_form(data), "azione": "conferma"})
    browser.logout()
    browser.login("luca.neri")
    assert code_field(browser, "/libri/nuovo") == "A016"
    form = correct_book_form(data, title="Esercizi di programmazione", code="A015")
    assert "Richiesta registrata" in page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    first, second = data.request_id("Algoritmi e programmazione"), data.request_id("Esercizi di programmazione")
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{first}/approva"))
    page = page_text(other_browser.post(f"/richieste/{second}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: Un altro libro ha già questo "
            "codice: «Algoritmi e programmazione». Puoi rifiutarla con un messaggio per il contributore.") in page
    assert data.value("SELECT status FROM requests WHERE id = ?", second) == "pending"
    assert data.book("Esercizi di programmazione") is None


def test_rf14_11_modifica_del_codice(browser, other_browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    assert code_field(browser, f"/libri/{book}/modifica") == "A011"  # its code, not a suggested one
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, code="A001")))
    assert f"Un altro libro ha già questo codice: «{TAOCP}»." in page
    assert data.count("requests") == 7
    browser.post(f"/libri/{book}/modifica", {**data.book_form(book, code="B001"), "azione": "conferma"})
    assert "Dato Prima Dopo Codice A011 B001" in browser.text("/richieste/mie")
    request = data.request_id("Modern Operating Systems")
    assert data.request_data(request) == {"code": "B001"}
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{request}/approva"))
    assert "Codice B001" in browser.text(f"/libri/{book}")
    assert code_field(browser, "/libri/nuovo") == "A011"  # free again


def test_rf13_15_curatori_e_traduttori(browser, other_browser, data):
    browser.login("giulia.bianchi")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert '<label for="f-authors">Autore(i) <span class="req">*</span></label>' in html
    assert '<label for="f-curators">Curatore(i)</label>' in html  # optional: no asterisk
    assert '<label for="f-translators">Traduttore(i)</label>' in html
    assert '<legend>Persone</legend>' in html  # UI-15
    valli = data.person("Valli", "Giorgio")
    moretti, gallo = data.person("Moretti", "Francesca"), data.person("Gallo", "Marco")
    form = correct_book_form(data, curator=[valli], translator=[moretti, gallo])
    response = browser.post("/libri/nuovo", form)
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page_text(response)
    html = response.get_data(as_text=True)  # still chosen in the form below the question
    assert f'<input type="hidden" name="curator" value="{valli}">' in html
    assert f'<input type="hidden" name="translator" value="{moretti}">' in html
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    assert "Curatore(i) Giorgio Valli Traduttore(i) Marco Gallo, Francesca Moretti Codice A015" in \
        browser.text("/richieste/mie")
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva")
    book = data.book("Algoritmi e programmazione")
    assert data.book_data(book)["curators"] == [valli]
    assert data.book_data(book)["translators"] == sorted([moretti, gallo])
    assert "Curatore(i) Giorgio Valli Traduttore(i) Marco Gallo, Francesca Moretti" in browser.text(f"/libri/{book}")


def test_rf13_17_stessa_persona_in_ruoli_diversi(browser, other_browser, data):
    """Authors, curators and translators are chosen among the same people (requirements of 18/11/2026)."""
    browser.login("giulia.bianchi")
    kernighan, bianchi = data.person("Kernighan", "Brian W."), data.person("Bianchi", "Anna")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    # the three fields propose all the people, also those who were only authors until now
    assert html.count('{"id": %d, "label": "Kernighan, Brian W."}' % kernighan) == 3
    assert html.count('{"id": %d, "label": "Valli, Giorgio"}' % data.person("Valli", "Giorgio")) == 3
    form = correct_book_form(data, curator=[kernighan], translator=[bianchi])
    assert "Richiesta registrata" in page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva")
    book = data.book("Algoritmi e programmazione")
    assert data.book_data(book)["authors"] == [bianchi] and data.book_data(book)["translators"] == [bianchi]
    assert ("Autore(i) Anna Bianchi Curatore(i) Brian W. Kernighan Traduttore(i) Anna Bianchi"
            in browser.text(f"/libri/{book}"))
    page = browser.text("/dati/persone")
    assert "Kernighan Brian W. 4" in page and "Bianchi Anna 1" in page
    assert data.count("people", "last_name = 'Kernighan'") == 1


def test_rf14_12_curatori_e_traduttori(browser, other_browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Reti di calcolatori")
    valli, ferri, gallo = data.person("Valli", "Giorgio"), data.person("Ferri", "Laura"), data.person("Gallo", "Marco")
    html = browser.get(f"/libri/{book}/modifica").get_data(as_text=True)
    assert f'<input type="hidden" name="curator" value="{valli}">' in html
    assert f'<input type="hidden" name="translator" value="{gallo}">' in html
    # the order does not matter, nor a translator chosen twice: the same curators and translators are not a change
    page = page_text(browser.post(f"/libri/{book}/modifica", data.book_form(book, translator=[gallo, gallo])))
    assert "Non hai cambiato nessun dato del libro." in page
    form = data.book_form(book, curator=[], translator=[gallo, ferri])
    page = page_text(browser.post(f"/libri/{book}/modifica", form))
    assert "Vuoi chiedere di modificare il libro «Reti di calcolatori» (2011)?" in page
    browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"})
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Curatore(i) Giorgio Valli — Traduttore(i) Marco Gallo Laura Ferri, Marco Gallo "
            "Gli altri dati del libro non cambiano.") in page
    request = data.request_id("Reti di calcolatori")
    assert data.request_data(request) == {"curators": [], "translators": sorted([ferri, gallo])}
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{request}/approva"))
    assert "Curatore(i) — Traduttore(i) Laura Ferri, Marco Gallo Codice A014" in browser.text(f"/libri/{book}")
    assert data.person("Valli", "Giorgio") == valli  # still among the people


def test_rf16_1_eliminazione(browser, data):
    browser.login("giulia.bianchi")
    browser.get("/libri?ordine=anno&verso=asc")  # the list of the books, sorted by year
    for title, year in (("The UNIX Programming Environment", 1984), ("Think Python", 2015)):
        book = data.book(title)
        browser.get(f"/libri/{book}")
        page = browser.text(f"/libri/{book}/elimina")
        assert (f"Vuoi chiedere di eliminare il libro «{title}» ({year})? Il libro sarà eliminato quando "
                "l'amministratore approverà la richiesta.") in page
        response = browser.post(f"/libri/{book}/elimina", follow=False)
        assert response.status_code == 302 and response.location == "/libri?ordine=anno&verso=asc"
        response = browser.get(response.location)
        page = page_text(response)
        assert (f"Richiesta registrata: il libro «{title}» sarà eliminato quando l'amministratore approverà la "
                "richiesta.") in page
        assert "Libri selezionati" in page and title in page  # still in the list until it is approved
    assert data.count("books") == 14
    page = browser.text("/richieste/mie")
    assert ("Eliminazione di un libro The UNIX Programming Environment" in page
            and "Eliminazione di un libro Think Python" in page)


def test_rf16_4_eliminazione_dalla_pagina_iniziale(browser, data):
    browser.login("giulia.bianchi")
    browser.get("/libri?q=python")
    browser.get("/")  # the featured book is opened from the home page
    book = data.book("Think Python")
    response = browser.post(f"/libri/{book}/elimina", follow=False)
    assert response.status_code == 302 and response.location == "/"
    page = page_text(browser.get("/"))
    assert "Richiesta registrata: il libro «Think Python» sarà eliminato" in page and "La collezione" in page


def test_rf16_2_libro_con_traduzione(browser, data):
    browser.login("giulia.bianchi")
    book = data.book("The C Programming Language")
    message = "Il libro «The C Programming Language» non può essere eliminato: «Il linguaggio C» è una sua traduzione."
    assert message in browser.text(f"/libri/{book}/elimina")
    assert message in page_text(browser.post(f"/libri/{book}/elimina"))
    assert data.count("requests") == 7


def test_rf16_3_solo_contributori(browser, data):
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


# --- RF-15: a new author added while a book is inserted or changed ---------------------------------------

HOMONYM = ("Esiste già una persona con lo stesso nome e cognome: due persone omonime devono avere "
           "entrambe la data di nascita, e date diverse.")


def new_person(client, **fields):
    """The answer (JSON) of the window «Nuovo autore» («Nuovo curatore», «Nuovo traduttore») of the book form."""
    return client.post("/libri/persona-nuova",
                       {"last_name": "", "first_name": "", "birth_date": "", **fields}).get_json()


def test_rf15_1_autore_nuovo(browser, other_browser, data):
    browser.login("giulia.bianchi")
    page = browser.text("/libri/nuovo")
    assert ("Autore(i) * + Nuovo autore Curatore(i) + Nuovo curatore Traduttore(i) + Nuovo traduttore Tag"
            in page)  # no explanation under the buttons, as asked by the user
    answer = new_person(browser, last_name="Martin", first_name="Robert C.", birth_date="1952-12-05")
    assert answer["option"]["label"] == "Martin, Robert C. (05/12/1952) · nuovo"
    form = data.new_book_form(title="Clean Code", author=[answer["option"]["id"]], edition="1", year="2008",
                              isbn="978-0-13-235088-4", publisher=data.publisher("Prentice Hall"),
                              tag=[data.tag("Programmazione"), data.tag("Laurea triennale")],
                              period_first=[], period_last=[])
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Vuoi chiedere di inserire il libro «Clean Code» (2008)?" in page
    assert "Martin, Robert C. (05/12/1952) · nuovo" in page  # still among the authors of the form
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Clean Code» sarà inserito" in page
    assert ("Autore(i) Robert C. Martin (persona nuova) Curatore(i) — Traduttore(i) —"
            in browser.text("/richieste/mie"))
    assert data.person("Martin", "Robert C.") is None  # only in the request, for now
    assert "Martin" not in browser.text("/dati/persone")
    other_browser.login("admin")
    assert "Autore(i) Robert C. Martin (persona nuova)" in other_browser.text("/richieste")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Clean Code')}/approva"))
    assert "Richiesta approvata: il libro «Clean Code» è stato inserito nel catalogo." in page
    author = data.person("Martin", "Robert C.")
    assert data.book_data(data.book("Clean Code"))["authors"] == [author]
    assert data.value("SELECT birth_date FROM people WHERE id = ?", author) == "1952-12-05"
    assert "Martin Robert C. 05/12/1952 1" in browser.text("/dati/persone")


def test_rf15_2_autore_nuovo_non_corretto(browser, data):
    browser.login("giulia.bianchi")
    assert new_person(browser) == {"errors": {"last_name": "Scrivi il cognome."}}
    assert new_person(browser, last_name="Rossi", first_name="Mario") == {"errors": {"last_name": HOMONYM}}
    assert new_person(browser, last_name="Futuro", birth_date="2030-01-01") == \
        {"errors": {"birth_date": "La data di nascita non può essere nel futuro."}}
    # the new people of the same book are checked also between them
    hopper = new_person(browser, last_name="Hopper", first_name="Grace")["option"]["id"]
    assert new_person(browser, last_name="Hopper", first_name="Grace", birth_date="1906-12-09", altro=[hopper]) == \
        {"errors": {"last_name": HOMONYM}}
    # the same data are the same person (for example in another role of the book): no error
    assert new_person(browser, last_name="Hopper", first_name="Grace", altro=[hopper])["option"]["id"] == hopper
    # and again when the book is sent, also if the page was changed by hand
    dated = 'nuovo:{"birth_date": "1906-12-09", "first_name": "Grace", "last_name": "Hopper"}'
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(isbn="", author=[hopper, dated])))
    assert f"La persona nuova «Hopper, Grace» non è corretta: {HOMONYM}" in page
    page = page_text(browser.post("/libri/nuovo", data.new_book_form(isbn="", author=["nuovo:{non valido"])))
    assert "Scegli almeno un autore." in page
    # the same new person twice counts once
    browser.post("/libri/nuovo", {**data.new_book_form(title="Il libro di Grace", isbn="", author=[hopper, hopper]),
                                  "azione": "conferma"})
    assert data.request_data(data.request_id("Il libro di Grace"))["authors"] == [
        {"last_name": "Hopper", "first_name": "Grace", "birth_date": None}]
    assert data.count("requests") == 8


def test_rf15_3_autore_simile(browser):
    browser.login("giulia.bianchi")
    assert new_person(browser, last_name="knuth", first_name="donald e") == \
        {"warning": "Esiste già una persona simile: «Knuth, Donald E. (10/01/1938)». Vuoi proseguire?"}
    answer = new_person(browser, last_name="knuth", first_name="donald e", azione="prosegui")
    assert answer["option"]["label"] == "knuth, donald e · nuovo"


def test_rf15_4_autore_nuovo_nella_modifica(browser, other_browser, data):
    browser.login("giulia.bianchi")
    book, downey = data.book("Think Python"), data.person("Downey", "Allen B.")
    elkner = new_person(browser, last_name="Elkner", first_name="Jeffrey")["option"]["id"]
    form = data.book_form(book, author=[downey, elkner])
    assert "Vuoi chiedere di modificare il libro «Think Python» (2015)?" in page_text(
        browser.post(f"/libri/{book}/modifica", form))
    browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"})
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Autore(i) Allen B. Downey Allen B. Downey, Jeffrey Elkner (persona nuova) "
            "Gli altri dati del libro non cambiano.") in page
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Think Python')}/approva")
    assert data.book_data(book)["authors"] == [downey, data.person("Elkner", "Jeffrey")]


def test_rf15_5_autore_non_piu_corretto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    browser.post("/dati/persone/nuovo", {"last_name": "Hopper", "first_name": "Grace", "birth_date": "",
                                                "azione": "conferma"})
    other_browser.login("luca.neri")
    hopper = new_person(other_browser, last_name="Hopper", first_name="Grace")["option"]["id"]
    form = data.new_book_form(title="Il libro di Grace", isbn="", author=[hopper])
    other_browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    browser.logout()
    browser.login("admin")
    browser.post(f"/richieste/{data.request_id('Hopper, Grace')}/approva")
    page = page_text(browser.post(f"/richieste/{data.request_id('Il libro di Grace')}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: La persona nuova "
            "«Hopper, Grace» non è corretta: Esiste già una persona con lo stesso nome e cognome") in page
    assert data.book("Il libro di Grace") is None and data.count("people", "last_name = 'Hopper'") == 1
    assert data.request_id("Il libro di Grace") is not None  # still pending


def test_rf15_solo_contributori(browser):
    urls = ["/libri/persona-nuova", "/libri/editore-nuovo", "/libri/locazione-nuova", "/libri/donatore-nuovo"]
    fields = {"last_name": "Hopper", "name": "Hoepli"}
    for url in urls:
        assert browser.post(url, fields, follow=False).status_code == 302, url
    browser.login("admin")
    for url in urls:
        assert browser.post(url, fields).status_code == 403, url
    browser.logout()
    browser.login("giulia.bianchi")
    # without the token of the page (a request sent from another site) the check is refused
    for url in urls:
        assert browser.client.post(url, data=fields).status_code == 400, url


# --- RF-15: a new publisher, location or donor added while a book is inserted or changed ---------------------

def new_named(client, url, name, **fields):
    """The answer (JSON) of the window «Nuovo editore», «Nuova locazione» or «Nuovo donatore» of the book form."""
    return client.post(url, {"name": name, **fields}).get_json()


def test_rf15_6_editore_locazione_donatore_nuovi(browser, other_browser, data):
    browser.login("giulia.bianchi")
    page = browser.text("/libri/nuovo")
    # only the buttons, without explanations, as for the authors
    for text in ("+ Nuovo editore Locazione *", "+ Nuova locazione Donatore", "+ Nuovo donatore Persone"):
        assert text in page, text
    publisher = new_named(browser, "/libri/editore-nuovo", "Hoepli")["option"]
    location = new_named(browser, "/libri/locazione-nuova", "Sala lettura, scaffale C1")["option"]
    donor = new_named(browser, "/libri/donatore-nuovo", "Associazione Amici della Biblioteca")["option"]
    assert [publisher["label"], location["label"], donor["label"]] == [
        "Hoepli · nuovo", "Sala lettura, scaffale C1 · nuova", "Associazione Amici della Biblioteca · nuovo"]
    form = data.new_book_form(title="Programmare in Python", author=[data.person("Bianchi", "Anna")], edition="1",
                              year="2024", isbn="", language="italiano", publisher=publisher["id"],
                              location=location["id"], donor=donor["id"], tag=[data.tag("Python")],
                              period_first=[], period_last=[])
    response = browser.post("/libri/nuovo", form)
    assert "Vuoi chiedere di inserire il libro «Programmare in Python» (2024)?" in page_text(response)
    html = response.get_data(as_text=True)
    for option in (publisher, location, donor):  # still chosen in the form
        assert f"data-new selected>{option['label']}</option>" in html, option
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Programmare in Python» sarà inserito" in page
    page = browser.text("/richieste/mie")
    assert ("Editore Hoepli (editore nuovo) Locazione Sala lettura, scaffale C1 (locazione nuova) "
            "Donatore Associazione Amici della Biblioteca (donatore nuovo)") in page
    request = data.request_data(data.request_id("Programmare in Python"))
    assert request["publisher"] == {"name": "Hoepli"} and request["location"] == {"name": "Sala lettura, scaffale C1"}
    # only in the request, for now
    assert data.publisher("Hoepli") is None and "Hoepli" not in browser.text("/dati/editori")
    assert data.location("Sala lettura, scaffale C1") is None and "scaffale C1" not in browser.text("/dati/locazioni")
    assert data.donor("Associazione Amici della Biblioteca") is None and "Amici" not in browser.text("/dati/donatori")

    other_browser.login("admin")
    assert "Editore Hoepli (editore nuovo)" in other_browser.text("/richieste")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Programmare in Python')}/approva"))
    assert "Richiesta approvata: il libro «Programmare in Python» è stato inserito nel catalogo." in page
    book = data.book_data(data.book("Programmare in Python"))
    assert data.publisher("Hoepli") is not None and book["publisher"] == data.publisher("Hoepli")
    assert data.location("Sala lettura, scaffale C1") is not None
    assert book["location"] == data.location("Sala lettura, scaffale C1")
    assert book["donor"] == data.donor("Associazione Amici della Biblioteca") is not None
    assert "Hoepli 1" in browser.text("/dati/editori")  # name and number of books


def test_rf15_7_dati_nuovi_non_corretti(browser, data):
    browser.login("giulia.bianchi")
    assert new_named(browser, "/libri/editore-nuovo", "  ") == {"errors": {"name": "Scrivi il nome."}}
    assert new_named(browser, "/libri/editore-nuovo", "Pearson") == \
        {"errors": {"name": "Esiste già un editore con questo nome."}}
    assert new_named(browser, "/libri/locazione-nuova", "Archivio digitale") == \
        {"errors": {"name": "Esiste già una locazione con questo nome."}}
    assert new_named(browser, "/libri/donatore-nuovo", "Mario Rossi") == \
        {"errors": {"name": "Esiste già un donatore con questo nome."}}
    # and again when the book is sent, also if the page was changed by hand
    form = data.new_book_form(isbn="", publisher='nuovo:{"name": "Pearson"}',
                              location='nuovo:{"name": "Archivio digitale"}', donor='nuovo:{"name": "Mario Rossi"}')
    page = page_text(browser.post("/libri/nuovo", form))
    assert "L'editore nuovo «Pearson» non è corretto: Esiste già un editore con questo nome." in page
    assert "La locazione nuova «Archivio digitale» non è corretta: Esiste già una locazione con questo nome." in page
    assert "Il donatore nuovo «Mario Rossi» non è corretto: Esiste già un donatore con questo nome." in page
    form = data.new_book_form(isbn="", publisher="nuovo:{non valido", location='nuovo:{"name": "  "}',
                              donor='nuovo:["Mario"]')
    page = page_text(browser.post("/libri/nuovo", form))
    assert "Scegli l'editore." in page and "Scegli la locazione." in page  # data not valid: nothing chosen
    assert data.count("requests") == 7


def test_rf15_8_nomi_simili(browser):
    browser.login("giulia.bianchi")
    cases = [("/libri/editore-nuovo", "oreilly media", "Esiste già un editore con un nome simile: «O'Reilly Media»."),
             ("/libri/locazione-nuova", "archivio digitale",
              "Esiste già una locazione con un nome simile: «Archivio digitale»."),
             ("/libri/donatore-nuovo", "biblioteca del dibris",
              "Esiste già un donatore con un nome simile: «Biblioteca del DIBRIS».")]
    for url, name, warning in cases:
        assert new_named(browser, url, name) == {"warning": f"{warning} Vuoi proseguire?"}
        assert new_named(browser, url, name, azione="prosegui")["option"]["label"].startswith(f"{name} · nuov")


def test_rf15_9_dati_nuovi_nella_modifica(browser, other_browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Modern Operating Systems")
    publisher = new_named(browser, "/libri/editore-nuovo", "Pearson Italia")["option"]["id"]
    location = new_named(browser, "/libri/locazione-nuova", "Sala lettura, scaffale C1")["option"]["id"]
    form = data.book_form(book, publisher=publisher, location=location)
    assert "Vuoi chiedere di modificare il libro «Modern Operating Systems» (2014)?" in page_text(
        browser.post(f"/libri/{book}/modifica", form))
    browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"})
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Editore Pearson Pearson Italia (editore nuovo) Locazione Sala lettura, scaffale B3 "
            "Sala lettura, scaffale C1 (locazione nuova) Gli altri dati del libro non cambiano.") in page
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Modern Operating Systems')}/approva")
    saved = data.book_data(book)
    assert saved["publisher"] == data.publisher("Pearson Italia") is not None
    assert saved["location"] == data.location("Sala lettura, scaffale C1") is not None
    assert data.publisher("Pearson") is not None


def test_rf15_10_dato_nuovo_non_piu_corretto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    publisher = new_named(browser, "/libri/editore-nuovo", "Zanichelli")["option"]["id"]
    form = data.new_book_form(title="Informatica per tutti", isbn="", publisher=publisher)
    browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Zanichelli')}/approva")  # the request of sara.gialli
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Informatica per tutti')}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: L'editore nuovo «Zanichelli» "
            "non è corretto: Esiste già un editore con questo nome.") in page
    assert data.book("Informatica per tutti") is None and data.count("publishers", "name = 'Zanichelli'") == 1
    assert data.request_id("Informatica per tutti") is not None  # still pending


# --- RF-15: new curators and translators added while a book is inserted or changed ---------------------------

def test_rf15_11_curatore_e_traduttore_nuovi(browser, other_browser, data):
    browser.login("giulia.bianchi")
    response = browser.get("/libri/nuovo")
    # only the buttons, without explanations, as for the authors
    assert "Curatore(i) + Nuovo curatore Traduttore(i) + Nuovo traduttore Tag" in page_text(response)
    html = response.get_data(as_text=True)
    for role, title, button in (("author", "Nuovo autore", "Aggiungi l&#39;autore"),
                                ("curator", "Nuovo curatore", "Aggiungi il curatore"),
                                ("translator", "Nuovo traduttore", "Aggiungi il traduttore")):
        # the same window for the three roles: surname, name and birth date of a new person
        window = html[html.index(f'<dialog class="modal" id="new-{role}"'):]
        window = window[:window.index("</dialog>")]
        assert 'data-url="/libri/persona-nuova"' in window and f">{title}</h2>" in window, role
        for field in ('name="last_name"', 'name="first_name"', 'name="birth_date"', f">{button}</button>"):
            assert field in window, (role, field)
    curator = new_person(browser, last_name="Fontana", first_name="Carlo")["option"]
    ferri = data.person("Ferri", "Laura")
    translator = new_person(browser, last_name="Galli", first_name="Teresa", altro=[curator["id"]])["option"]
    assert [curator["label"], translator["label"]] == ["Fontana, Carlo · nuovo", "Galli, Teresa · nuovo"]
    form = correct_book_form(data, curator=[curator["id"]], translator=[ferri, translator["id"]])
    response = browser.post("/libri/nuovo", form)
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page_text(response)
    html = response.get_data(as_text=True)  # still among the curators and translators of the form
    assert '<span class="chip-label">Fontana, Carlo · nuovo</span>' in html
    assert '<span class="chip-label">Ferri, Laura</span>' in html
    assert '<span class="chip-label">Galli, Teresa · nuovo</span>' in html
    assert "Richiesta registrata" in page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    page = browser.text("/richieste/mie")
    assert ("Curatore(i) Carlo Fontana (persona nuova) Traduttore(i) Laura Ferri, Teresa Galli (persona "
            "nuova)") in page
    request = data.request_data(data.request_id("Algoritmi e programmazione"))
    assert request["curators"] == [{"last_name": "Fontana", "first_name": "Carlo", "birth_date": None}]
    assert request["translators"] == [ferri, {"last_name": "Galli", "first_name": "Teresa", "birth_date": None}]
    # only in the request, for now
    assert data.person("Fontana", "Carlo") is None and "Fontana" not in browser.text("/dati/persone")
    assert data.person("Galli", "Teresa") is None and "Galli" not in browser.text("/dati/persone")

    other_browser.login("admin")
    assert "Curatore(i) Carlo Fontana (persona nuova)" in other_browser.text("/richieste")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva"))
    assert "Richiesta approvata: il libro «Algoritmi e programmazione» è stato inserito nel catalogo." in page
    book = data.book_data(data.book("Algoritmi e programmazione"))
    assert book["curators"] == [data.person("Fontana", "Carlo")] and data.person("Fontana", "Carlo")
    assert book["translators"] == sorted([ferri, data.person("Galli", "Teresa")])
    page = browser.text("/dati/persone")
    assert "Fontana Carlo 1" in page and "Galli Teresa 1" in page  # name and number of books

    # the same in the change of a book
    java = data.book("Java. Fondamenti di programmazione")
    translator = new_person(browser, last_name="Neri", first_name="Anna")["option"]["id"]
    form = data.book_form(java, translator=data.book_data(java)["translators"] + [translator])
    browser.post(f"/libri/{java}/modifica", {**form, "azione": "conferma"})
    assert ("Traduttore(i) Laura Ferri, Marco Gallo Laura Ferri, Marco Gallo, Anna Neri (persona nuova)"
            in browser.text("/richieste/mie"))
    other_browser.post(f"/richieste/{data.request_id('Java. Fondamenti di programmazione')}/approva")
    assert data.person("Neri", "Anna") in data.book_data(java)["translators"]


def test_rf15_12_curatore_e_traduttore_non_corretti(browser, data):
    browser.login("giulia.bianchi")
    assert new_person(browser, first_name="Giorgio") == {"errors": {"last_name": "Scrivi il cognome."}}
    # Giorgio Valli is already among the people: it is enough to choose him
    assert new_person(browser, last_name="Valli", first_name="Giorgio") == {"errors": {"last_name": HOMONYM}}
    assert new_person(browser, last_name="valli", first_name="giorgio.") == \
        {"warning": "Esiste già una persona simile: «Valli, Giorgio». Vuoi proseguire?"}
    answer = new_person(browser, last_name="valli", first_name="giorgio.", azione="prosegui")
    assert answer["option"]["label"] == "valli, giorgio. · nuovo"
    # the new people of the same book are checked also between them
    galli = new_person(browser, last_name="Galli", first_name="Teresa")["option"]["id"]
    assert new_person(browser, last_name="Galli", first_name="Teresa", birth_date="1970-02-01", altro=[galli]) == \
        {"errors": {"last_name": HOMONYM}}
    assert new_person(browser, last_name="galli", first_name="teresa", altro=[galli]) == \
        {"warning": "Esiste già una persona simile: «Galli, Teresa». Vuoi proseguire?"}
    # and again when the book is sent, also if the page was changed by hand
    dated = 'nuovo:{"birth_date": "1970-02-01", "first_name": "Teresa", "last_name": "Galli"}'
    page = page_text(browser.post("/libri/nuovo", correct_book_form(data, translator=[galli, dated])))
    assert "Il libro non è corretto" in page
    assert f"La persona nuova «Galli, Teresa» non è corretta: {HOMONYM}" in page
    form = correct_book_form(data, curator=['nuovo:{"last_name": "Valli", "first_name": "Giorgio"}',
                                            "nuovo:{non valido"])
    page = page_text(browser.post("/libri/nuovo", form))
    assert f"La persona nuova «Valli, Giorgio» non è corretta: {HOMONYM}" in page
    page = page_text(browser.post("/libri/nuovo", correct_book_form(data, curator=["9999"])))
    assert "Un curatore scelto non esiste più: toglilo e sceglilo di nuovo." in page
    page = page_text(browser.post("/libri/nuovo", correct_book_form(data, translator=["9999"])))
    assert "Un traduttore scelto non esiste più: toglilo e sceglilo di nuovo." in page
    assert data.count("requests") == 7


def test_rf15_13_curatore_nuovo_non_piu_corretto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    browser.post("/dati/persone/nuovo", {"last_name": "Fontana", "first_name": "Carlo", "azione": "conferma"})
    browser.logout()
    browser.login("luca.neri")
    curator = new_person(browser, last_name="Fontana", first_name="Carlo")["option"]["id"]
    browser.post("/libri/nuovo", {**correct_book_form(data, curator=[curator]), "azione": "conferma"})
    other_browser.login("admin")
    approved = other_browser.post(f"/richieste/{data.request_id('Fontana, Carlo')}/approva")
    assert "Richiesta approvata: la persona «Fontana, Carlo» è stata inserita." in page_text(approved)
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: La persona nuova "
            f"«Fontana, Carlo» non è corretta: {HOMONYM}") in page
    assert data.book("Algoritmi e programmazione") is None
    assert data.count("people", "last_name = 'Fontana'") == 1
    assert data.request_id("Algoritmi e programmazione") is not None  # still pending


def test_rf15_14_persona_nuova_in_due_ruoli(browser, other_browser, data):
    """RF-15: the new datum is a person, that can be an author and also a translator of the same book."""
    browser.login("giulia.bianchi")
    neri = new_person(browser, last_name="Neri", first_name="Anna")["option"]
    # written again in the window of another role, it is recognized as the same person (no warning)
    assert new_person(browser, last_name="Neri", first_name="Anna", altro=[neri["id"]]) == {"option": neri}
    form = correct_book_form(data, author=[neri["id"]], translator=[neri["id"]])
    response = browser.post("/libri/nuovo", form)
    html = response.get_data(as_text=True)
    # in the form sent again the new person can be chosen in every role, also where it is not chosen yet
    assert html.count(r'"label": "Neri, Anna \u00b7 nuovo"') == 3  # in JSON the dot is written \u00b7
    assert "Richiesta registrata" in page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    other_browser.login("admin")
    other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva")
    book = data.book_data(data.book("Algoritmi e programmazione"))
    neri_id = data.person("Neri", "Anna")
    assert data.count("people", "last_name = 'Neri'") == 1
    assert book["authors"] == [neri_id] and book["translators"] == [neri_id] and book["curators"] == []


def test_rf13_16_curatori_e_traduttori_nei_duplicati(browser, data):
    """Curators and translators count for the possible duplicates, like the authors (asked by the user)."""
    browser.login("giulia.bianchi")
    ferri, gallo, valli = data.person("Ferri", "Laura"), data.person("Gallo", "Marco"), data.person("Valli", "Giorgio")
    form = data.new_book_form(title="Il linguaggio C", author=[data.person("Kernighan", "Brian W."),
                                                               data.person("Ritchie", "Dennis M.")],
                              edition="2", year="2004", isbn="", language="italiano", publisher=data.publisher("Pearson"),
                              location=data.location("Sala lettura, scaffale B2"), tag=[data.tag("C")],
                              translator=[ferri], period_first=[], period_last=[])
    same = ("Possibile duplicato: nel catalogo c'è già «Il linguaggio C» di Brian W. Kernighan, Dennis M. Ritchie "
            "(Pearson, edizione 2, 2004, italiano, a stampa, con ISBN 978-88-7192-200-3)")
    cases = [  # changes of the form, end of the warning (None: no warning)
        ({}, ". Vuoi proseguire con l'inserimento?"),
        ({"translator": [gallo]}, ", diverso solo per i traduttori. Vuoi proseguire con l'inserimento?"),
        ({"translator": [gallo], "curator": [valli]},
         ", diverso solo per i curatori e i traduttori. Vuoi proseguire con l'inserimento?"),
        ({"translator": [gallo], "curator": [valli], "edition": "1", "year": "1989"}, None),
        ({"edition": "1", "year": "1989"},
         ", diverso solo per l'edizione e l'anno di pubblicazione. Vuoi proseguire con l'inserimento?"),
        ({"translator": ['nuovo:{"birth_date": null, "first_name": "Teresa", "last_name": "Galli"}']},
         # a new translator is different from all the others
         ", diverso solo per i traduttori. Vuoi proseguire con l'inserimento?"),
    ]
    for changes, end in cases:
        page = page_text(browser.post("/libri/nuovo", {**form, **changes}))
        if end is None:
            assert "Possibile duplicato" not in page, changes
            assert "Vuoi chiedere di inserire il libro «Il linguaggio C» (1989)?" in page
        else:
            assert same + end in page, (changes, page[page.find("Possibile"):page.find("Possibile") + 300])
    # the order of the translators does not matter, also in the change of a book
    java = data.book("Java. Fondamenti di programmazione")
    copy = data.book_form(java, code="A015", isbn="", translator=[ferri, gallo])
    page = page_text(browser.post("/libri/nuovo", copy))
    assert "Possibile duplicato: nel catalogo c'è già «Java. Fondamenti di programmazione»" in page
    assert "diverso" not in page[page.index("Possibile duplicato"):page.index("Vuoi proseguire")]
    assert data.count("requests") == 7


# --- RF-15: new tags added while a book is inserted or changed (requirements of 24/11/2026) ------------------

def new_tag(client, name, kind="", parents=(), others=()):
    """The answer (JSON) of the window «Nuovo tag» of the book form; `others` are the other new tags of the book."""
    return client.post("/libri/tag-nuovo", {"name": name, "kind": kind, "parent": list(parents),
                                            "altro": list(others)}).get_json()


def algorithms_form(data, **changes):
    """The book of RF-13.6."""
    return data.new_book_form(**{"title": "Algoritmi e programmazione", "author": [data.person("Bianchi", "Anna")],
                                 "edition": "1", "year": "2020", "isbn": "", "language": "italiano",
                                 "format": "digitale", "publisher": data.publisher("Apogeo"),
                                 "location": data.location("Archivio digitale"), "donor": data.donor("Mario Rossi"),
                                 "period_first": [], "period_last": [], **changes})


def test_rf15_15_tag_nuovo(browser, other_browser, data):
    browser.login("giulia.bianchi")
    html = browser.get("/libri/nuovo").get_data(as_text=True)
    assert 'aria-controls="new-tag" hidden>+ Nuovo tag</button>\n  </fieldset>' in html  # only the button
    window = html[html.index('<dialog class="modal modal-wide" id="new-tag"'):]
    window = window[:window.index("</dialog>")]
    assert '<h2 class="modal-title" id="new-tag-title">Nuovo tag</h2>' in window
    assert 'name="name"' in window and window.count('name="kind"') == 2 and 'name="parent"' in window
    assert "Aggiungi il tag" in window and "modal-text" not in window  # no explanations, as «Nuovo editore»
    answer = new_tag(browser, "Robotica", "argomento", [data.tag("Programmazione")])
    assert answer["option"]["label"] == "Robotica · nuovo" and answer["option"]["kind"] == "argomento"
    form = algorithms_form(data, tag=[answer["option"]["id"], data.tag("Istituto tecnico")])
    response = browser.post("/libri/nuovo", form)
    page = page_text(response)
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page
    assert "Tag scelti: Istituto tecnico Robotica · nuovo" in page  # still chosen in the form
    assert 'data-remove-tag aria-label="Togli Robotica · nuovo"' in response.get_data(as_text=True)
    page = page_text(browser.post("/libri/nuovo", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Algoritmi e programmazione» sarà inserito" in page
    assert "Tag Robotica (tag nuovo), Istituto tecnico" in browser.text("/richieste/mie")
    request = data.request_data(data.request_id("Algoritmi e programmazione"))
    assert request["tags"] == [data.tag("Istituto tecnico"),
                               {"name": "Robotica", "kind": "argomento", "parents": [data.tag("Programmazione")]}]
    assert data.tag("Robotica") is None and "Robotica" not in browser.text("/dati/tag")  # only in the request, for now

    other_browser.login("admin")
    assert "Tag Robotica (tag nuovo), Istituto tecnico" in other_browser.text("/richieste")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva"))
    assert "Richiesta approvata: il libro «Algoritmi e programmazione» è stato inserito nel catalogo." in page
    robotics = data.tag("Robotica")
    assert data.book_data(data.book("Algoritmi e programmazione"))["tags"] == sorted(
        [robotics, data.tag("Istituto tecnico")])
    assert data.value("SELECT kind FROM tags WHERE id = ?", robotics) == "argomento"
    assert [row[0] for row in data.all("SELECT parent_id FROM tag_parents WHERE tag_id = ?", robotics)] == [
        data.tag("Programmazione")]
    assert "Robotica" in browser.text("/dati/tag")


def test_rf15_16_tag_nuovo_non_corretto(browser, data):
    browser.login("giulia.bianchi")
    assert new_tag(browser, "")["errors"] == {"name": "Scrivi il nome.", "kind": "Scegli il tipo."}
    assert new_tag(browser, "Python", "argomento")["errors"] == {"name": "Esiste già un tag con questo nome."}
    assert new_tag(browser, "Robotica", "argomento", [data.tag("Università")])["errors"]["parents"].startswith(
        "Un tag deve essere dello stesso tipo dei suoi super-tag")
    robotics = new_tag(browser, "Robotica", "argomento")["option"]["id"]
    # two new tags of the same book cannot have the same name; the same data are the same tag
    answer = new_tag(browser, "Robotica", "tipo di istruzione", others=[robotics])
    assert answer["errors"] == {"name": "Esiste già un tag con questo nome."}
    assert new_tag(browser, "Robotica", "argomento", others=[robotics])["option"]["id"] == robotics
    # checked again when the book is sent
    other = new_tag(browser, "Robotica", "tipo di istruzione")["option"]["id"]
    page = page_text(browser.post("/libri/nuovo", algorithms_form(data, tag=[robotics, other])))
    assert ("Il libro non è corretto: correggi i dati segnalati." in page
            and "Il tag nuovo «Robotica» non è corretto: Esiste già un tag con questo nome." in page)
    forged = 'nuovo:{"kind": "argomento", "name": "Robotica", "parents": [' + str(data.tag("Università")) + ']}'
    page = page_text(browser.post("/libri/nuovo", algorithms_form(data, tag=[forged])))
    assert "Il tag nuovo «Robotica» non è corretto: Un tag deve essere dello stesso tipo dei suoi super-tag" in page
    # a new topic is enough for «at least a topic»; a new type of school is not
    level = new_tag(browser, "Corsi serali", "tipo di istruzione")["option"]["id"]
    page = page_text(browser.post("/libri/nuovo", algorithms_form(data, tag=[level])))
    assert "Scegli almeno un tag tra gli argomenti." in page
    page = page_text(browser.post("/libri/nuovo", algorithms_form(data, tag=[robotics, level])))
    assert "Vuoi chiedere di inserire il libro «Algoritmi e programmazione» (2020)?" in page
    assert data.count("requests") == 7  # nothing registered


def test_rf15_17_tag_nuovo_nella_modifica(browser, other_browser, data):
    browser.login("giulia.bianchi")
    book = data.book("Think Python")
    teaching = new_tag(browser, "Didattica dell'informatica", "argomento")["option"]["id"]
    form = data.book_form(book, tag=data.book_data(book)["tags"] + [teaching])
    page = page_text(browser.post(f"/libri/{book}/modifica", {**form, "azione": "conferma"}))
    assert "Richiesta registrata: il libro «Think Python» sarà modificato" in page
    page = browser.text("/richieste/mie")
    assert ("Dato Prima Dopo Tag Python, Laurea triennale Didattica dell'informatica (tag nuovo), Python, "
            "Laurea triennale Gli altri dati del libro non cambiano.") in page
    other_browser.login("admin")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Think Python')}/approva"))
    assert "Richiesta approvata" in page
    teaching = data.tag("Didattica dell'informatica")
    assert teaching in data.book_data(book)["tags"] and len(data.book_data(book)["tags"]) == 3
    assert data.count("tag_parents", "tag_id = ?", teaching) == 0


def test_rf15_18_tag_nuovo_non_piu_corretto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    rust = new_tag(browser, "Rust", "argomento", [data.tag("Linguaggi di programmazione")])["option"]["id"]
    browser.post("/libri/nuovo", {**algorithms_form(data, tag=[rust]), "azione": "conferma"})
    other_browser.login("admin")
    assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{data.request_id('Rust')}/approva"))
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Algoritmi e programmazione')}/approva"))
    assert ("La richiesta non può essere approvata perché i dati non sono più corretti: Il tag nuovo «Rust» "
            "non è corretto: Esiste già un tag con questo nome.") in page
    assert data.book("Algoritmi e programmazione") is None and data.count("tags", "name = 'Rust'") == 1
    assert data.request_id("Algoritmi e programmazione") is not None  # still pending


def test_rf15_tag_nuovo_solo_contributori(browser, other_browser):
    response = browser.post("/libri/tag-nuovo", {"name": "Robotica", "kind": "argomento"}, follow=False)
    assert response.status_code == 302 and "/accedi" in response.headers["Location"]  # a visitor must log in
    other_browser.login("admin")
    assert other_browser.post("/libri/tag-nuovo", {"name": "Robotica", "kind": "argomento"}).status_code == 403
