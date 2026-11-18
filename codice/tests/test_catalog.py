"""Acceptance tests RF-02..RF-10 (consultation)."""
import io
from urllib.parse import quote

from openpyxl import load_workbook
from pypdf import PdfReader

from clid import catalog, db
from helpers import page_text, titles

TAOCP = "The Art of Computer Programming. Volume 1: Fundamental Algorithms"
CANDIDATES = {  # the books among which the featured book is chosen, with the sample data
    TAOCP: ["Il libro più vecchio della collezione (1968)"],
    "Basi di dati": ["Tra i libri con l'edizione più alta (5ª)", "Il libro usato per più anni accademici (8)"],
    "Computer Organization and Design": ["Tra i libri con l'edizione più alta (5ª)"],
    "Reti di calcolatori": ["Tra i libri con l'edizione più alta (5ª)"],
}


def featured_candidates(app):
    """{title: reasons} of the books among which the featured book is chosen."""
    connection = db.connect(app.config["DATABASE"])
    try:
        return {catalog.get_book(connection, book_id)["title"]: reasons
                for book_id, reasons in catalog.featured_candidates(connection).items()}
    finally:
        connection.close()


def show_featured(monkeypatch, data, title):
    """The random choice of the featured book takes this book."""
    monkeypatch.setattr(catalog.random, "choice", lambda ids: data.book(title))


def test_rf02_1_pagina_iniziale(browser, data, monkeypatch):
    show_featured(monkeypatch, data, TAOCP)
    page = browser.text("/")
    for item in ("14 libri in totale", "12 a stampa", "2 digitali", "15 argomenti", "8 tipi di istruzione",
                 f"Libro in evidenza Il libro più vecchio della collezione (1968). {TAOCP} Donald E. Knuth",
                 "Edizione 1", "Anno di pubblicazione 1968",
                 "Editore Addison-Wesley", "Lingua inglese", "Formato stampa", "Locazione Sala lettura, scaffale A3",
                 "Algoritmi e strutture dati", "Vedi il dettaglio", "Ricerca per tag", "Argomenti", "Tipi di istruzione"):
        assert item in page


def test_rf02_1_libro_in_evidenza_a_caso(app, browser, data, monkeypatch):
    assert featured_candidates(app) == CANDIDATES
    shown = set()
    for _visit in range(40):  # at every visit a book chosen at random among the candidates
        page = browser.text("/")
        found = [title for title in CANDIDATES if f"{title} " in page.split("Libro in evidenza", 1)[1][:400]]
        assert len(found) == 1, found
        shown.add(found[0])
    assert len(shown) > 1
    show_featured(monkeypatch, data, "Basi di dati")
    page = browser.text("/")
    assert ("Libro in evidenza Tra i libri con l'edizione più alta (5ª). Il libro usato per più anni accademici (8). "
            "Basi di dati") in page
    assert "Scelto a caso" not in page  # only the reason, as asked by the user


def test_rf02_2_libro_in_evidenza_aggiornato(app, browser, other_browser, data):
    other_browser.login("giulia.bianchi")
    form = data.new_book_form(title="Programmare nel 1950", year="1950", edition="7", isbn="")
    other_browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    browser.login("admin")
    browser.post(f"/richieste/{data.request_id('Programmare nel 1950')}/approva")
    assert featured_candidates(app) == {
        "Programmare nel 1950": ["Il libro più vecchio della collezione (1950)",
                                 "Il libro con l'edizione più alta (7ª)"],
        "Basi di dati": ["Il libro usato per più anni accademici (8)"]}


def test_rf02_tag_iniziali_e_alberi(browser):
    html = browser.get("/").get_data(as_text=True)
    for name in ("Programmazione", "Basi di dati", "Reti", "Sistemi operativi", "Architettura degli elaboratori",
                 "Scuola primaria", "Scuola secondaria di primo grado", "Scuola secondaria di secondo grado",
                 "Università"):
        assert f'data-tag-name="{name}"' in html
    # «Programmazione web» is under «Programmazione» and under «Reti»
    assert html.count('data-tag-name="Programmazione web"') == 2
    assert "anche sotto Reti" in html and "anche sotto Programmazione" in html


def test_rf03_1_pagine(browser):
    response = browser.get("/libri?q=&per_pagina=5")
    page = page_text(response)
    assert "Libri selezionati 14 libri" in page
    assert len(titles(response)) == 5
    assert "Libri 1–5 di 14" in page
    assert "Titolo ▲ Autore(i) ⇅ Anno ⇅ Editore ⇅ Tag" in page  # the columns (RNF-03)
    response = browser.get("/libri?q=&per_pagina=5&pagina=2")
    assert "Libri 6–10 di 14" in page_text(response)
    assert len(titles(response)) == 5
    assert len(titles(browser.get("/libri?q=&per_pagina=5&pagina=3"))) == 4
    # the choice of the number of books per page is remembered
    assert len(titles(browser.get("/libri?q=python"))) == 2
    assert len(titles(browser.get("/libri?q="))) == 5


def test_rf03_1_dati_nella_tabella(browser):
    page = page_text(browser.get("/libri?q=kernighan"))
    assert "Il linguaggio C Brian W. Kernighan, Dennis M. Ritchie 2004 Pearson C Istituto tecnico Laurea triennale" in page


def test_rf03_2_nessun_libro(browser):
    response = browser.get("/libri?q=zzzz")
    page = page_text(response)
    assert "0 libri" in page and "Nessun libro soddisfa la ricerca." in page
    assert titles(response) == []
    assert "Esporta in Excel" not in page and "Libri per pagina" not in page


def test_rf04_1_dettaglio(browser, data):
    browser.get("/libri?q=linguaggio")
    page = browser.text(f"/libri/{data.book('Il linguaggio C')}")
    for item in ("Il linguaggio C", "Autore(i) Brian W. Kernighan, Dennis M. Ritchie Curatore(i) — "
                 "Traduttore(i) Laura Ferri Codice A003", "Edizione 2", "Anno di pubblicazione 2004",
                 "Anno di scrittura 1988", "ISBN 978-88-7192-200-3", "Lingua italiano", "Formato stampa", "Editore Pearson",
                 "Locazione Sala lettura, scaffale B2", "Traduzione di A002 - The C Programming Language",
                 "Istituto tecnico", "Laurea triennale", "Anni accademici di utilizzo 2019/20–2022/23, 2024/25",
                 "← Libri selezionati"):
        assert item in page
    # the original shows its translations; both with the code and the title, as in the exports (RF-12)
    assert "Traduzioni A003 - Il linguaggio C" in browser.text(f"/libri/{data.book('The C Programming Language')}")
    # the year of writing is optional
    assert "Anno di scrittura —" in browser.text(f"/libri/{data.book('Modern Operating Systems')}")


def test_rf04_3_curatori_e_traduttori(browser, data):
    html = browser.get(f"/libri/{data.book('Java. Fondamenti di programmazione')}").get_data(as_text=True)
    for name in ("Autore", "Curatore", "Traduttore"):  # in the labels in capital letters the (i) stays small
        assert f'<dt>{name}<span class="plural">(i)</span></dt>' in html, name
    page = browser.text(f"/libri/{data.book('Java. Fondamenti di programmazione')}")
    assert ("Autore(i) Paul Deitel, Harvey Deitel Curatore(i) Giorgio Valli Traduttore(i) Laura Ferri, Marco Gallo "
            "Codice A013") in page  # in alphabetical order of surname (they were given as Marco Gallo, Laura Ferri)
    for name in ("Autore(i)", "Curatore(i)", "Traduttore(i)", "Giorgio Valli", "Laura Ferri", "Marco Gallo"):
        assert page.count(name) == 1, name
    page = browser.text(f"/libri/{data.book('Modern Operating Systems')}")
    assert "Autore(i) Andrew S. Tanenbaum Curatore(i) — Traduttore(i) — Codice A011" in page
    # curators and translators are professionals: written as the authors, with the birth date if they have it
    data.all("INSERT INTO book_curators (book_id, professional_id) VALUES (?, ?)",
             data.book("Modern Operating Systems"), data.professional("Knuth", "Donald E."))
    page = browser.text(f"/libri/{data.book('Modern Operating Systems')}")
    assert "Curatore(i) Donald E. Knuth (10/01/1938) Traduttore(i) —" in page


def test_rf04_2_dettaglio_in_evidenza(browser, data, monkeypatch):
    show_featured(monkeypatch, data, TAOCP)
    browser.get("/libri?q=python")  # a search before going back to the home page
    html = browser.get("/").get_data(as_text=True)
    assert f'<a class="btn btn-primary" href="/libri/{data.book(TAOCP)}">Vedi il dettaglio</a>' in html
    page = browser.text(f"/libri/{data.book(TAOCP)}")
    for item in (TAOCP, "Donald E. Knuth (10/01/1938)", "Donatore Biblioteca del DIBRIS",
                 "Note Prima edizione, copia storica."):
        assert item in page
    # the button goes back to the home page, where the book was opened, not to the search made before
    html = browser.get(f"/libri/{data.book(TAOCP)}").get_data(as_text=True)
    assert '<p class="back-link"><a href="/">← Pagina iniziale</a></p>' in html
    browser.get("/libri?q=python")  # a book opened from the selected books goes back to them
    html = browser.get(f"/libri/{data.book('Think Python')}").get_data(as_text=True)
    assert '<p class="back-link"><a href="/libri?q=python">← Libri selezionati</a></p>' in html


def test_rf05_1_tutti_i_libri(browser, data):
    """«Tutti i libri» for everyone, with the same functions as the selected books."""
    menu = '<a href="/libri" class="">Tutti i libri</a>'
    assert menu in browser.get("/").get_data(as_text=True)
    assert "Vedi tutti i libri" not in browser.text("/")  # the menu is enough, as asked by the user
    for username in ("giulia.bianchi", "admin"):
        browser.login(username)
        assert menu in browser.get("/ricerca").get_data(as_text=True)
        browser.logout()
    page = browser.text("/libri")
    assert "Libri selezionati 14 libri" in page
    assert "Tutti i libri La ricerca non ha condizioni: sono selezionati tutti i libri del catalogo." in page
    response = browser.get("/libri?ordine=anno&verso=asc&per_pagina=5&pagina=2")
    assert titles(response)[0] == "JavaScript: The Good Parts"  # the sixth book by year
    assert "Libri 6–10 di 14" in page_text(response)
    sheet = list(load_workbook(io.BytesIO(browser.get("/libri/excel").data)).active.iter_rows(values_only=True))
    assert len(sheet) == 15  # header and 14 books
    pdf = "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(browser.get("/libri/pdf").data)).pages)
    assert "Tutti i libri del catalogo" in pdf and "14 libri" in pdf
    browser.get("/libri")
    html = browser.get(f"/libri/{data.book('Think Python')}").get_data(as_text=True)
    assert '<p class="back-link"><a href="/libri">← Libri selezionati</a></p>' in html


def test_rf05_2_dopo_una_ricerca(browser):
    assert "Libri selezionati 2 libri" in browser.text("/libri?q=python")
    assert "Libri selezionati 14 libri" in browser.text("/libri")


def test_rf04_libro_inesistente(browser):
    response = browser.get("/libri/999")
    assert response.status_code == 404
    assert "Pagina non trovata" in page_text(response)


def test_rf06_1_testo_autore(browser):
    response = browser.get("/libri?q=KERNIGHAN")
    assert titles(response) == ["Il linguaggio C", "The C Programming Language", "The UNIX Programming Environment"]
    assert "Ricerca per testo «KERNIGHAN»" in page_text(response)


def test_rf06_2_testo_altri_dati(browser):
    expected = {
        "the c programming language": {"The C Programming Language", "Il linguaggio C"},
        "prentice": {"The C Programming Language", "The UNIX Programming Environment"},
        "scaffale b2": {"Il linguaggio C", "Java. Fondamenti di programmazione"},
        "978-0-262": {"Introduction to Algorithms", "Structure and Interpretation of Computer Programs"},
        "9780262": {"Introduction to Algorithms", "Structure and Interpretation of Computer Programs"},
        "1984": {"The UNIX Programming Environment"},
        "dibris": {TAOCP, "Computer Organization and Design"},
        "prestito": {"Computer Organization and Design"},
        "dennis": {"Il linguaggio C", "The C Programming Language"},
    }
    for text, books in expected.items():
        assert set(titles(browser.get(f"/libri?q={quote(text)}&per_pagina=50"))) == books, text


def test_rf06_3_nuova_ricerca(browser):
    browser.get("/libri?q=kernighan")
    assert set(titles(browser.get("/libri?q=python"))) == {"Python Crash Course", "Think Python"}


FROM_A010 = ["Basi di dati", "Computer Organization and Design", "Java. Fondamenti di programmazione",
             "Modern Operating Systems", "Reti di calcolatori"]  # codes A010..A014, in order of title


def test_rf06_4_codice_e_anno_di_scrittura(browser):
    html = browser.get("/").get_data(as_text=True)
    assert "placeholder=\"Cerca nel codice, nel titolo, negli autori, nell'editore, nell'ISBN, nelle note...\"" in html
    assert titles(browser.get("/libri?q=a003")) == ["Il linguaggio C"]
    assert titles(browser.get("/libri?q=A01&per_pagina=50")) == FROM_A010
    # «Il linguaggio C» was written in 1988, the year «The C Programming Language» was published
    assert titles(browser.get("/libri?q=1988")) == ["Il linguaggio C", "The C Programming Language"]
    assert titles(browser.get("/libri?q=2010")) == ["Reti di calcolatori"]


def test_rf06_5_curatori_e_traduttori(browser):
    expected = {
        "valli": ["Java. Fondamenti di programmazione", "Reti di calcolatori"],
        "FERRI": ["Il linguaggio C", "Java. Fondamenti di programmazione"],
        "marco gallo": ["Java. Fondamenti di programmazione", "Reti di calcolatori"],
    }
    for text, books in expected.items():
        assert titles(browser.get(f"/libri?q={quote(text)}")) == books, text


def test_rf07_1_tag_richiesti_vietati(browser, data):
    url = (f"/libri?richiesto={data.tag('Programmazione')}&richiesto={data.tag('Università')}"
           f"&vietato={data.tag('Java')}")
    response = browser.get(url)
    assert titles(response) == ["Il linguaggio C", "Introduction to Algorithms", "JavaScript: The Good Parts",
                                "Structure and Interpretation of Computer Programs", TAOCP,
                                "The C Programming Language", "Think Python"]
    assert "Ricerca per tag +Programmazione +Università −Java" in page_text(response)
    # «Modifica la ricerca» goes back to the home page with the same choice
    home = browser.text(f"/?richiesto={data.tag('Programmazione')}&richiesto={data.tag('Università')}"
                        f"&vietato={data.tag('Java')}")
    assert "Selezione: +Programmazione +Università −Java" in home


def test_rf07_2_nessun_libro(browser, data):
    response = browser.get(f"/libri?richiesto={data.tag('Basi di dati')}&richiesto={data.tag('Scuola primaria')}")
    page = page_text(response)
    assert "0 libri" in page
    assert "Nessun libro soddisfa la ricerca. Prova a togliere qualche tag richiesto o vietato." in page


def test_rf07_tag_con_piu_super_tag(browser, data):
    """A book falls within «Reti» also through «Programmazione web» -> «JavaScript»."""
    response = browser.get(f"/libri?richiesto={data.tag('Reti')}")
    assert set(titles(response)) == {"JavaScript: The Good Parts", "Reti di calcolatori"}


def test_rf08_1_condizioni(browser, data):
    url = (f"/libri?autore={data.professional('Kernighan', 'Brian W.')}&anno_op=tra&anno=1980&anno_a=2010"
           "&lingua=inglese&edizione_op=&edizione=&titolo=")
    response = browser.get(url)
    assert titles(response) == ["The C Programming Language", "The UNIX Programming Environment"]
    page = page_text(response)
    for item in ("Ricerca per condizioni", "Autore(i) comprende Kernighan, Brian W.",
                 "L'anno di pubblicazione è compreso tra 1980 e 2010", "La lingua è inglese", "Modifica la ricerca"):
        assert item in page


def test_rf08_2_altre_condizioni(browser, data):
    def found(query):
        return set(titles(browser.get(f"/libri?{query}&per_pagina=50")))

    assert len(found("edizione_op=maggiore&edizione=2")) == 7
    assert found("anno_accademico=2020") == {"Basi di dati", "Il linguaggio C", "Introduction to Algorithms"}
    assert found("formato=digitale") == {"JavaScript: The Good Parts", "Think Python"}
    assert found(f"editore={data.publisher('Pearson')}&titolo=reti") == {"Reti di calcolatori"}
    assert found(f"traduzione={data.book('The C Programming Language')}") == {"Il linguaggio C"}
    assert found("edizione_op=uguale&edizione=5") == {"Basi di dati", "Computer Organization and Design",
                                                      "Reti di calcolatori"}
    assert found("anno_op=minore&anno=1985") == {TAOCP, "The UNIX Programming Environment"}
    assert found(f"donatore={data.donor('Biblioteca del DIBRIS')}") == {TAOCP, "Computer Organization and Design"}
    assert found(f"locazione={data.location('Non presente al momento')}") == {"Computer Organization and Design"}
    assert found("isbn=7192") == {"Il linguaggio C", "Reti di calcolatori"}
    assert found("note=tesi") == {"Computer Organization and Design"}
    assert found(f"autore={data.professional('Tanenbaum', 'Andrew S.')}&autore={data.professional('Wetherall', 'David J.')}") \
        == {"Reti di calcolatori"}


def test_rf08_3_modifica_ricerca(browser, data):
    kernighan = data.professional("Kernighan", "Brian W.")
    query = f"autore={kernighan}&anno_op=tra&anno=1980&anno_a=2010&lingua=inglese"
    html = browser.get(f"/libri?{query}").get_data(as_text=True)
    assert f'href="/ricerca?{query.replace("&", "&amp;")}"' in html
    form = browser.get(f"/ricerca?{query}").get_data(as_text=True)
    assert 'name="anno" value="1980"' in form and 'name="anno_a" value="2010"' in form
    assert '<option value="tra" selected>compreso tra</option>' in form
    assert "<option selected>inglese</option>" in form
    assert f'<input type="hidden" name="autore" value="{kernighan}">' in form


def test_rf08_4_condizione_incompleta(browser):
    response = browser.get("/libri?anno_op=tra&anno=1980&anno_a=")
    page = page_text(response)
    assert "Ricerca per condizioni" in page
    assert "Scrivi entrambi i valori dell'intervallo" in page
    page = page_text(browser.get("/libri?anno_op=&anno=1980"))
    assert "Scegli «uguale a», «maggiore di», «minore di» o «compreso tra»." in page
    page = page_text(browser.get("/libri?edizione_op=tra&edizione=5&edizione_a=2"))
    assert "Il primo valore non può essere maggiore del secondo." in page


def test_rf08_5_codice_e_anno_di_scrittura(browser):
    def found(query):
        return titles(browser.get(f"/libri?{query}&per_pagina=50"))

    assert found("codice=a01") == FROM_A010
    assert found("anno_scrittura_op=minore&anno_scrittura=2000") == ["Il linguaggio C"]
    assert found("anno_scrittura_op=tra&anno_scrittura=1980&anno_scrittura_a=2020") == ["Il linguaggio C",
                                                                                       "Reti di calcolatori"]
    assert found("anno_scrittura_op=uguale&anno_scrittura=1988") == ["Il linguaggio C"]
    # the books without the year of writing satisfy no condition on it
    assert found("anno_scrittura_op=maggiore&anno_scrittura=1942") == ["Il linguaggio C", "Reti di calcolatori"]
    query = "codice=a01&anno_scrittura_op=tra&anno_scrittura=1980&anno_scrittura_a=2020"
    response = browser.get(f"/libri?{query}")
    assert titles(response) == ["Reti di calcolatori"]
    page = page_text(response)
    assert "Il codice contiene «a01»" in page and "L'anno di scrittura è compreso tra 1980 e 2020" in page
    form = browser.get(f"/ricerca?{query}").get_data(as_text=True)
    assert 'name="codice" value="a01"' in form
    assert 'name="anno_scrittura" value="1980"' in form and 'name="anno_scrittura_a" value="2020"' in form
    page = page_text(browser.get("/libri?anno_scrittura_op=tra&anno_scrittura=1980&anno_scrittura_a="))
    assert "Ricerca per condizioni" in page and "Scrivi entrambi i valori dell'intervallo" in page


def test_rf08_6_curatori_e_traduttori(browser, data):
    valli, ferri, gallo = data.professional("Valli", "Giorgio"), data.professional("Ferri", "Laura"), data.professional("Gallo", "Marco")
    form = browser.text("/ricerca")
    assert ("Professionisti Autore(i) comprende Curatore(i) comprende Traduttore(i) comprende "
            "Editore, donatore, locazione, traduzione") in form
    assert titles(browser.get(f"/libri?curatore={valli}")) == ["Java. Fondamenti di programmazione",
                                                               "Reti di calcolatori"]
    assert titles(browser.get(f"/libri?traduttore={ferri}")) == ["Il linguaggio C",
                                                                 "Java. Fondamenti di programmazione"]
    response = browser.get(f"/libri?traduttore={ferri}&traduttore={gallo}")  # it must have both
    assert titles(response) == ["Java. Fondamenti di programmazione"]
    assert "Ricerca per condizioni Traduttore(i) comprende Ferri, Laura; Gallo, Marco" in page_text(response)
    response = browser.get(f"/libri?traduttore={ferri}&curatore={valli}")
    assert titles(response) == ["Java. Fondamenti di programmazione"]
    page = page_text(response)
    assert "Curatore(i) comprende Valli, Giorgio" in page and "Traduttore(i) comprende Ferri, Laura" in page
    form = browser.get(f"/ricerca?traduttore={ferri}&curatore={valli}").get_data(as_text=True)  # «Modifica la ricerca»
    assert f'<input type="hidden" name="curatore" value="{valli}">' in form
    assert f'<input type="hidden" name="traduttore" value="{ferri}">' in form
    assert '<span class="chip-label">Ferri, Laura</span>' in form
    # the three fields propose all the professionals: Knuth (an author) can be chosen as curator, with 0 books
    knuth = data.professional("Knuth", "Donald E.")
    assert form.count('{"id": %d, "label": "Knuth, Donald E. (10/01/1938)"}' % knuth) == 3
    response = browser.get(f"/libri?curatore={knuth}")
    assert titles(response) == [] and "Curatore(i) comprende Knuth, Donald E. (10/01/1938)" in page_text(response)


def test_rf09_1_pagina_iniziale(browser):
    html = browser.get("/libri?q=python").get_data(as_text=True)
    assert '<a href="/">← Pagina iniziale</a>' in html
    assert '<a class="brand" href="/">' in html
    assert "La collezione" in browser.text("/")


def test_rf10_1_ordinamento(browser):
    base = "/libri?q=kernighan"
    assert titles(browser.get(base)) == ["Il linguaggio C", "The C Programming Language",
                                         "The UNIX Programming Environment"]
    assert titles(browser.get(f"{base}&ordine=anno&verso=asc")) == [
        "The UNIX Programming Environment", "The C Programming Language", "Il linguaggio C"]
    assert titles(browser.get(f"{base}&ordine=anno&verso=desc")) == [
        "Il linguaggio C", "The C Programming Language", "The UNIX Programming Environment"]
    assert titles(browser.get(f"{base}&ordine=editore"))[0] == "Il linguaggio C"  # Pearson before Prentice Hall
    assert titles(browser.get(f"{base}&ordine=editore&verso=desc"))[2] == "Il linguaggio C"
    by_author = titles(browser.get("/libri?q=&per_pagina=50&ordine=autori"))
    assert by_author[0] == "Structure and Interpretation of Computer Programs"  # Abelson
    assert by_author[1] == "Basi di dati"  # Atzeni
    assert by_author[-1] in ("Modern Operating Systems", "Reti di calcolatori")  # Tanenbaum
    # the column in use shows its direction and the next click inverts it
    html = browser.get(f"{base}&ordine=anno&verso=asc").get_data(as_text=True)
    assert "ordine=anno&amp;verso=desc" in html and 'aria-sort="ascending"' in html


def test_libro_in_evidenza_non_si_sceglie(browser, data):
    """The administrator does not choose the featured book any more (ex RF-27)."""
    browser.login("admin")
    book = data.book("Introduction to Algorithms")
    assert "Metti in evidenza" not in browser.text(f"/libri/{book}")
    assert browser.get(f"/libri/{book}/evidenza").status_code == 404
    assert browser.post(f"/libri/{book}/evidenza").status_code == 404
