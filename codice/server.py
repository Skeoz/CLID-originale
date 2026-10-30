"""Start CLID on a server (for example Railway): no questions, everything comes from the environment variables.

  PORT                 port to listen on (given by the server)
  CLID_ADMIN_PASSWORD  password of the administrator, used only when the database is created
  CLID_DATI_ESEMPIO    "si" to load the sample data when the database is created
  CLID_DATA_DIR        folder of the database and of the secret key (a permanent disk on the server);
                       on Railway the attached volume is used by itself
"""
import os
import sys

from waitress import serve

from clid import INSTANCE_DIR, create_app, db, rules, sample_data


def prepare_database(path, environ):
    """Create the database at the first start (an existing one is never touched). Returns an error or None."""
    if path.exists():
        return None
    password = environ.get("CLID_ADMIN_PASSWORD", "")
    problem = rules.password_error(password)
    if problem:
        return f"La variabile CLID_ADMIN_PASSWORD non va bene. {problem}"
    path.parent.mkdir(parents=True, exist_ok=True)
    db.create_database(path, password)
    if environ.get("CLID_DATI_ESEMPIO", "").strip().lower() in ("si", "sì", "s"):
        connection = db.connect(path)
        try:
            sample_data.load(connection)
        finally:
            connection.close()
    return None


def main():
    problem = prepare_database(INSTANCE_DIR / "clid.sqlite3", os.environ)
    if problem:
        print(problem)
        return 1
    port = int(os.environ.get("PORT", "8080"))
    print(f"CLID è avviata sulla porta {port}.")
    serve(create_app({"BEHIND_PROXY": True}), host="0.0.0.0", port=port, threads=8)
    return 0


if __name__ == "__main__":
    sys.exit(main())
