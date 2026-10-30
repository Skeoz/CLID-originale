"""Acceptance tests RF-01 (login) and RF-40 (own password)."""
from helpers import page_text


def test_rf01_1_login_contributore(browser):
    page = page_text(browser.login("giulia.bianchi"))
    assert "Accesso effettuato come giulia.bianchi (contributore)." in page
    for item in ("Ricerca per condizioni", "+ Inserisci libro", "Gestione Dati", "Le mie richieste",
                 "giulia.bianchi · contributore", "Il mio account", "Esci"):
        assert item in page


def test_rf01_2_login_amministratore(browser):
    page = page_text(browser.login("admin"))
    assert "Accesso effettuato come admin (amministratore)." in page
    for item in ("Ricerca per condizioni", "Tag", "Richieste in attesa", "Importa da Excel", "Contributori"):
        assert item in page
    assert "+ Inserisci libro" not in page


def test_rf01_3_password_sbagliata(browser):
    page = page_text(browser.login("giulia.bianchi", "sbagliata"))
    assert "Username o password sbagliati." in page
    assert "Le mie richieste" not in page


def test_rf01_4_contributore_disattivato(browser):
    page = page_text(browser.login("marco.verdi"))
    assert "Il tuo account è disattivato. Contatta l'amministratore." in page
    assert "Le mie richieste" not in page
    page = page_text(browser.login("marco.verdi", "Sbagliata.1"))
    assert "Username o password sbagliati." in page
    assert "disattivato" not in page


def test_rf01_5_uscita(browser):
    browser.login("giulia.bianchi")
    page = page_text(browser.logout())
    assert "Sei uscito dall'applicazione." in page
    assert "Accedi" in page
    assert "giulia.bianchi" not in page


def test_rf01_username_senza_maiuscole_e_minuscole(browser):
    assert "Accesso effettuato come giulia.bianchi" in page_text(browser.login("Giulia.Bianchi", "Prova.2026"))


def test_rf40_1_cambia_password(browser):
    browser.login("giulia.bianchi")
    form = {"current": "Prova.2026", "new": "Nuova.Password1", "repeat": "Nuova.Password1"}
    page = page_text(browser.post("/account", form))
    assert "Vuoi cambiare la tua password?" in page
    page = page_text(browser.post("/account", {**form, "azione": "conferma"}))
    assert "Password cambiata." in page
    browser.logout()
    assert "Username o password sbagliati." in page_text(browser.login("giulia.bianchi", "Prova.2026"))
    assert "Accesso effettuato" in page_text(browser.login("giulia.bianchi", "Nuova.Password1"))


def test_rf40_2_password_non_accettate(browser):
    browser.login("giulia.bianchi")
    page = page_text(browser.post("/account", {"current": "Prova.2026", "new": "Prova.2026", "repeat": "Prova.2026",
                                               "azione": "conferma"}))
    assert "La nuova password deve essere diversa da quella attuale." in page
    page = page_text(browser.post("/account", {"current": "Prova.2026", "new": "semplice", "repeat": "semplice",
                                               "azione": "conferma"}))
    assert "La password deve avere almeno 8 caratteri" in page
    page = page_text(browser.post("/account", {"current": "Sbagliata.9", "new": "Nuova.Password1",
                                               "repeat": "Nuova.Password1", "azione": "conferma"}))
    assert "La password attuale non è corretta." in page
    page = page_text(browser.post("/account", {"current": "Prova.2026", "new": "Nuova.Password1",
                                               "repeat": "Nuova.Password2", "azione": "conferma"}))
    assert "Le due password nuove non coincidono." in page
    assert "Password cambiata." not in page
    browser.logout()
    assert "Accesso effettuato" in page_text(browser.login("giulia.bianchi", "Prova.2026"))


def test_rf40_amministratore_cambia_password(browser):
    browser.login("admin")
    form = {"current": "Admin.Pass1", "new": "Admin.Nuova2", "repeat": "Admin.Nuova2", "azione": "conferma"}
    assert "Password cambiata." in page_text(browser.post("/account", form))
    browser.logout()
    assert "Accesso effettuato come admin" in page_text(browser.login("admin", "Admin.Nuova2"))
