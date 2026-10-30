"""Acceptance tests RF-35..RF-39 and RF-41: contributors managed by the administrator."""
from helpers import page_text


def test_rf35_1_crea_contributore(browser, data):
    browser.login("admin")
    form = {"username": "paolo.blu", "email": "paolo.blu@example.it", "password": "Libri.2026"}
    page = page_text(browser.post("/contributori/nuovo", form))
    assert "Vuoi creare il contributore «paolo.blu» (paolo.blu@example.it)?" in page
    page = page_text(browser.post("/contributori/nuovo", {**form, "azione": "conferma"}))
    assert "Contributore creato: paolo.blu." in page
    assert "paolo.blu paolo.blu@example.it attivo" in page
    browser.logout()
    assert "Accesso effettuato come paolo.blu (contributore)." in page_text(browser.login("paolo.blu", "Libri.2026"))


def test_rf35_2_dati_non_corretti(browser, data):
    browser.login("admin")
    page = page_text(browser.post("/contributori/nuovo",
                                  {"username": "ab", "email": "paolo@localhost", "password": "password"}))
    assert "Lo username deve avere da 3 a 50 caratteri." in page
    assert "L'email deve avere la forma nome@dominio, con almeno un punto nel dominio." in page
    assert "La password deve avere almeno 8 caratteri e contenere almeno una lettera maiuscola" in page
    for username in ("Giulia.Bianchi", "ADMIN"):
        page = page_text(browser.post("/contributori/nuovo", {"username": username, "email": "x@example.it",
                                                              "password": "Libri.2026"}))
        assert "Esiste già un utente con questo username." in page
    page = page_text(browser.post("/contributori/nuovo", {"username": "paolo blu!", "email": "x@example.it",
                                                          "password": "Libri.2026"}))
    assert "Lo username può contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso." in page
    page = page_text(browser.post("/contributori/nuovo", {"username": "niccolò", "email": "x@example.it",
                                                          "password": "Libri.2026"}))
    assert "solo lettere senza accenti" in page
    assert data.count("users") == 5


def test_rf36_1_cambia_email(browser, data):
    browser.login("admin")
    url = f"/contributori/{data.user('luca.neri')}/email"
    page = page_text(browser.post(url, {"email": "luca.neri@unige.it"}))
    assert "Vuoi cambiare l'email di luca.neri da «luca.neri@example.it» a «luca.neri@unige.it»?" in page
    page = page_text(browser.post(url, {"email": "luca.neri@unige.it", "azione": "conferma"}))
    assert "Email di luca.neri cambiata." in page and "luca.neri@unige.it" in page
    page = page_text(browser.post(url, {"email": "luca.neri@unige", "azione": "conferma"}))
    assert "L'email deve avere la forma nome@dominio, con almeno un punto nel dominio." in page
    assert data.value("SELECT email FROM users WHERE username = 'luca.neri'") == "luca.neri@unige.it"
    browser.logout()
    assert "Accesso effettuato come luca.neri (contributore)." in page_text(browser.login("luca.neri"))


def test_rf37_1_disattiva(browser, other_browser, data):
    other_browser.login("luca.neri")
    assert "luca.neri · contributore" in other_browser.text("/")
    browser.login("admin")
    url = f"/contributori/{data.user('luca.neri')}/disattiva"
    assert "Vuoi disattivare luca.neri? Non potrà più fare il login." in browser.text(url)
    page = page_text(browser.post(url))
    assert "Contributore disattivato: luca.neri." in page
    assert "luca.neri luca.neri@example.it disattivato" in page
    assert "luca.neri · contributore" not in other_browser.text("/")  # logged out at the next page
    page = page_text(other_browser.login("luca.neri"))
    assert "Il tuo account è disattivato. Contatta l'amministratore." in page


def test_rf38_1_riattiva(browser, data):
    browser.login("admin")
    url = f"/contributori/{data.user('marco.verdi')}/riattiva"
    assert "Vuoi riattivare marco.verdi? Potrà di nuovo fare il login." in browser.text(url)
    assert "Contributore riattivato: marco.verdi." in page_text(browser.post(url))
    browser.logout()
    assert "Accesso effettuato come marco.verdi" in page_text(browser.login("marco.verdi"))


def test_rf39_1_elimina(browser, data):
    browser.login("admin")
    url = f"/contributori/{data.user('sara.gialli')}/elimina"
    assert ("Vuoi eliminare il contributore sara.gialli? Saranno eliminate anche tutte le sue richieste (1)."
            in browser.text(url))
    page = page_text(browser.post(url))
    assert "Contributore eliminato: sara.gialli." in page
    assert "sara.gialli" not in page.split("Contributore eliminato: sara.gialli.")[1]
    assert data.user("sara.gialli") is None
    assert data.request_id("Zanichelli") is None
    assert "Zanichelli" not in browser.text("/richieste")
    browser.logout()
    assert "Username o password sbagliati." in page_text(browser.login("sara.gialli"))


def test_rf39_amministratore_non_si_elimina(browser, data):
    browser.login("admin")
    admin = data.user("admin")
    for action in ("disattiva", "elimina", "email", "password"):
        assert browser.get(f"/contributori/{admin}/{action}").status_code == 404
    assert browser.post(f"/contributori/{admin}/elimina").status_code == 404
    assert data.user("admin") is not None


def test_rf41_1_reimposta_password(browser, data):
    browser.login("admin")
    url = f"/contributori/{data.user('marco.verdi')}/password"
    page = page_text(browser.post(url, {"password": "Ciao.Marco1"}))
    assert "Vuoi reimpostare la password di marco.verdi?" in page
    assert "Password di marco.verdi reimpostata." in page_text(browser.post(url, {"password": "Ciao.Marco1",
                                                                                  "azione": "conferma"}))
    assert "La password deve avere almeno 8 caratteri" in page_text(browser.post(url, {"password": "corta",
                                                                                       "azione": "conferma"}))
    browser.post(f"/contributori/{data.user('marco.verdi')}/riattiva")
    browser.logout()
    assert "Username o password sbagliati." in page_text(browser.login("marco.verdi", "Prova.2026"))
    assert "Accesso effettuato come marco.verdi" in page_text(browser.login("marco.verdi", "Ciao.Marco1"))


def test_rf41_sessioni_chiuse_dopo_la_reimpostazione(browser, other_browser, data):
    other_browser.login("luca.neri")
    browser.login("admin")
    browser.post(f"/contributori/{data.user('luca.neri')}/password", {"password": "Nuova.Luca1", "azione": "conferma"})
    assert "luca.neri · contributore" not in other_browser.text("/")


def test_contributori_solo_amministratore(browser):
    browser.login("giulia.bianchi")
    assert browser.get("/contributori").status_code == 403
    assert browser.get("/contributori/nuovo").status_code == 403
