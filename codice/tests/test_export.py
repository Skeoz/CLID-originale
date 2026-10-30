"""Acceptance tests RF-10 (Excel) and RF-11 (PDF)."""
import io

from openpyxl import load_workbook
from pypdf import PdfReader

COLUMNS = ["Titolo", "Autori", "Edizione", "Anno di pubblicazione", "Formato", "Lingua", "ISBN", "Editore",
           "Locazione", "Argomenti", "Tipi di istruzione", "Traduzione di", "Anni accademici di utilizzo",
           "Donatore", "Note"]


def sheet_rows(response):
    return list(load_workbook(io.BytesIO(response.data)).active.iter_rows(values_only=True))


def test_rf10_1_excel(browser):
    response = browser.get("/libri/excel?q=kernighan&ordine=anno&verso=asc&per_pagina=5&pagina=1")
    assert response.mimetype == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    assert "libri-selezionati.xlsx" in response.headers["Content-Disposition"]
    rows = sheet_rows(response)
    assert list(rows[0]) == COLUMNS
    assert [row[0] for row in rows[1:]] == ["The UNIX Programming Environment", "The C Programming Language",
                                            "Il linguaggio C"]
    italian = dict(zip(COLUMNS, rows[3]))
    assert italian["Autori"] == "Kernighan, Brian W.; Ritchie, Dennis M."
    assert (italian["Edizione"], italian["Anno di pubblicazione"]) == (2, 2004)
    assert (italian["Formato"], italian["Lingua"]) == ("stampa", "italiano")
    assert italian["ISBN"] == "978-88-7192-200-3"
    assert (italian["Editore"], italian["Locazione"]) == ("Pearson", "Sala lettura, scaffale B2")
    assert italian["Argomenti"] == "C"
    assert italian["Tipi di istruzione"] == "Istituto tecnico; Laurea triennale"
    assert italian["Traduzione di"] == "978-0-13-110362-7"
    assert italian["Anni accademici di utilizzo"] == "2019/20-2022/23; 2024/25"
    assert italian["Donatore"] is None and italian["Note"] is None


def test_rf10_1_tutti_i_libri_selezionati(browser):
    """All the selected books, not only those of the page shown."""
    rows = sheet_rows(browser.get("/libri/excel?q=&per_pagina=5&pagina=2"))
    assert len(rows) == 15  # header and 14 books


def test_rf10_2_data_nascita(browser):
    rows = sheet_rows(browser.get("/libri/excel?q=knuth"))
    assert rows[1][1] == "Knuth, Donald E. (10/01/1938)"
    assert rows[1][13] == "Biblioteca del DIBRIS"


def test_rf11_1_pdf(browser):
    response = browser.get("/libri/pdf?q=kernighan&ordine=anno&verso=asc")
    assert response.mimetype == "application/pdf"
    assert response.data.startswith(b"%PDF")
    text = "\n".join(page.extract_text() for page in PdfReader(io.BytesIO(response.data)).pages)
    first = text.index("1. The UNIX Programming Environment")
    second = text.index("2. The C Programming Language")
    third = text.index("3. Il linguaggio C")
    assert first < second < third
    for item in ("Autori", "Edizione", "Anno di pubblicazione", "Editore", "ISBN", "Lingua", "Formato", "Locazione",
                 "Donatore", "Traduzione di", "Argomenti", "Tipi di istruzione", "Anni accademici di utilizzo", "Note",
                 "978-88-7192-200-3", "Sala lettura, scaffale B2", "Istituto tecnico", "Ricerca per testo"):
        assert item in text, item
    assert "2019/20" in text[third:] and "2024/25" in text[third:]
