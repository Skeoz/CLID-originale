"""Acceptance tests RF-36: import from Excel."""
import io
import re
from pathlib import Path

from openpyxl import Workbook

from clid.exporting import COLUMNS
from helpers import page_text

EXAMPLE = Path(__file__).resolve().parent.parent / "esempi" / "libri-da-importare.xlsx"


def upload(browser, content, filename):
    return browser.post("/importa", {"azione": "carica", "file": (io.BytesIO(content), filename)},
                        content_type="multipart/form-data")


def confirm(browser, response):
    token = re.search(r'name="token" value="([0-9a-f]{32})"', response.get_data(as_text=True)).group(1)
    return browser.post("/importa", {"azione": "conferma", "token": token})


def test_rf36_1_importazione(browser, data):
    browser.login("admin")
    assert "Anno di pubblicazione, Anno di scrittura, Formato" in page_text(browser.get("/importa"))
    response = upload(browser, EXAMPLE.read_bytes(), "libri-da-importare.xlsx")
    page = page_text(response)
    assert ("Vuoi importare le 7 righe del file «libri-da-importare.xlsx»? I libri delle righe corrette saranno "
            "aggiunti subito al catalogo, senza richieste in attesa.") in page
    assert data.count("books") == 14
    page = page_text(confirm(browser, response))
    assert "Importazione conclusa: 3 libri importati, 4 righe non importate." in page
    imported, rest = page.split("Righe non importate")
    rejected, duplicates = rest.split("Libri importati che sono un possibile duplicato")
    assert "Riga 2: Programmare in Python" in imported and "Riga 4: Python Crash Course" in imported
    assert "Riga 7: Basi di dati: esercizi" in imported
    assert ("Riga 3 («Libro del futuro»): L'anno di pubblicazione non può essere successivo all'anno in corso "
            "(2026).") in rejected
    assert ("Riga 5 («Il linguaggio C (ristampa)»): Il libro indicato in «Traduzione di» (978-88-386-5123-6) non è "
            "nel catalogo.") in rejected
    assert "Riga 6 («Algoritmi»): Il tag «Università» della colonna Argomenti è un tipo di istruzione." in rejected
    assert ("Riga 8 («Reti: appunti di laboratorio»): L'anno di scrittura non può essere successivo all'anno di "
            "pubblicazione (2015).") in rejected
    assert data.book("Reti: appunti di laboratorio") is None
    assert "Riga 4: Python Crash Course — possibile duplicato di «Python Crash Course»" in duplicates
    assert data.count("books") == 17
    assert data.author("Verdi", "Lucia") is not None and data.author("Rossi", "Paolo") is None
    assert data.publisher("Hoepli") and data.location("Sala lettura, scaffale C1")
    assert data.donor("Associazione Amici della Biblioteca")
    assert data.value("SELECT kind FROM tags WHERE name = ?", "Didattica dell'informatica") == "argomento"
    assert data.count("tag_parents", "tag_id = ?", data.tag("Didattica dell'informatica")) == 0
    assert data.count("requests") == 7
    book = data.book_data(data.book("Programmare in Python"))
    assert book["isbn"] == "978-88-04-12345-3" and book["periods"] == [[2022, 2024]]
    assert book["notes"] == "Importato dal foglio di esempio." and book["written_year"] == 2020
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
    # a sheet with the columns used before the year of writing existed
    workbook = Workbook()
    workbook.active.append([name for name in COLUMNS if name != "Anno di scrittura"])
    workbook.active.append(["Libro", "Rossi, Mario", 1, 2020, "stampa", "italiano", None, "Apogeo",
                            "Archivio digitale", "Programmazione", None, None, None, None, None])
    content = io.BytesIO()
    workbook.save(content)
    page = page_text(upload(browser, content.getvalue(), "vecchio.xlsx"))
    assert ("Il file non è un foglio Excel dei libri: la prima riga deve contenere, in quest'ordine, le colonne "
            "Titolo, Autori, Edizione, Anno di pubblicazione, Anno di scrittura, Formato,") in page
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
    assert page.count("Un altro libro ha già questo ISBN") == 3
    assert data.count("books") == 14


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
