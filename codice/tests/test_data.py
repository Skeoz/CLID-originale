"""Acceptance tests RF-17..RF-28: professionals (authors, curators and translators of the books), publishers, donors
and locations («Gestione Dati»)."""
from helpers import page_text


def ask(browser, url, form):
    """Send a form and confirm it: returns the page of the question and the final page. After the confirmation
    the contributor stays in the list of the same data (for example /dati/professionisti), not in «Le mie
    richieste»."""
    question = page_text(browser.post(url, form))
    response = browser.post(url, {**form, "azione": "conferma"}, follow=False)
    assert response.status_code == 302 and response.location == "/".join(url.split("/")[:3]), response.location
    return question, page_text(browser.get(response.location))


# --- Professionals ------------------------------------------------------------------------

HOMONYM = ("Esiste già un professionista con lo stesso nome e cognome: due professionisti omonimi devono avere "
           "entrambi la data di nascita, e date diverse.")


def test_rf17_1_professionista_corretto(browser, other_browser, data):
    browser.login("giulia.bianchi")
    page = browser.text("/dati/professionisti")
    assert "Gestione Dati Professionisti Editori Donatori Locazioni Tag Professionisti" in page  # the tabs
    assert "+ Aggiungi un professionista" in page
    for tab in ("Autori", "Curatori", "Traduttori"):
        assert tab not in page, tab
    # surname, name, birth date and number of books, as author, curator or translator
    assert "Cognome Nome Data di nascita Libri Azioni Abelson Harold 1 Modifica Elimina" in page
    assert "Knuth Donald E. 10/01/1938 1" in page and "Valli Giorgio 2" in page and "Ferri Laura 2" in page
    question, final = ask(browser, "/dati/professionisti/nuovo",
                          {"last_name": "Hopper", "first_name": "Grace", "birth_date": "1906-12-09"})
    assert ("Vuoi chiedere di inserire il professionista «Hopper, Grace»? Il professionista sarà inserito quando "
            "l'amministratore approverà la richiesta.") in question
    assert ("Richiesta registrata: il professionista «Hopper, Grace» sarà inserito quando l'amministratore approverà "
            "la richiesta.") in final
    assert data.count("professionals", "last_name = 'Hopper'") == 0  # only a request, for now
    other_browser.login("admin")
    assert "Aggiunta di un professionista Hopper, Grace" in other_browser.text("/richieste")
    page = page_text(other_browser.post(f"/richieste/{data.request_id('Hopper, Grace')}/approva"))
    assert "Richiesta approvata: il professionista «Hopper, Grace» è stato inserito." in page
    assert "Hopper Grace 09/12/1906 0" in browser.text("/dati/professionisti")
    assert "Hopper, Grace (09/12/1906)" in browser.get("/libri/nuovo").get_data(as_text=True)  # it can be chosen


def test_rf17_2_professionista_simile(browser):
    browser.login("giulia.bianchi")
    form = {"last_name": "knuth", "first_name": "donald e", "birth_date": ""}
    page = page_text(browser.post("/dati/professionisti/nuovo", form))
    assert "Esiste già un professionista simile: «Knuth, Donald E. (10/01/1938)». Vuoi proseguire?" in page
    page = page_text(browser.post("/dati/professionisti/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire il professionista «knuth, donald e»?" in page
    # curators and translators are professionals like the authors
    page = page_text(browser.post("/dati/professionisti/nuovo", {"last_name": "valli", "first_name": "giorgio"}))
    assert "Esiste già un professionista simile: «Valli, Giorgio». Vuoi proseguire?" in page


def test_rf17_3_omonimi(browser, data):
    browser.login("giulia.bianchi")
    for birth_date in ("", "1960-03-12"):
        form = {"last_name": "Rossi", "first_name": "Mario", "birth_date": birth_date}
        assert HOMONYM in page_text(browser.post("/dati/professionisti/nuovo", form))
    form = {"last_name": "Rossi", "first_name": "Mario", "birth_date": "1990-01-01"}
    page = page_text(browser.post("/dati/professionisti/nuovo", form))
    assert ("Esistono già professionisti simili: «Rossi, Mario (12/03/1960)», «Rossi, Mario (05/07/1975)». "
            "Vuoi proseguire?") in page
    page = page_text(browser.post("/dati/professionisti/nuovo", {**form, "azione": "prosegui"}))
    assert "Vuoi chiedere di inserire il professionista «Rossi, Mario»?" in page
    # Laura Ferri, a translator, is already among the professionals
    form = {"last_name": "Ferri", "first_name": "Laura", "birth_date": ""}
    assert HOMONYM in page_text(browser.post("/dati/professionisti/nuovo", form))
    assert data.count("requests") == 7


def test_rf17_4_cognome_mancante(browser):
    browser.login("giulia.bianchi")
    page = page_text(browser.post("/dati/professionisti/nuovo", {"last_name": "", "first_name": "Grace",
                                                                 "birth_date": ""}))
    assert "Scrivi il cognome." in page
    page = page_text(browser.post("/dati/professionisti/nuovo", {"last_name": "Futuro", "first_name": "",
                                                                 "birth_date": "2030-01-01"}))
    assert "La data di nascita non può essere nel futuro." in page


def test_rf18_1_modifica_professionista(browser, other_browser, data):
    browser.login("giulia.bianchi")
    downey, gallo = data.professional("Downey", "Allen B."), data.professional("Gallo", "Marco")
    question, final = ask(browser, f"/dati/professionisti/{downey}/modifica",
                          {"last_name": "Downey", "first_name": "Allen B.", "birth_date": "1967-01-01"})
    assert "Vuoi chiedere di modificare il professionista «Downey, Allen B.»?" in question
    assert ("Richiesta registrata: il professionista «Downey, Allen B.» sarà modificato quando l'amministratore "
            "approverà la richiesta.") in final
    assert "Gestione Dati Professionisti" in final
    assert "Data di nascita — 01/01/1967" in browser.text("/richieste/mie")
    assert data.request_data(data.request_id("Downey, Allen B.")) == {"birth_date": "1967-01-01"}
    # a translator: the same form, with surname, name and birth date
    _question, final = ask(browser, f"/dati/professionisti/{gallo}/modifica",
                           {"last_name": "Gallo", "first_name": "Marco A.", "birth_date": ""})
    assert "Richiesta registrata: il professionista «Gallo, Marco» sarà modificato" in final
    other_browser.login("admin")
    page = other_browser.text("/richieste")
    assert "Modifica di un professionista Gallo, Marco" in page and "Dato Prima Dopo Nome Marco Marco A." in page
    for name in ("Downey, Allen B.", "Gallo, Marco"):
        assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{data.request_id(name)}/approva"))
    assert data.professional("Gallo", "Marco A.") == gallo
    assert "Traduttore(i) Marco A. Gallo" in browser.text(f"/libri/{data.book('Reti di calcolatori')}")


def test_rf18_2_modifica_non_corretta(browser, data):
    browser.login("giulia.bianchi")
    url = f"/dati/professionisti/{data.professional('Bianchi', 'Anna')}/modifica"
    page = page_text(browser.post(url, {"last_name": "Rossi", "first_name": "Mario", "birth_date": ""}))
    assert HOMONYM in page
    page = page_text(browser.post(url, {"last_name": "pike", "first_name": "rob", "birth_date": ""}))
    assert "Esiste già un professionista simile: «Pike, Rob». Vuoi proseguire?" in page
    page = page_text(browser.post(url, {"last_name": "Bianchi", "first_name": "Anna", "birth_date": ""}))
    assert "Non hai cambiato nessun dato del professionista." in page
    assert data.count("requests") == 7


def test_rf19_1_elimina_professionista(browser, other_browser, data):
    browser.login("giulia.bianchi")
    bianchi, moretti = data.professional("Bianchi", "Anna"), data.professional("Moretti", "Francesca")
    url = f"/dati/professionisti/{bianchi}/elimina"
    assert ("Eliminazione di un professionista Vuoi chiedere di eliminare il professionista «Bianchi, Anna»?"
            in browser.text(url))
    page = page_text(browser.post(url))
    assert ("Richiesta registrata: il professionista «Bianchi, Anna» sarà eliminato quando l'amministratore "
            "approverà la richiesta.") in page and "Gestione Dati Professionisti" in page
    page = page_text(browser.post(f"/dati/professionisti/{moretti}/elimina"))
    assert "Richiesta registrata: il professionista «Moretti, Francesca» sarà eliminato" in page
    other_browser.login("admin")
    for name in ("Bianchi, Anna", "Moretti, Francesca"):
        assert "Richiesta approvata" in page_text(other_browser.post(f"/richieste/{data.request_id(name)}/approva"))
    assert data.professional("Bianchi", "Anna") is None and data.professional("Moretti", "Francesca") is None


def test_rf19_2_professionista_con_libri(browser, data):
    browser.login("giulia.bianchi")
    cases = [(("Knuth", "Donald E."), "Il professionista «Knuth, Donald E.» non può essere eliminato: è autore di "
                                      "1 libro."),
             (("Kernighan", "Brian W."), "Il professionista «Kernighan, Brian W.» non può essere eliminato: è autore "
                                         "di 3 libri."),
             (("Valli", "Giorgio"), "Il professionista «Valli, Giorgio» non può essere eliminato: è curatore di "
                                    "2 libri."),
             (("Ferri", "Laura"), "Il professionista «Ferri, Laura» non può essere eliminato: è traduttore di 2 libri.")]
    for name, message in cases:
        url = f"/dati/professionisti/{data.professional(*name)}/elimina"
        assert message in browser.text(url), name
        assert message in page_text(browser.post(url)), name
    # a professional with more roles has them all in the message
    reti = data.book("Reti di calcolatori")
    data.all("INSERT INTO book_translators (book_id, professional_id) VALUES (?, ?)", reti,
             data.professional("Knuth", "Donald E."))
    page = browser.text(f"/dati/professionisti/{data.professional('Knuth', 'Donald E.')}/elimina")
    assert "è autore di 1 libro e traduttore di 1 libro." in page
    assert "Knuth Donald E. 10/01/1938 2" in browser.text("/dati/professionisti")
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
    for name in ("Non presente al momento", "Archivio digitale"):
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
    for name in ("Non presente al momento", "Archivio digitale"):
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
    assert "Accedi per continuare." in browser.text("/dati/professionisti")
    browser.login("admin")
    for url in ("/dati/professionisti", "/dati/professionisti/nuovo", "/dati/editori", "/dati/donatori/nuovo",
                "/dati/locazioni", "/dati/tag/nuovo"):
        assert browser.get(url).status_code == 403, url


def test_schede_autori_curatori_traduttori_tolte(browser):
    """Since 18/11/2026 the authors, curators and translators are all in the tab «Professionisti»: the pages of the
    old tabs do not exist any more, and «Gestione Dati» opens on «Professionisti»."""
    browser.login("giulia.bianchi")
    for url in ("/dati/autori", "/dati/curatori", "/dati/traduttori", "/dati/autori/nuovo", "/dati/curatori/nuovo",
                "/dati/traduttori/1/modifica"):
        assert browser.get(url).status_code == 404, url
    response = browser.get("/dati/", follow=False)
    assert response.status_code == 302 and response.location == "/dati/professionisti"
    for url in ("/dati/professionisti", "/dati/editori", "/dati/donatori", "/dati/locazioni", "/dati/tag"):
        page = browser.text(url)
        assert "Professionisti Editori Donatori Locazioni Tag" in page, url
        assert "Autori" not in page and "Curatori" not in page and "Traduttori" not in page, url
