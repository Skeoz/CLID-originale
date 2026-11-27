"""Acceptance tests RF-36: import from Excel."""
import io
import re
from pathlib import Path

from openpyxl import Workbook, load_workbook

from clid import sample_data
from clid.exporting import COLUMNS
from helpers import page_text

EXAMPLE = Path(__file__).resolve().parent.parent / "esempi" / "libri-da-importare.xlsx"
# The columns of the sheets exported before 16/11/2026, without curators and translators.
OLD_COLUMNS = ["Codice", "Titolo", "Autori", "Edizione", "Anno di pubblicazione", "Anno di scrittura", "Formato",
               "Lingua", "ISBN", "Editore", "Locazione", "Argomenti", "Tipi di istruzione", "Traduzione di",
               "Anni accademici di utilizzo", "Donatore", "Note"]
WRONG_COLUMNS = ("Il file non è un foglio Excel dei libri: la prima riga deve contenere, in quest'ordine, le colonne "
                 "Codice, Titolo, Autore(i), Curatore(i), Traduttore(i), Edizione, Anno di pubblicazione, "
                 "Anno di scrittura, Formato,")


def upload(browser, content, filename):
    return browser.post("/importa", {"azione": "carica", "file": (io.BytesIO(content), filename)},
                        content_type="multipart/form-data")


def confirm(browser, response):
    token = re.search(r'name="token" value="([0-9a-f]{32})"', response.get_data(as_text=True)).group(1)
    return browser.post("/importa", {"azione": "conferma", "token": token})


def test_rf36_1_importazione(browser, data):
    browser.login("admin")
    page = page_text(browser.get("/importa"))
    assert "Codice, Titolo, Autore(i), Curatore(i), Traduttore(i), Edizione, Anno di pubblicazione, "            "Anno di scrittura, Formato" in page
    assert "Curatore(i) e Traduttore(i): nella stessa forma di Autore(i)." in page
    assert "Traduzione di: il codice e il titolo del libro originale, nella forma «A001 - Titolo»." in page
    response = upload(browser, EXAMPLE.read_bytes(), "libri-da-importare.xlsx")
    page = page_text(response)
    assert ("Vuoi importare le 8 righe del file «libri-da-importare.xlsx»? I libri delle righe corrette saranno "
            "aggiunti subito al catalogo, senza richieste in attesa.") in page
    assert data.count("books") == 14
    page = page_text(confirm(browser, response))
    assert "Importazione conclusa: 4 libri importati, 4 righe non importate." in page
    imported, rest = page.split("Righe non importate")
    rejected, duplicates = rest.split("Libri importati che sono un possibile duplicato")
    assert "Riga 2: Programmare in Python" in imported and "Riga 4: Python Crash Course" in imported
    assert "Riga 5: Il linguaggio C (ristampa)" in imported and "Riga 7: Basi di dati: esercizi" in imported
    assert ("Riga 3 («Libro del futuro»): L'anno di pubblicazione non può essere successivo all'anno in corso "
            "(2026).") in rejected
    assert "Riga 6 («Algoritmi»): Il tag «Università» della colonna Argomenti è un tipo di istruzione." in rejected
    assert ("Riga 8 («Reti: appunti di laboratorio»): L'anno di scrittura non può essere successivo all'anno di "
            "pubblicazione (2015).") in rejected
    assert ("Riga 9 («Sicurezza delle reti»): Un altro libro ha già questo codice: «The Art of Computer Programming. "
            "Volume 1: Fundamental Algorithms».") in rejected
    assert data.book("Reti: appunti di laboratorio") is None and data.book("Sicurezza delle reti") is None
    assert "Riga 4: Python Crash Course — possibile duplicato di «Python Crash Course»" in duplicates
    assert data.count("books") == 18
    assert data.person("Verdi", "Lucia") is not None and data.person("Rossi", "Paolo") is None
    assert data.publisher("Hoepli") and data.location("Sala lettura, scaffale C1")
    assert data.donor("Associazione Amici della Biblioteca")
    assert data.person("Fontana", "Carlo") is not None and data.person("Galli", "Teresa") is None  # not row 3
    assert data.count("people", "last_name = 'Ferri'") == 1
    # «Traduzione di» is recognized from the code
    assert data.book_data(data.book("Il linguaggio C (ristampa)"))["original"] == data.book("The C Programming Language")
    assert data.value("SELECT kind FROM tags WHERE name = ?", "Didattica dell'informatica") == "argomento"
    assert data.count("tag_parents", "tag_id = ?", data.tag("Didattica dell'informatica")) == 0
    assert data.count("requests") == 7
    book = data.book_data(data.book("Programmare in Python"))
    assert book["isbn"] == "978-88-04-12345-3" and book["periods"] == [[2022, 2024]]
    assert book["notes"] == "Importato dal foglio di esempio." and book["written_year"] == 2020
    assert book["code"] == "B001"
    assert book["curators"] == [data.person("Fontana", "Carlo")] and book["translators"] == [data.person("Ferri", "Laura")]
    assert data.book_data(data.book("Basi di dati: esercizi"))["written_year"] is None


def test_rf36_2_file_sbagliato(browser, data):
    browser.login("admin")
    page = page_text(upload(browser, b"non sono un foglio excel", "libri.xlsx"))
    assert "Il file non è un foglio Excel (.xlsx) leggibile." in page
    page = page_text(upload(browser, b"testo", "libri.txt"))
    assert "Il file deve essere un foglio Excel (.xlsx)." in page
    workbook = Workbook()
    workbook.active.append(["Nome", "Cognome"])
    workbook.active.append(["Mario", "Rossi"])
    content = io.BytesIO()
    workbook.save(content)
    page = page_text(upload(browser, content.getvalue(), "altro.xlsx"))
    assert "Il file non è un foglio Excel dei libri: la prima riga deve contenere, in quest'ordine, le colonne" in page
    # sheets exported by older versions: before the year of writing and the code existed, with the column
    # «Targa» instead of «Codice», and with «Autori» and without curators and translators (before 16/11/2026)
    old_book = ["C001", "Libro", "Rossi, Mario", 1, 2020, 2019, "stampa", "italiano", None, "Apogeo",
                "Sala lettura, scaffale A2", "Programmazione", None, None, None, None, None]
    for header in ([name for name in OLD_COLUMNS if name not in ("Anno di scrittura", "Codice")],
                   [name for name in OLD_COLUMNS if name != "Codice"], ["Targa"] + OLD_COLUMNS[1:], OLD_COLUMNS):
        workbook = Workbook()
        workbook.active.append(header)
        workbook.active.append(old_book[:len(header)])
        content = io.BytesIO()
        workbook.save(content)
        page = page_text(upload(browser, content.getvalue(), "vecchio.xlsx"))
        assert WRONG_COLUMNS in page, header
    page = page_text(browser.post("/importa", {"azione": "carica"}))
    assert "Scegli il file da importare." in page
    page = page_text(browser.post("/importa", {"azione": "conferma", "token": "0" * 32}))
    assert "Il file non è più disponibile: caricalo di nuovo." in page
    assert data.count("books") == 14


def test_rf36_3_reimportazione(browser, data):
    browser.login("admin")
    exported = browser.get("/libri/excel?q=kernighan").data
    page = page_text(confirm(browser, upload(browser, exported, "esportati.xlsx")))
    assert "Importazione conclusa: 0 libri importati, 3 righe non importate." in page
    assert page.count("Un altro libro ha già questo codice") == 3
    assert "ISBN" not in page  # since 27/11/2026 the same ISBN is not a reason to refuse a row
    assert data.count("books") == 14


def sheet(*rows):
    """The content of an Excel sheet of the books with these rows (in the order of COLUMNS)."""
    workbook = Workbook()
    workbook.active.append(COLUMNS)
    for values in rows:
        workbook.active.append(values)
    content = io.BytesIO()
    workbook.save(content)
    return content.getvalue()


def test_rf36_4_archivio_digitale_e_duplicato(browser, data):
    browser.login("admin")
    content = sheet(
        ["C001", "Manuale di laboratorio", "Bianchi, Anna", None, None, 1, 2020, None, "stampa", "italiano", None,
         "Apogeo", "Archivio digitale", "Programmazione", None, None, None, None, None],
        ["C002", "the c programming language", "Kernighan, Brian W.; Ritchie, Dennis M.", None, None, 1, 1978, None,
         "stampa", "inglese", "978-0-13-110163-0", "Prentice Hall", "Sala lettura, scaffale A2", "C", None, None, None,
         None, None],
        ["C003", "Dispense di reti", "Bianchi, Anna", None, None, 1, 2021, None, "digitale", "italiano", None, "Apogeo",
         "Server del dipartimento", "Reti", None, None, None, None, None])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 1 libro importato, 2 righe non importate." in page
    assert ("Riga 2 («Manuale di laboratorio»): Un libro a stampa non può avere come locazione «Archivio digitale»."
            in page)
    assert ("Riga 4 («Dispense di reti»): Un libro digitale può avere come locazione solo «Archivio digitale» o "
            "«Non presente al momento».") in page
    assert data.location("Server del dipartimento") is None  # a row that is not correct adds nothing
    assert ("Riga 3: the c programming language — possibile duplicato di «The C Programming Language»"
            in page.split("Libri importati che sono un possibile duplicato")[1])
    assert data.book("Manuale di laboratorio") is None and data.book("the c programming language") is not None


def test_rf36_8_stesso_isbn(browser, data):
    """Requirements of 27/11/2026: a row with the ISBN of a book of the catalogue (or of a row imported before) is
    imported, and listed among the possible duplicates."""
    browser.login("admin")
    copy = ["Cormen, Thomas H.; Leiserson, Charles E.; Rivest, Ronald L.; Stein, Clifford", None, None, 3, 2009,
            None, "stampa", "inglese"]
    content = sheet(
        ["C001", "Introduction to Algorithms (seconda copia)", *copy, "0-262-03384-4", "MIT Press",
         "Sala lettura, scaffale A3", "Algoritmi e strutture dati", None, None, None, None, None],
        ["C002", "Manuale di laboratorio", "Bianchi, Anna", None, None, 1, 2020, None, "stampa", "italiano",
         "978-88-04-12345-3", "Apogeo", "Sala lettura, scaffale A2", "Programmazione", None, None, None, None, None],
        ["C003", "Manuale di laboratorio (copia)", "Bianchi, Anna", None, None, 1, 2020, None, "stampa", "italiano",
         "978-88-04-12345-3", "Apogeo", "Sala lettura, scaffale A2", "Programmazione", None, None, None, None, None])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 3 libri importati, 0 righe non importate." in page
    duplicates = page.split("Libri importati che sono un possibile duplicato")[1]
    assert ("Riga 2: Introduction to Algorithms (seconda copia) — possibile duplicato di «Introduction to "
            "Algorithms» (stesso ISBN)") in duplicates
    assert ("Riga 4: Manuale di laboratorio (copia) — possibile duplicato di «Manuale di laboratorio» (stesso ISBN)"
            in duplicates)
    assert "Riga 3:" not in duplicates
    assert data.count("books", "isbn = '978-0-262-03384-8'") == 2


def test_rf36_5_codice(browser, data):
    browser.login("admin")
    book = [None, None, 1, 2020, None, "stampa", "italiano", None, "Apogeo", "Sala lettura, scaffale A2",
            "Programmazione", None, None, None, None, None]
    content = sheet([None, "Manuale di laboratorio", "Bianchi, Anna", *book],
                    ["C1", "Dispense di reti", "Bianchi, Anna", *book],
                    ["c001", "Esercizi di C", "Bianchi, Anna", *book],
                    ["C001", "Esercizi di Java", "Bianchi, Anna", *book])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 1 libro importato, 3 righe non importate." in page
    assert "Riga 2 («Manuale di laboratorio»): Scrivi il codice." in page
    assert ("Riga 3 («Dispense di reti»): Il codice deve essere una lettera maiuscola da A a Z seguita da tre cifre "
            "(per esempio A001).") in page
    assert "Riga 4: Esercizi di C" in page.split("Righe non importate")[0]
    assert "Riga 5 («Esercizi di Java»): Un altro libro ha già questo codice: «Esercizi di C»." in page
    assert data.book_data(data.book("Esercizi di C"))["code"] == "C001"
    assert data.book("Manuale di laboratorio") is None and data.book("Esercizi di Java") is None


def test_rf36_6_curatori_e_traduttori(browser, data):
    browser.login("admin")
    book = ["italiano", None, "Apogeo", "Sala lettura, scaffale A2"]
    content = sheet(
        ["C001", "Manuale di laboratorio", "Bianchi, Anna", "Valli, Giorgio; Fontana, Carlo; Fontana, Carlo",
         "Galli, Teresa (01/02/1970); Bianchi, Anna", 1, 2020, None, "stampa", *book, "Programmazione", None, None,
         None, None, None],
        ["C002", "Dispense di reti", "Bianchi, Anna", "Lodi, Sara", None, 1, 2021, None, "stampa", *book, None,
         "Università", None, None, None, None])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 1 libro importato, 1 riga non importata." in page
    assert "Riga 3 («Dispense di reti»): Scegli almeno un tag tra gli argomenti." in page
    assert data.person("Lodi", "Sara") is None  # a row that is not correct adds nothing
    book = data.book_data(data.book("Manuale di laboratorio"))
    bianchi = data.person("Bianchi", "Anna")
    assert book["curators"] == sorted([data.person("Valli", "Giorgio"), data.person("Fontana", "Carlo")])
    assert book["authors"] == [bianchi]  # the author is also a translator: the same person
    assert book["translators"] == sorted([data.person("Galli", "Teresa"), bianchi])
    assert data.value("SELECT birth_date FROM people WHERE last_name = 'Galli'") == "1970-02-01"
    for last_name in ("Valli", "Fontana", "Bianchi"):
        assert data.count("people", "last_name = ?", last_name) == 1, last_name
    rows = list(load_workbook(io.BytesIO(browser.get("/libri/excel?q=manuale di laboratorio").data))
                .active.iter_rows(values_only=True))
    exported = dict(zip(COLUMNS, rows[1]))
    assert (exported["Curatore(i)"], exported["Traduttore(i)"]) == ("Fontana, Carlo; Valli, Giorgio",
                                                                   "Bianchi, Anna; Galli, Teresa (01/02/1970)")


def test_rf36_7_traduzione_di_con_il_codice(browser, data):
    """«Traduzione di» has the code and the title of the original book: the book is recognized from the code."""
    browser.login("admin")
    book = [1, 2020, None, "stampa", "italiano", None, "Apogeo", "Sala lettura, scaffale A2", "Programmazione", None]
    content = sheet(["C001", "Il linguaggio C, seconda copia", "Bianchi, Anna", None, None, *book,
                     "A002 - The C Programming Language", None, None, None],
                    ["C002", "Manuale di laboratorio", "Bianchi, Anna", None, None, *book, "a002", None, None, None],
                    ["C003", "Dispense di reti", "Bianchi, Anna", None, None, *book, "Z999 - Libro che non c'è", None,
                     None, None],
                    ["C004", "Esercizi di C", "Bianchi, Anna", None, None, *book, "978-0-13-110362-7", None, None,
                     None])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 2 libri importati, 2 righe non importate." in page
    original = data.book("The C Programming Language")
    for title in ("Il linguaggio C, seconda copia", "Manuale di laboratorio"):
        assert data.book_data(data.book(title))["original"] == original, title
    assert ("Riga 4 («Dispense di reti»): Il libro indicato in «Traduzione di» (Z999 - Libro che non c'è) non è nel "
            "catalogo.") in page
    assert ("Riga 5 («Esercizi di C»): In «Traduzione di» scrivi il codice e il titolo del libro originale, nella "
            "forma «A001 - Titolo» (trovato «978-0-13-110362-7»).") in page
    assert data.book("Dispense di reti") is None and data.book("Esercizi di C") is None
    # exported and imported again, «Traduzione di» is the same book
    rows = list(load_workbook(io.BytesIO(browser.get("/libri/excel?q=seconda copia").data))
                .active.iter_rows(values_only=True))
    assert dict(zip(COLUMNS, rows[1]))["Traduzione di"] == "A002 - The C Programming Language"


def test_ui_14_locazione_speciale_nell_import(browser, data):
    """A special location written with other capital letters is the special location: no new location is added."""
    browser.login("admin")
    away = data.location("Non presente al momento")
    content = sheet(["C001", "Dispense di reti", "Bianchi, Anna", None, None, 1, 2021, None, "digitale", "italiano",
                     None, "Apogeo", "non presente al momento", "Reti", None, None, None, None, None],
                    ["C002", "Manuale di laboratorio", "Bianchi, Anna", None, None, 1, 2020, None, "stampa", "italiano",
                     None, "Apogeo", "ARCHIVIO DIGITALE", "Programmazione", None, None, None, None, None])
    page = page_text(confirm(browser, upload(browser, content, "libri.xlsx")))
    assert "Importazione conclusa: 1 libro importato, 1 riga non importata." in page
    assert data.book_data(data.book("Dispense di reti"))["location"] == away
    assert ("Riga 3 («Manuale di laboratorio»): Un libro a stampa non può avere come locazione «Archivio digitale»."
            in page)
    assert data.count("locations") == 8


def test_rf36_file_di_esempio():
    """The example file has the rows written in sample_data, with the columns of the Excel sheet of the books."""
    rows = list(load_workbook(EXAMPLE).active.iter_rows(values_only=True))
    assert rows == [tuple(COLUMNS)] + [tuple(row) for row in sample_data.IMPORT_EXAMPLE_ROWS]


def test_rf36_annulla(browser, data):
    browser.login("admin")
    response = upload(browser, EXAMPLE.read_bytes(), "libri-da-importare.xlsx")
    token = re.search(r'name="token" value="([0-9a-f]{32})"', response.get_data(as_text=True)).group(1)
    browser.post("/importa", {"azione": "annulla", "token": token})
    page = page_text(browser.post("/importa", {"azione": "conferma", "token": token}))
    assert "Il file non è più disponibile" in page
    assert data.count("books") == 14


def test_rf36_solo_amministratore(browser):
    browser.login("giulia.bianchi")
    assert browser.get("/importa").status_code == 403
