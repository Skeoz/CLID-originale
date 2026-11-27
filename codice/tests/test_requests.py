"""Acceptance tests RF-29..RF-35: requests."""
import re
import shutil
from datetime import date, datetime

from clid import clock, create_app, db, sample_data
from helpers import ADMIN_PASSWORD, Data, page_text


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
    assert "Le mie richieste In attesa Esiti Esiti delle richieste 3 concluse Elimina tutte" in page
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
    assert len(re.findall(r"\bElimina\b(?! tutte)", page)) == 3  # one for each request, and «Elimina tutte»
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


def test_rf32_2_elimina_tutte(browser, other_browser, data):
    """RF-32 (requirements of 24/11/2026): all the concluded requests of the contributor with one operation."""
    other_browser.login("admin")  # luca.neri has a concluded request too
    other_browser.post(f"/richieste/{data.request_id('Rust')}/rifiuta", {"messaggio": ""})
    browser.login("giulia.bianchi")
    page = browser.text("/richieste/esiti?elimina=tutte")
    assert ("Eliminazione delle richieste concluse Vuoi eliminare tutte le tue 3 richieste concluse? Non compariranno "
            "più nell'elenco. Annulla Elimina tutte") in page
    assert data.count("requests", "status <> 'pending'") == 4  # only a question: nothing deleted
    page = page_text(browser.post("/richieste/esiti/elimina-tutte"))
    assert "Richieste concluse eliminate: 3." in page
    assert "Esiti delle richieste 0 concluse" in page and "Non hai richieste concluse." in page
    assert "Elimina tutte" not in page  # nothing to delete
    assert "Eliminazione delle richieste concluse" not in browser.text("/richieste/esiti?elimina=tutte")
    giulia = data.user("giulia.bianchi")
    assert data.count("requests", "user_id = ? AND status <> 'pending'", giulia) == 0
    assert data.count("requests", "user_id = ? AND status = 'pending'", giulia) == 2  # the pending ones stay
    assert data.count("requests", "user_id = ? AND status = 'rejected'", data.user("luca.neri")) == 1
    # with one concluded request the question says so; nothing to delete: no message
    other_browser.post(f"/richieste/{data.request_id('Il linguaggio C')}/rifiuta", {"messaggio": ""})
    assert "Vuoi eliminare la tua richiesta conclusa?" in browser.text("/richieste/esiti?elimina=tutte")
    browser.post("/richieste/esiti/elimina-tutte")
    page = page_text(browser.post("/richieste/esiti/elimina-tutte"))
    assert "Richieste concluse eliminate" not in page and "Non hai richieste concluse." in page
    # only contributors
    assert other_browser.post("/richieste/esiti/elimina-tutte").status_code == 403


def test_rf32_3_eliminazione_dopo_un_mese(browser, data, monkeypatch):
    """RF-32 (requirements of 24/11/2026): a concluded request that the contributor did not delete is deleted by the
    application one month after it was concluded; the pending requests stay."""
    def at(moment):
        monkeypatch.setattr(clock, "now", lambda: datetime.fromisoformat(moment))
        return page_text(browser.get("/richieste/esiti"))

    browser.login("giulia.bianchi")
    assert "3 concluse" in at("2026-11-16T09:59:59")
    page = at("2026-11-16T10:00:00")  # Mario Rossi: rejected on 16/10/2026 at 10:00
    assert "2 concluse" in page and "Mario Rossi" not in page
    page = at("2026-11-22T11:30:00")  # McGraw Hill: rejected on 22/10/2026 at 11:30
    assert "1 conclusa" in page and "McGraw Hill" not in page and "Apogeo" in page
    page = at("2026-11-23T09:15:00")  # Apogeo: approved on 23/10/2026 at 9:15
    assert "Non hai richieste concluse." in page
    assert data.count("requests", "status <> 'pending'") == 0
    assert "2 in attesa" in browser.text("/richieste/mie")  # made more than a month ago, but pending
    assert data.count("requests", "status = 'pending'") == 4


def test_rf32_3_un_mese_dopo():
    """The day one month after: the same day of the next month, or its last day if the month is shorter."""
    assert clock.one_month_after(datetime(2026, 10, 16, 10, 0)) == datetime(2026, 11, 16, 10, 0)
    assert clock.one_month_after(datetime(2026, 10, 31, 8, 30)) == datetime(2026, 11, 30, 8, 30)
    assert clock.one_month_after(datetime(2026, 12, 15, 0, 0)) == datetime(2027, 1, 15, 0, 0)
    assert clock.one_month_after(datetime(2028, 1, 31, 12, 0)) == datetime(2028, 2, 29, 12, 0)  # leap year


def test_rf32_3_eliminazione_all_avvio(sample_database, tmp_path, monkeypatch):
    """The concluded requests older than a month are deleted also when the application starts."""
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    monkeypatch.setattr(clock, "now", lambda: datetime(2026, 11, 22, 12, 0))
    data = Data(create_app({"DATABASE": str(path), "SECRET_KEY": "x", "TESTING": True}))
    assert [row["name"] for row in data.all("SELECT name FROM requests WHERE status <> 'pending'")] == ["Apogeo"]
    assert data.count("requests", "status = 'pending'") == 4


def test_dati_di_esempio_caricati_un_altro_giorno(tmp_path, monkeypatch):
    """Sample data loaded on another day: the dates of the requests move by the same days, so that no concluded
    request is older than a month (it would be deleted at once)."""
    monkeypatch.setattr(clock, "today", lambda: date(2026, 12, 7))  # 41 days after the day of the mockups
    path = tmp_path / "clid.sqlite3"
    db.create_database(path, ADMIN_PASSWORD)
    connection = db.connect(path)
    try:
        sample_data.load(connection)
        rows = {row["name"]: (row["created_at"], row["concluded_at"]) for row in connection.execute(
            "SELECT name, created_at, concluded_at FROM requests")}
    finally:
        connection.close()
    assert rows["Mario Rossi"] == ("2026-11-25T17:30:00", "2026-11-26T10:00:00")
    assert rows["Il linguaggio C"] == ("2026-12-04T16:05:00", None)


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
    # «Python Crash Course» (without ISBN) is already in the catalogue: first the warning (asked by the user on
    # 27/11/2026), then, with «Prosegui», the confirmation
    page = browser.text(f"/richieste?approva={request_id}")
    assert ("Possibile duplicato: nel catalogo c'è già «Python Crash Course» di Eric Matthes (No Starch Press, "
            "edizione 3, 2023, inglese, a stampa, senza ISBN). Vuoi proseguire con l'approvazione?") in page
    assert "Annulla Prosegui" in page and "Vuoi approvare" not in page
    assert ("Vuoi approvare la richiesta di giulia.bianchi «Aggiunta di un libro: Python Crash Course»? Il libro sarà "
            "inserito nel catalogo e giulia.bianchi vedrà l'esito in «Le mie richieste».") in browser.text(
        f"/richieste?approva={request_id}&prosegui=1")
    page = page_text(browser.post(f"/richieste/{request_id}/approva"))
    assert ("Richiesta approvata: il libro «Python Crash Course» è stato inserito nel catalogo. giulia.bianchi vedrà "
            "l'esito in «Le mie richieste».") in page
    assert data.count("books") == 15
    assert "15 libri in totale" in browser.text("/")


def test_rf34_4_stesso_isbn_all_approvazione(browser, other_browser, data):
    """Requirements of 27/11/2026: two pending requests with the same ISBN can both be approved; before approving
    the second one, the application says that it is a possible duplicate of the first and asks whether to go on.
    The same for a change of a book and for a request without duplicates (no warning)."""
    other_browser.login("giulia.bianchi")
    first = data.new_book_form(code="C001", title="Manuale di laboratorio", isbn="978-88-04-12345-3",
                               author=[data.person("Bianchi", "Anna")], edition="1", year="2020", language="italiano")
    second = {**first, "code": "C002", "title": "Manuale di laboratorio (seconda copia)"}
    for form in (first, second):
        other_browser.post("/libri/nuovo", {**form, "azione": "conferma"})
    think = data.book("Think Python")
    other_browser.post(f"/libri/{think}/modifica", {**data.book_form(think, isbn="978-88-04-12345-3"),
                                                    "azione": "conferma"})
    browser.login("admin")
    first_id, second_id = data.request_id("Manuale di laboratorio"), data.request_id(
        "Manuale di laboratorio (seconda copia)")
    change_id = data.request_id("Think Python")
    # no possible duplicate yet: directly the confirmation
    assert "Vuoi approvare la richiesta" in browser.text(f"/richieste?approva={first_id}")
    assert "Richiesta approvata" in page_text(browser.post(f"/richieste/{first_id}/approva"))
    page = browser.text(f"/richieste?approva={second_id}")
    assert ("Possibile duplicato: nel catalogo c'è già «Manuale di laboratorio» di Anna Bianchi (No Starch Press, "
            "edizione 1, 2020, italiano, a stampa, con lo stesso ISBN 978-88-04-12345-3), diverso solo per il titolo. "
            "Vuoi proseguire con l'approvazione?") in page
    assert "Vuoi approvare" not in page
    html = browser.get(f"/richieste?approva={second_id}").get_data(as_text=True)
    assert f'href="/richieste?approva={second_id}&amp;prosegui=1#richiesta-{second_id}">Prosegui</a>' in html
    assert "Vuoi approvare la richiesta" in browser.text(f"/richieste?approva={second_id}&prosegui=1")
    assert "Richiesta approvata" in page_text(browser.post(f"/richieste/{second_id}/approva"))
    assert data.count("books", "isbn = '978-88-04-12345-3'") == 2
    # a change: «Think Python» would get the same ISBN of the two books
    page = browser.text(f"/richieste?approva={change_id}")
    assert "con lo stesso ISBN 978-88-04-12345-3" in page and "Vuoi proseguire con l'approvazione?" in page
    assert "Richiesta approvata" in page_text(browser.post(f"/richieste/{change_id}/approva"))
    assert data.count("books", "isbn = '978-88-04-12345-3'") == 3
    # the warning keeps the contributor chosen in the list
    other_browser.post("/libri/nuovo", {**second, "code": "C003", "azione": "conferma"})
    third_id = data.request_id("Manuale di laboratorio (seconda copia)")
    html = browser.get(f"/richieste?contributore=giulia.bianchi&approva={third_id}").get_data(as_text=True)
    assert "Possibile duplicato" in html
    assert f"contributore=giulia.bianchi&amp;approva={third_id}&amp;prosegui=1" in html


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
