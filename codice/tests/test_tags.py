"""Acceptance tests RT-01..RT-04: tags."""
from helpers import page_text


def test_rt01_1_tag_corretto(browser, data):
    browser.login("giulia.bianchi")
    assert "+ Aggiungi un tag" in browser.text("/dati/tag")
    form = {"name": "Go", "kind": "argomento", "parent": [data.tag("Linguaggi di programmazione")]}
    page = page_text(browser.post("/dati/tag/nuovo", form))
    assert ("Vuoi chiedere di aggiungere il tag «Go»? Il tag sarà aggiunto quando l'amministratore approverà la "
            "richiesta.") in page
    response = browser.post("/dati/tag/nuovo", {**form, "azione": "conferma"}, follow=False)
    assert response.status_code == 302 and response.location == "/dati/tag"  # stays in the list of the tags
    page = page_text(browser.get(response.location))
    assert "Richiesta registrata: il tag «Go» sarà aggiunto quando l'amministratore approverà la richiesta." in page
    assert "Nome Go Tipo argomento Super-tag Linguaggi di programmazione" in browser.text("/richieste/mie")
    assert data.tag("Go") is None


def test_rt01_2_tag_non_corretto(browser, data):
    browser.login("giulia.bianchi")
    page = page_text(browser.post("/dati/tag/nuovo", {"name": "Python", "kind": "argomento"}))
    assert "Esiste già un tag con questo nome." in page
    page = page_text(browser.post("/dati/tag/nuovo", {"name": "Robotica", "kind": "argomento",
                                                     "parent": [data.tag("Università")]}))
    assert ("Un tag deve essere dello stesso tipo dei suoi super-tag: «Robotica» è un argomento, «Università» è un "
            "tipo di istruzione.") in page
    assert "Scegli il tipo." in page_text(browser.post("/dati/tag/nuovo", {"name": "Robotica"}))
    assert data.count("requests") == 7


def test_rt02_1_rinomina(browser, data):
    browser.login("admin")
    tag = data.tag("Unix e Linux")
    form = {"operazione": "rinomina", "name": "Unix e GNU/Linux"}
    assert "Vuoi rinominare il tag «Unix e Linux» in «Unix e GNU/Linux»?" in page_text(browser.post(f"/tag/{tag}", form))
    page = page_text(browser.post(f"/tag/{tag}", {**form, "azione": "conferma"}))
    assert "Tag rinominato: «Unix e Linux» ora si chiama «Unix e GNU/Linux»." in page
    assert "Unix e GNU/Linux" in browser.text(f"/libri/{data.book('The C Programming Language')}")
    page = page_text(browser.post(f"/tag/{data.tag('Java')}", {"operazione": "rinomina", "name": "Python"}))
    assert "Esiste già un tag con questo nome." in page


def test_rt03_1_cambia_super_tag(browser, data):
    browser.login("admin")
    tag = data.tag("Sicurezza informatica")
    form = {"operazione": "super-tag", "parent": [data.tag("Reti"), data.tag("Sistemi operativi")]}
    page = page_text(browser.post(f"/tag/{tag}", form))
    assert "Vuoi cambiare i super-tag di «Sicurezza informatica»? Il tag è sotto Reti, Sistemi operativi." in page
    page = page_text(browser.post(f"/tag/{tag}", {**form, "azione": "conferma"}))
    assert "Super-tag cambiati: «Sicurezza informatica» ora è sotto Reti, Sistemi operativi." in page
    home = browser.get("/").get_data(as_text=True)
    assert home.count('data-tag-name="Sicurezza informatica"') == 2
    form = {"operazione": "super-tag", "parent": [data.tag("Sistemi operativi")], "azione": "conferma"}
    assert "ora è sotto Sistemi operativi." in page_text(browser.post(f"/tag/{tag}", form))
    assert data.all("SELECT parent_id FROM tag_parents WHERE tag_id = ?", tag)[0][0] == data.tag("Sistemi operativi")
    form = {"operazione": "super-tag", "azione": "conferma"}
    assert "«Sicurezza informatica» ora non ha super-tag." in page_text(browser.post(f"/tag/{tag}", form))


def test_rt03_2_ciclo_e_tipo(browser, data):
    browser.login("admin")
    page = page_text(browser.post(f"/tag/{data.tag('Programmazione')}",
                                  {"operazione": "super-tag", "parent": [data.tag("JavaScript")], "azione": "conferma"}))
    assert "Un tag non può essere discendente di sé stesso" in page
    page = page_text(browser.post(f"/tag/{data.tag('SQL')}",
                                  {"operazione": "super-tag", "parent": [data.tag("Università")], "azione": "conferma"}))
    assert "Un tag deve essere dello stesso tipo dei suoi super-tag" in page
    assert data.count("tag_parents", "tag_id = ?", data.tag("Programmazione")) == 0


def test_rt04_1_elimina_tag(browser, data):
    browser.login("admin")
    tag = data.tag("Sicurezza informatica")
    assert "Vuoi eliminare il tag «Sicurezza informatica»?" in browser.text(f"/tag/{tag}/elimina")
    assert "Tag eliminato: «Sicurezza informatica»." in page_text(browser.post(f"/tag/{tag}/elimina"))
    assert data.tag("Sicurezza informatica") is None
    page = browser.text(f"/tag/{data.tag('Python')}/elimina")
    assert "Il tag «Python» non può essere eliminato: è assegnato a 2 libri." in page
    page = page_text(browser.post(f"/tag/{data.tag('Programmazione')}/elimina"))
    assert "Il tag «Programmazione» non può essere eliminato: ha dei sotto-tag." in page
    assert data.tag("Programmazione") is not None


def test_rt04_2_solo_amministratore(browser):
    browser.login("giulia.bianchi")
    response = browser.get("/tag")
    assert response.status_code == 403
    assert "Non hai il permesso di vedere questa pagina." in page_text(response)
