"""Acceptance tests RF-11 (Excel), RF-12 (PDF) and UI-6 (a PDF easy to read)."""
import io
import re

from openpyxl import load_workbook
from pypdf import PdfReader

from clid import catalog, db, exporting

COLUMNS = ["Codice", "Titolo", "Autore(i)", "Curatore(i)", "Traduttore(i)", "Edizione", "Anno di pubblicazione",
           "Anno di scrittura", "Formato", "Lingua", "ISBN", "Editore", "Locazione", "Argomenti", "Tipi di istruzione",
           "Traduzione di", "Anni accademici di utilizzo", "Donatore", "Note"]


def sheet_rows(response):
    return list(load_workbook(io.BytesIO(response.data)).active.iter_rows(values_only=True))


def pdf_pages(data):
    return [page.extract_text() for page in PdfReader(io.BytesIO(data)).pages]


def test_rf11_1_excel(browser):
    response = browser.get("/libri/excel?q=kernighan&ordine=anno&verso=asc&per_pagina=5&pagina=1")
    assert response.mimetype == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    assert "libri-selezionati.xlsx" in response.headers["Content-Disposition"]
    rows = sheet_rows(response)
    assert list(rows[0]) == COLUMNS
    assert [row[1] for row in rows[1:]] == ["The UNIX Programming Environment", "The C Programming Language",
                                            "Il linguaggio C"]
    assert [row[0] for row in rows[1:]] == ["A007", "A002", "A003"]
    italian = dict(zip(COLUMNS, rows[3]))
    assert italian["Codice"] == "A003"
    assert italian["Autore(i)"] == "Kernighan, Brian W.; Ritchie, Dennis M."
    assert (italian["Curatore(i)"], italian["Traduttore(i)"]) == (None, "Laura Ferri")
    assert (italian["Edizione"], italian["Anno di pubblicazione"], italian["Anno di scrittura"]) == (2, 2004, 1988)
    year_of_writing = COLUMNS.index("Anno di scrittura")
    assert [row[year_of_writing] for row in rows[1:3]] == [None, None]  # the other two books have no year of writing
    assert (italian["Formato"], italian["Lingua"]) == ("stampa", "italiano")
    assert italian["ISBN"] == "978-88-7192-200-3"
    assert (italian["Editore"], italian["Locazione"]) == ("Pearson", "Sala lettura, scaffale B2")
    assert italian["Argomenti"] == "C"
    assert italian["Tipi di istruzione"] == "Istituto tecnico; Laurea triennale"
    assert italian["Traduzione di"] == "978-0-13-110362-7"
    assert italian["Anni accademici di utilizzo"] == "2019/20-2022/23; 2024/25"
    assert italian["Donatore"] is None and italian["Note"] is None


def test_rf11_1_tutti_i_libri_selezionati(browser):
    """All the selected books, not only those of the page shown."""
    rows = sheet_rows(browser.get("/libri/excel?q=&per_pagina=5&pagina=2"))
    assert len(rows) == 15  # header and 14 books


def test_rf11_2_data_nascita(browser):
    rows = sheet_rows(browser.get("/libri/excel?q=knuth"))
    assert rows[1][COLUMNS.index("Autore(i)")] == "Knuth, Donald E. (10/01/1938)"
    assert rows[1][COLUMNS.index("Donatore")] == "Biblioteca del DIBRIS"


def test_rf11_3_curatori_e_traduttori(browser):
    rows = sheet_rows(browser.get("/libri/excel?q=ferri"))
    assert list(rows[0][2:5]) == ["Autore(i)", "Curatore(i)", "Traduttore(i)"]  # RNF-03
    books = {row[1]: dict(zip(COLUMNS, row)) for row in rows[1:]}
    assert (books["Il linguaggio C"]["Curatore(i)"], books["Il linguaggio C"]["Traduttore(i)"]) == (None, "Laura Ferri")
    java = books["Java. Fondamenti di programmazione"]
    assert (java["Curatore(i)"], java["Traduttore(i)"]) == ("Giorgio Valli", "Laura Ferri; Marco Gallo")
    assert "Autori" not in rows[0]


def test_rf12_1_pdf(browser):
    response = browser.get("/libri/pdf?q=kernighan&ordine=anno&verso=asc")
    assert response.mimetype == "application/pdf"
    assert response.data.startswith(b"%PDF")
    text = "\n".join(pdf_pages(response.data))
    first = text.index("1. The UNIX Programming Environment")
    second = text.index("2. The C Programming Language")
    third = text.index("3. Il linguaggio C")
    assert first < second < third
    italian = text[third:]
    for item in ("Autore(i) Kernighan, Brian W.; Ritchie, Dennis M.", "Traduttore(i) Laura Ferri", "Codice A003", "Edizione 2", "Anno di pubblicazione 2004",
                 "Anno di scrittura 1988", "ISBN 978-88-7192-200-3", "Lingua italiano", "Formato stampa", "Editore Pearson",
                 "Locazione Sala lettura, scaffale B2", "Traduzione di The C Programming Language", "Argomenti C",
                 "Tipi di istruzione Istituto tecnico, Laurea triennale",
                 "Anni accademici di utilizzo 2019/20–2022/23, 2024/25"):
        assert item in italian, item
    assert "Ricerca per testo «kernighan»" in text
    assert "Anno di scrittura" not in text[:third]  # the other two books have no year of writing
    assert "Codice A007" in text[first:second] and "Codice A002" in text[second:third]


def test_rf12_1_donatore_e_note(browser):
    """The data that only some books have are there too."""
    text = "\n".join(pdf_pages(browser.get("/libri/pdf?q=knuth").data))
    assert "Autore(i) Knuth, Donald E. (10/01/1938)" in text
    assert "Donatore Biblioteca del DIBRIS" in text and "Note Prima edizione, copia storica." in text


def test_rf12_2_curatori_e_traduttori(browser):
    text = "\n".join(pdf_pages(browser.get("/libri/pdf?q=ferri").data))
    italian, java = text.split("2. Java. Fondamenti di programmazione")
    assert "Traduttore(i) Laura Ferri" in italian and "Curatore(i)" not in italian  # empty data are not there
    lines = java.splitlines()
    assert lines[1].startswith("Autore(i) Deitel, Paul; Deitel, Harvey")
    assert lines[2] == "Curatore(i) Giorgio Valli Traduttore(i) Laura Ferri, Marco Gallo"  # on the same line
    assert "Autori" not in text  # RNF-03


def test_ui_6_senza_campi_vuoti(browser):
    text = "\n".join(pdf_pages(browser.get("/libri/pdf?q=kernighan&ordine=anno&verso=asc").data))
    italian = text[text.index("3. Il linguaggio C"):]
    assert "Donatore" not in italian and "Note" not in italian  # «Il linguaggio C» has neither
    assert "—" not in text
    rows = exporting.pdf_rows({"title": "T", "authors": [], "curators": [], "translators": [], "code": "A001", "edition": 1, "year": 2000, "written_year": None,
                               "isbn": None, "language": "inglese", "format": "stampa", "publisher_name": "P",
                               "location_name": "L", "donor_name": None, "original_title": None, "tags": [],
                               "periods": [], "notes": "  "})
    assert [label for label, _ in rows] == ["Codice", "Edizione", "Anno di pubblicazione", "Lingua", "Formato",
                                            "Editore", "Locazione"]


def test_ui_6_titolo_intestazione_e_numeri_di_pagina(browser):
    pages = pdf_pages(browser.get("/libri/pdf?q=&ordine=anno&verso=asc").data)
    assert len(pages) > 1
    assert pages[0].splitlines()[1:6] == ["Libri selezionati", "Tutti i libri del catalogo",
                                          "14 libri · esportato il 27/10/2026",
                                          "1. The Art of Computer Programming. Volume 1: Fundamental Algorithms",
                                          "Autore(i) Knuth, Donald E. (10/01/1938)"]
    for number, page in enumerate(pages, start=1):
        lines = page.splitlines()
        assert lines[0] == "CLID · Collezione Libri di Informatica per la Didattica"
        assert lines[-1] == f"Pagina {number} di {len(pages)}"


def test_ui_7_autori_non_ripetuti_nel_pdf(browser):
    """Under the title there is the table: authors, publisher and year are not repeated in a line of their own."""
    text = "\n".join(pdf_pages(browser.get("/libri/pdf?q=basi di dati").data))
    lines = text.splitlines()
    title = lines.index("1. Basi di dati")
    assert lines[title + 1] == "Autore(i) Atzeni, Paolo; Ceri, Stefano; Paraboschi, Stefano; Torlone, Riccardo"
    assert "Paolo Atzeni" not in text and "McGraw Hill, 2018" not in text
    assert text.count("Atzeni") == 1 and text.count("McGraw Hill") == 1
    assert text.count("2018") == text.count("Anno di pubblicazione 2018") + text.count("2018/19") == 2


def test_ui_6_dati_brevi_due_per_riga():
    rows = [("Autore(i)", "A"), ("Edizione", "1"), ("Anno di pubblicazione", "2000"), ("Lingua", "inglese"),
            ("Argomenti", "Reti"), ("Donatore", "D")]
    assert exporting.pdf_lines(rows) == [[("Autore(i)", "A")], [("Edizione", "1"), ("Anno di pubblicazione", "2000")],
                                         [("Lingua", "inglese")], [("Argomenti", "Reti")], [("Donatore", "D")]]
    rows = [("Autore(i)", "A"), ("Codice", "A001"), ("Edizione", "1"), ("Anno di pubblicazione", "2000")]
    assert exporting.pdf_lines(rows) == [[("Autore(i)", "A")], [("Codice", "A001"), ("Edizione", "1")],
                                         [("Anno di pubblicazione", "2000")]]
    rows = [("Autore(i)", "A"), ("Curatore(i)", "C"), ("Traduttore(i)", "T"), ("Codice", "A001")]
    assert exporting.pdf_lines(rows) == [[("Autore(i)", "A")], [("Curatore(i)", "C"), ("Traduttore(i)", "T")],
                                         [("Codice", "A001")]]


def test_ui_6_libro_mai_diviso_tra_due_pagine(browser):
    """After the first page every page starts with the title of a book: no book goes on from the page before."""
    pages = pdf_pages(browser.get("/libri/pdf?q=").data)
    numbers = []
    for page in pages:
        numbers += [int(found) for found in re.findall(r"^(\d+)\. ", page, re.M)]
    assert numbers == list(range(1, 15))
    for page in pages[1:]:
        assert re.match(r"\d+\. ", page.splitlines()[1]), page.splitlines()[:2]


def test_ui_6_libro_molto_lungo_e_senza_font(app, monkeypatch):
    """A book longer than a page goes on in the next one; without the fonts of the system the PDF is made anyway."""
    connection = db.connect(app.config["DATABASE"])
    try:
        book = dict(catalog.get_book(connection, 1))
    finally:
        connection.close()
    book["notes"] = "Una nota molto lunga — con «virgolette». " * 400
    assert len(pdf_pages(exporting.pdf([book, book], "Prova"))) > 3
    monkeypatch.setattr(exporting, "_FONT_DIRS", [])
    text = "\n".join(pdf_pages(exporting.pdf([book], "Prova")))
    assert "Una nota molto lunga - con «virgolette»." in text
