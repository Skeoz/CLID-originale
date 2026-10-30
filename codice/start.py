"""Start CLID on this computer and open it in the browser.

Run it from the folder codice:   python start.py      (stop it with Ctrl+C)
"""
import sys
import threading
import webbrowser

from waitress import serve

from clid import INSTANCE_DIR, create_app

ADDRESS = "127.0.0.1"
PORT = 5000


def main():
    if not (INSTANCE_DIR / "clid.sqlite3").exists():
        print("Il database non esiste ancora: prima esegui  python initialize.py")
        return 1
    url = f"http://{ADDRESS}:{PORT}"
    print(f"CLID è avviata: aprila nel browser all'indirizzo {url}")
    print("Per fermarla premi Ctrl+C in questa finestra.")
    threading.Timer(1.5, lambda: webbrowser.open(url)).start()
    serve(create_app(), host=ADDRESS, port=PORT, threads=8)
    return 0


if __name__ == "__main__":
    sys.exit(main())
