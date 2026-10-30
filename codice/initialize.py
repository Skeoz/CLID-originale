"""Installation of CLID: creates the database with the administrator account (and, if wanted, sample data).

Run it once from the folder codice:   python initialize.py
"""
import getpass
import sys
from datetime import datetime

from clid import INSTANCE_DIR, db, rules, sample_data

DATABASE = INSTANCE_DIR / "clid.sqlite3"


def ask_admin_password():
    print(f"L'account dell'amministratore ha username «{db.ADMIN_USERNAME}». Scegli la sua password.")
    print("(Mentre scrivi la password non compare niente: è normale.)")
    while True:
        password = getpass.getpass("Password dell'amministratore: ")
        problem = rules.password_error(password)
        if problem:
            print(problem)
            continue
        if getpass.getpass("Ripeti la password: ") != password:
            print("Le due password non coincidono: riprova.")
            continue
        return password


def keep_old_database():
    """The old database is not deleted: it is renamed with the date, so it can be recovered."""
    print(f"\nIl database esiste già: {DATABASE}")
    answer = input("Vuoi crearne uno nuovo? Quello attuale sarà spostato in un file di copia. Scrivi SI per "
                   "continuare, oppure premi Invio per uscire: ")
    if answer.strip().upper() != "SI":
        print("Nessuna modifica.")
        return False
    backup = DATABASE.with_name(f"clid-copia-{datetime.now():%Y%m%d-%H%M%S}.sqlite3")
    try:
        DATABASE.rename(backup)
    except PermissionError:
        print("Il database è in uso: chiudi prima l'applicazione (Ctrl+C nella finestra dove è avviata) e riprova.")
        return False
    print(f"Il database di prima è stato copiato in: {backup}")
    return True


def main():
    print("CLID — inizializzazione\n")
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    if DATABASE.exists() and not keep_old_database():
        return 1
    password = ask_admin_password()
    with_samples = input("Vuoi caricare i dati di esempio (libri, contributori, richieste)? (s/n): ")
    db.create_database(DATABASE, password)
    if with_samples.strip().lower().startswith("s"):
        connection = db.connect(DATABASE)
        try:
            sample_data.load(connection)
        finally:
            connection.close()
        print(f"Dati di esempio caricati. I contributori di esempio hanno la password «{sample_data.SAMPLE_PASSWORD}».")
    print("\nFatto. Ora avvia l'applicazione con:  python start.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
