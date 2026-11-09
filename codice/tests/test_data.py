"""Acceptance tests RF-17..RF-28: authors, publishers, donors and locations («Gestione Dati»)."""
from helpers import page_text


def ask(browser, url, form):
    """Send a form and confirm it: returns the page of the question and the final page. After the confirmation
    the contributor stays in the list of the same data (for example /dati/autori), not in «Le mie richieste»."""
    question = page_text(browser.post(url, form))
    response = browser.post(url, {**form, "azione": "conferma"}, follow=False)
    assert response.status_code == 302 and response.location == "/".join(url.split("/")[:3]), response.location
    return question, page_text(browser.get(response.location))


# --- Authors ----------------------------------------------------------------------------

def test_rf17_1_autore_corretto(browser, data):
    browser.login("giulia.bianchi")
    assert "+ Aggiungi un autore" in browser.text("/dati/autori")
    question, final = ask(browser, "/dati/autori/nuovo",
                          {"last_name": "Hopper", "first_name": "Grace", "birth_date": "1906-12-09"})
    assert ("Vuoi chiedere di inserire l'autore «Hopper, Grace»? L'autore sarà inserito quando l'amministratore "
            "approverà la richiesta.") in question
    assert ("Richiesta registrata: l'autore «Hopper, Grace» sarà inserito quando l'amministratore approverà la "
            "richiesta.") in final
    assert data.count("authors", "last_name = 'Hopper'") == 0  # only a request, for now


def test_rf17_2_autore_simile(browser):
    browser.login("giulia.bianchi")
    form = {"last_name": "knuth", "first_name": "donald e", "birth_date": ""}
    page = page_text(browser.post("/dati/autori/nuovo", form))
    assert "Esiste già un autore simile: «Knuth, Donald E. (10/01/1938)». Vuoi proseguire?" in page
    page = page_text(browser.post("/dati/autori/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire l'autore «knuth, donald e»?" in page


def test_rf17_3_omonimi(browser):
    browser.login("giulia.bianchi")
    homonym_error = ("Esiste già un autore con lo stesso nome e cognome: due autori omonimi devono avere entrambi la "
                     "data di nascita, e date diverse.")
    for birth_date in ("", "1960-03-12"):
        form = {"last_name": "Rossi", "first_name": "Mario", "birth_date": birth_date}
        assert homonym_error in page_text(browser.post("/dati/autori/nuovo", form))
    form = {"last_name": "Rossi", "first_name": "Mario", "birth_date": "1990-01-01"}
    page = page_text(browser.post("/dati/autori/nuovo", form))
    assert ("Esistono già autori simili: «Rossi, Mario (12/03/1960)», «Rossi, Mario (05/07/1975)». "
            "Vuoi proseguire?") in page
    page = page_text(browser.post("/dati/autori/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire l'autore «Rossi, Mario»?" in page


def test_rf17_4_cognome_mancante(browser):
    browser.login("giulia.bianchi")
    page = page_text(browser.post("/dati/autori/nuovo", {"last_name": "", "first_name": "Grace", "birth_date": ""}))
    assert "Scrivi il cognome." in page
    page = page_text(browser.post("/dati/autori/nuovo", {"last_name": "Futuro", "first_name": "",
                                                        "birth_date": "2030-01-01"}))
    assert "La data di nascita non può essere nel futuro." in page


def test_rf18_1_modifica_autore(browser, data):
    browser.login("giulia.bianchi")
    author = data.author("Downey", "Allen B.")
    question, final = ask(browser, f"/dati/autori/{author}/modifica",
                          {"last_name": "Downey", "first_name": "Allen B.", "birth_date": "1967-01-01"})
    assert "Vuoi chiedere di modificare l'autore «Downey, Allen B.»?" in question
    assert ("Richiesta registrata: l'autore «Downey, Allen B.» sarà modificato quando l'amministratore approverà la "
            "richiesta.") in final
    assert "Gestione Dati Autori" in final
    assert "Data di nascita — 01/01/1967" in browser.text("/richieste/mie")
    assert data.request_data(data.request_id("Downey, Allen B.")) == {"birth_date": "1967-01-01"}


def test_rf18_2_modifica_non_corretta(browser, data):
    browser.login("giulia.bianchi")
    url = f"/dati/autori/{data.author('Bianchi', 'Anna')}/modifica"
    page = page_text(browser.post(url, {"last_name": "Rossi", "first_name": "Mario", "birth_date": ""}))
    assert "Esiste già un autore con lo stesso nome e cognome" in page
    page = page_text(browser.post(url, {"last_name": "pike", "first_name": "rob", "birth_date": ""}))
    assert "Esiste già un autore simile: «Pike, Rob». Vuoi proseguire?" in page
    page = page_text(browser.post(url, {"last_name": "Bianchi", "first_name": "Anna", "birth_date": ""}))
    assert "Non hai cambiato nessun dato dell'autore." in page


def test_rf19_1_elimina_autore(browser, data):
    browser.login("giulia.bianchi")
    url = f"/dati/autori/{data.author('Bianchi', 'Anna')}/elimina"
    assert "Vuoi chiedere di eliminare l'autore «Bianchi, Anna»?" in browser.text(url)
    assert ("Richiesta registrata: l'autore «Bianchi, Anna» sarà eliminato quando l'amministratore approverà la "
            "richiesta.") in page_text(browser.post(url))


def test_rf19_2_autore_con_libri(browser, data):
    browser.login("giulia.bianchi")
    page = browser.text(f"/dati/autori/{data.author('Knuth', 'Donald E.')}/elimina")
    assert "L'autore «Knuth, Donald E.» non può essere eliminato: è autore di 1 libro." in page
    page = browser.text(f"/dati/autori/{data.author('Kernighan', 'Brian W.')}/elimina")
    assert "è autore di 3 libri." in page
    assert data.count("requests") == 7


# --- Publishers ---------------------------------------------------------------------------

def test_rf20_1_editore_corretto(browser):
    browser.login("giulia.bianchi")
    question, final = ask(browser, "/dati/editori/nuovo", {"name": "Hoepli"})
    assert ("Vuoi chiedere di inserire l'editore «Hoepli»? L'editore sarà inserito quando l'amministratore "
            "approverà la richiesta.") in question
    assert ("Richiesta registrata: l'editore «Hoepli» sarà inserito quando l'amministratore approverà la "
            "richiesta.") in final


def test_rf20_2_editore_esistente_simile(browser):
    browser.login("giulia.bianchi")
    assert "Esiste già un editore con questo nome." in page_text(browser.post("/dati/editori/nuovo", {"name": "Pearson"}))
    page = page_text(browser.post("/dati/editori/nuovo", {"name": "oreilly media"}))
    assert "Esiste già un editore con un nome simile: «O'Reilly Media». Vuoi proseguire?" in page
    assert "Scrivi il nome." in page_text(browser.post("/dati/editori/nuovo", {"name": "  "}))


def test_rf21_1_modifica_editore(browser, data):
    browser.login("giulia.bianchi")
    _question, final = ask(browser, f"/dati/editori/{data.publisher('Green Tea Press')}/modifica",
                           {"name": "Green Tea Press Inc."})
    assert ("Richiesta registrata: l'editore «Green Tea Press» sarà modificato quando l'amministratore approverà la "
            "richiesta.") in final
    page = page_text(browser.post(f"/dati/editori/{data.publisher('Jackson Libri')}/modifica", {"name": "Pearson"}))
    assert "Esiste già un editore con questo nome." in page


def test_rf22_1_elimina_editore(browser, data):
    browser.login("giulia.bianchi")
    page = page_text(browser.post(f"/dati/editori/{data.publisher('Jackson Libri')}/elimina"))
    assert "Richiesta registrata: l'editore «Jackson Libri» sarà eliminato" in page
    page = browser.text(f"/dati/editori/{data.publisher('Pearson')}/elimina")
    assert "L'editore «Pearson» non può essere eliminato: è editore di 3 libri." in page


# --- Donors ---------------------------------------------------------------------------------

def test_rf23_1_donatore(browser):
    browser.login("giulia.bianchi")
    _question, final = ask(browser, "/dati/donatori/nuovo", {"name": "Associazione Amici della Biblioteca"})
    assert "Richiesta registrata: il donatore «Associazione Amici della Biblioteca» sarà inserito" in final
    page = page_text(browser.post("/dati/donatori/nuovo", {"name": "Mario Rossi"}))
    assert "Esiste già un donatore con questo nome." in page
    page = page_text(browser.post("/dati/donatori/nuovo", {"name": "biblioteca del dibris"}))
    assert "Esiste già un donatore con un nome simile: «Biblioteca del DIBRIS». Vuoi proseguire?" in page


def test_rf24_1_modifica_donatore(browser, data):
    browser.login("giulia.bianchi")
    _question, final = ask(browser, f"/dati/donatori/{data.donor('Prof. Giovanni Verdi')}/modifica",
                           {"name": "Prof. Giovanni Verdi (Università di Genova)"})
    assert ("Richiesta registrata: il donatore «Prof. Giovanni Verdi» sarà modificato quando l'amministratore "
            "approverà la richiesta.") in final


def test_rf25_1_elimina_donatore(browser, data):
    browser.login("giulia.bianchi")
    page = page_text(browser.post(f"/dati/donatori/{data.donor('Mario Rossi')}/elimina"))
    assert "Richiesta registrata: il donatore «Mario Rossi» sarà eliminato" in page
    page = browser.text(f"/dati/donatori/{data.donor('Biblioteca del DIBRIS')}/elimina")
    assert "Il donatore «Biblioteca del DIBRIS» non può essere eliminato: ha donato 2 libri." in page


# --- Locations ---------------------------------------------------------------------------------

def test_rf26_1_locazione(browser):
    browser.login("giulia.bianchi")
    question, final = ask(browser, "/dati/locazioni/nuovo", {"name": "Sala lettura, scaffale C1"})
    assert "Vuoi chiedere di inserire la locazione «Sala lettura, scaffale C1»? La locazione sarà inserita" in question
    assert ("Richiesta registrata: la locazione «Sala lettura, scaffale C1» sarà inserita quando l'amministratore "
            "approverà la richiesta.") in final
    page = page_text(browser.post("/dati/locazioni/nuovo", {"name": "Archivio digitale"}))
    assert "Esiste già una locazione con questo nome." in page


def test_rf26_2_locazione_simile(browser):
    browser.login("giulia.bianchi")
    form = {"name": "archivio digitale"}
    page = page_text(browser.post("/dati/locazioni/nuovo", form))
    assert "Esiste già una locazione con un nome simile: «Archivio digitale». Vuoi proseguire?" in page
    assert "Torna al modulo" in page and "Vuoi chiedere" not in page
    page = page_text(browser.post("/dati/locazioni/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire la locazione «archivio digitale»?" in page


def test_rf27_1_modifica_locazione(browser, data):
    browser.login("giulia.bianchi")
    _question, final = ask(browser, f"/dati/locazioni/{data.location('Deposito, armadio 1')}/modifica",
                           {"name": "Deposito, armadio 3"})
    assert "Richiesta registrata: la locazione «Deposito, armadio 1» sarà modificata" in final
    for name in ("non presente al momento", "Archivio digitale"):
        special = data.location(name)
        assert f"/dati/locazioni/{special}/modifica" not in browser.get("/dati/locazioni").get_data(as_text=True)
        message = f"La locazione «{name}» non si può modificare."
        assert message in browser.text(f"/dati/locazioni/{special}/modifica")
        assert message in page_text(browser.post(f"/dati/locazioni/{special}/modifica", {"name": "Altro nome"}))
    assert data.count("requests") == 8 and data.location("Altro nome") is None


def test_rf27_2_modifica_locazione_simile(browser, data):
    browser.login("giulia.bianchi")
    url = f"/dati/locazioni/{data.location('Deposito, armadio 1')}/modifica"
    form = {"name": "sala riunioni armadio 2"}
    page = page_text(browser.post(url, form))
    assert "Esiste già una locazione con un nome simile: «Sala riunioni, armadio 2». Vuoi proseguire?" in page
    page = page_text(browser.post(url, {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di modificare la locazione «Deposito, armadio 1»?" in page
    # a name similar only to the old name of the same location
    page = page_text(browser.post(url, {"name": "deposito armadio 1"}))
    assert "simile" not in page and "Vuoi chiedere di modificare la locazione «Deposito, armadio 1»?" in page


def test_rf28_1_elimina_locazione(browser, data):
    browser.login("giulia.bianchi")
    page = page_text(browser.post(f"/dati/locazioni/{data.location('Deposito, armadio 1')}/elimina"))
    assert "Richiesta registrata: la locazione «Deposito, armadio 1» sarà eliminata" in page
    page = browser.text(f"/dati/locazioni/{data.location('Sala lettura, scaffale A2')}/elimina")
    assert "La locazione «Sala lettura, scaffale A2» non può essere eliminata: vi si trovano 3 libri." in page
    for name in ("non presente al momento", "Archivio digitale"):
        special = data.location(name)
        assert f"/dati/locazioni/{special}/elimina" not in browser.get("/dati/locazioni").get_data(as_text=True)
        page = page_text(browser.post(f"/dati/locazioni/{special}/elimina"))
        assert f"La locazione «{name}» non si può eliminare." in page
    assert data.count("requests") == 8 and data.location("Archivio digitale") is not None


def test_rf28_locazioni_speciali_all_approvazione(browser, data):
    """A pending request to rename or delete a special location (for example made on a database where
    «Archivio digitale» was not special yet) cannot be approved."""
    archive = data.location("Archivio digitale")
    data.all("INSERT INTO requests (user_id, created_at, operation, entity, target_id, name, data) VALUES "
             "(?, '2026-10-27T10:00:00', 'edit', 'location', ?, 'Archivio digitale', '{\"name\": \"Archivio\"}')",
             data.user("luca.neri"), archive)
    data.all("INSERT INTO requests (user_id, created_at, operation, entity, target_id, name, data) VALUES "
             "(?, '2026-10-27T10:00:00', 'delete', 'location', ?, 'Archivio digitale', '{}')",
             data.user("luca.neri"), archive)
    browser.login("admin")
    for request_id, verb in [(row[0], row[1]) for row in data.all(
            "SELECT id, operation FROM requests WHERE name = 'Archivio digitale'")]:
        page = page_text(browser.post(f"/richieste/{request_id}/approva"))
        word = "modificare" if verb == "edit" else "eliminare"
        assert f"La locazione «Archivio digitale» non si può {word}." in page
    assert data.count("requests", "name = 'Archivio digitale' AND status = 'pending'") == 2
    assert data.location("Archivio digitale") == archive


def test_gestione_dati_solo_contributori(browser):
    assert "Accedi per continuare." in browser.text("/dati/autori")
    browser.login("admin")
    for url in ("/dati/autori", "/dati/editori", "/dati/donatori/nuovo", "/dati/locazioni", "/dati/tag/nuovo"):
        assert browser.get(url).status_code == 403, url
