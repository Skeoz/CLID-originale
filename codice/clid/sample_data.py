"""Sample data, the same as in the mockups: to try the application and for the automated tests."""
import json
import secrets
from datetime import date, datetime, timedelta

from openpyxl import Workbook

from clid import books, clock, users
from clid.db import transaction
from clid.exporting import COLUMNS

SAMPLE_PASSWORD = "Prova.2026"
CONTRIBUTORS = [("giulia.bianchi", True), ("luca.neri", True), ("sara.gialli", True), ("marco.verdi", False)]

PEOPLE = [  # surname, name, birth date: the authors, then the curators and translators
    ("Knuth", "Donald E.", "1938-01-10"), ("Kernighan", "Brian W.", None), ("Ritchie", "Dennis M.", None),
    ("Pike", "Rob", None), ("Cormen", "Thomas H.", None), ("Leiserson", "Charles E.", None),
    ("Rivest", "Ronald L.", None), ("Stein", "Clifford", None), ("Crockford", "Douglas", None),
    ("Abelson", "Harold", None), ("Sussman", "Gerald Jay", None), ("Downey", "Allen B.", None),
    ("Matthes", "Eric", None), ("Atzeni", "Paolo", None), ("Ceri", "Stefano", None),
    ("Paraboschi", "Stefano", None), ("Torlone", "Riccardo", None), ("Tanenbaum", "Andrew S.", None),
    ("Wetherall", "David J.", None), ("Patterson", "David A.", None), ("Hennessy", "John L.", None),
    ("Deitel", "Paul", None), ("Deitel", "Harvey", None), ("Bianchi", "Anna", None),
    ("Rossi", "Mario", "1960-03-12"), ("Rossi", "Mario", "1975-07-05"),
    ("Valli", "Giorgio", None), ("Conti", "Paola", None), ("Ferri", "Laura", None), ("Gallo", "Marco", None),
    ("Moretti", "Francesca", None),
]
PUBLISHERS = ["Addison-Wesley", "Prentice Hall", "Pearson", "MIT Press", "O'Reilly Media", "No Starch Press",
              "McGraw Hill", "Morgan Kaufmann", "Apogeo", "Green Tea Press", "Jackson Libri"]
DONORS = ["Biblioteca del DIBRIS", "Prof. Giovanni Verdi", "Mario Rossi"]
LOCATIONS = ["Sala lettura, scaffale A2", "Sala lettura, scaffale A3", "Sala lettura, scaffale B2",
             "Sala lettura, scaffale B3", "Sala riunioni, armadio 2", "Deposito, armadio 1"]
# The special locations ("Non presente al momento", "Archivio digitale") exist from the installation.
SUB_TAGS = [  # name, kind, super-tags (the tags without super-tags exist from the installation)
    ("SQL", "argomento", ["Basi di dati"]),
    ("Algoritmi e strutture dati", "argomento", ["Programmazione"]),
    ("Linguaggi di programmazione", "argomento", ["Programmazione"]),
    ("C", "argomento", ["Linguaggi di programmazione"]),
    ("Java", "argomento", ["Linguaggi di programmazione"]),
    ("Python", "argomento", ["Linguaggi di programmazione"]),
    ("Programmazione web", "argomento", ["Programmazione", "Reti"]),
    ("JavaScript", "argomento", ["Programmazione web"]),
    ("Sicurezza informatica", "argomento", ["Reti"]),
    ("Unix e Linux", "argomento", ["Sistemi operativi"]),
    ("Istituto tecnico", "tipo di istruzione", ["Scuola secondaria di secondo grado"]),
    ("Liceo scientifico", "tipo di istruzione", ["Scuola secondaria di secondo grado"]),
    ("Laurea magistrale", "tipo di istruzione", ["Università"]),
    ("Laurea triennale", "tipo di istruzione", ["Università"]),
]


def _book(title, authors, edition, year, isbn, language, book_format, publisher, location, tags,
          periods=(), donor=None, original=None, notes=None, written_year=None, curators=(), translators=()):
    return locals()


BOOKS = [  # their codes are A001, A002, ... in this order
    _book("The Art of Computer Programming. Volume 1: Fundamental Algorithms", [("Knuth", "Donald E.")], 1, 1968,
          None, "inglese", "stampa", "Addison-Wesley", "Sala lettura, scaffale A3",
          ["Algoritmi e strutture dati", "Università"], donor="Biblioteca del DIBRIS",
          notes="Prima edizione, copia storica."),
    _book("The C Programming Language", [("Kernighan", "Brian W."), ("Ritchie", "Dennis M.")], 2, 1988,
          "978-0-13-110362-7", "inglese", "stampa", "Prentice Hall", "Sala lettura, scaffale A2",
          ["C", "Unix e Linux", "Laurea triennale"], periods=[(2015, 2019)]),
    _book("Il linguaggio C", [("Kernighan", "Brian W."), ("Ritchie", "Dennis M.")], 2, 2004,
          "978-88-7192-200-3", "italiano", "stampa", "Pearson", "Sala lettura, scaffale B2",
          ["C", "Istituto tecnico", "Laurea triennale"], periods=[(2019, 2022), (2024, 2024)],
          original="The C Programming Language", written_year=1988, translators=[("Ferri", "Laura")]),
    _book("Introduction to Algorithms", [("Cormen", "Thomas H."), ("Leiserson", "Charles E."),
                                         ("Rivest", "Ronald L."), ("Stein", "Clifford")], 3, 2009,
          "978-0-262-03384-8", "inglese", "stampa", "MIT Press", "Sala lettura, scaffale A3",
          ["Algoritmi e strutture dati", "Laurea triennale", "Laurea magistrale"], periods=[(2020, 2025)]),
    _book("JavaScript: The Good Parts", [("Crockford", "Douglas")], 1, 2008, "978-0-596-51774-8", "inglese",
          "digitale", "O'Reilly Media", "Archivio digitale", ["JavaScript", "Università"]),
    _book("Structure and Interpretation of Computer Programs", [("Abelson", "Harold"), ("Sussman", "Gerald Jay")],
          2, 1996, "978-0-262-51087-5", "inglese", "stampa", "MIT Press", "Sala lettura, scaffale A3",
          ["Linguaggi di programmazione", "Laurea triennale"], periods=[(2010, 2014)],
          donor="Prof. Giovanni Verdi"),
    _book("The UNIX Programming Environment", [("Kernighan", "Brian W."), ("Pike", "Rob")], 1, 1984,
          "978-0-13-937681-8", "inglese", "stampa", "Prentice Hall", "Sala lettura, scaffale A2",
          ["Unix e Linux", "Laurea triennale"]),
    _book("Think Python", [("Downey", "Allen B.")], 2, 2015, "978-1-4919-3936-9", "inglese", "digitale",
          "O'Reilly Media", "Archivio digitale", ["Python", "Laurea triennale"], periods=[(2021, 2025)]),
    _book("Python Crash Course", [("Matthes", "Eric")], 3, 2023, None, "inglese", "stampa", "No Starch Press",
          "Sala lettura, scaffale A2", ["Python", "Scuola secondaria di secondo grado"],
          notes="Copia senza ISBN sulla copertina."),
    _book("Basi di dati", [("Atzeni", "Paolo"), ("Ceri", "Stefano"), ("Paraboschi", "Stefano"),
                           ("Torlone", "Riccardo")], 5, 2018, "978-88-386-9445-5", "italiano", "stampa",
          "McGraw Hill", "Sala lettura, scaffale B3", ["SQL", "Laurea triennale"], periods=[(2018, 2025)]),
    _book("Modern Operating Systems", [("Tanenbaum", "Andrew S.")], 4, 2014, "978-0-13-359162-0", "inglese",
          "stampa", "Pearson", "Sala lettura, scaffale B3", ["Sistemi operativi", "Laurea triennale"]),
    _book("Computer Organization and Design", [("Patterson", "David A."), ("Hennessy", "John L.")], 5, 2013,
          "978-0-12-407726-3", "inglese", "stampa", "Morgan Kaufmann", "Non presente al momento",
          ["Architettura degli elaboratori", "Laurea triennale"], donor="Biblioteca del DIBRIS",
          notes="In prestito per una tesi."),
    _book("Java. Fondamenti di programmazione", [("Deitel", "Paul"), ("Deitel", "Harvey")], 3, 2011,
          "978-88-503-2988-5", "italiano", "stampa", "Apogeo", "Sala lettura, scaffale B2",
          ["Java", "Istituto tecnico"], periods=[(2022, 2024)], curators=[("Valli", "Giorgio")],
          translators=[("Gallo", "Marco"), ("Ferri", "Laura")]),
    _book("Reti di calcolatori", [("Tanenbaum", "Andrew S."), ("Wetherall", "David J.")], 5, 2011,
          "978-88-7192-640-7", "italiano", "stampa", "Pearson", "Sala lettura, scaffale B3",
          ["Reti", "Laurea triennale"], periods=[(2012, 2016), (2019, 2019)], written_year=2010,
          curators=[("Valli", "Giorgio")], translators=[("Gallo", "Marco")]),
]


def _ids(db, table, column="name"):
    return {row[column]: row["id"] for row in db.execute(f"SELECT id, {column} FROM {table}")}


def load(db):
    """Add the sample data to a database just created (with the administrator and the initial tags)."""
    with transaction(db):
        user_ids = {}
        for username, active in CONTRIBUTORS:
            user_ids[username] = db.execute(
                "INSERT INTO users (username, email, password_hash, role, active, session_token) "
                "VALUES (?, ?, ?, 'contributore', ?, ?)",
                (username, f"{username}@example.it", users.hash_password(SAMPLE_PASSWORD), int(active),
                 secrets.token_hex(16))).lastrowid
        db.executemany("INSERT INTO people (last_name, first_name, birth_date) VALUES (?, ?, ?)",
                       PEOPLE)
        for table, names in (("publishers", PUBLISHERS), ("donors", DONORS), ("locations", LOCATIONS)):
            db.executemany(f"INSERT INTO {table} (name) VALUES (?)", [(name,) for name in names])
        for name, kind, _ in SUB_TAGS:
            db.execute("INSERT INTO tags (name, kind) VALUES (?, ?)", (name, kind))
        tag_ids = _ids(db, "tags")
        for name, _, parents in SUB_TAGS:
            db.executemany("INSERT INTO tag_parents (tag_id, parent_id) VALUES (?, ?)",
                           [(tag_ids[name], tag_ids[parent]) for parent in parents])
        people = {(row["last_name"], row["first_name"]): row["id"] for row in db.execute("SELECT * FROM people")}
        publishers, donors, locations = _ids(db, "publishers"), _ids(db, "donors"), _ids(db, "locations")
        book_ids = {}
        for number, book in enumerate(BOOKS, start=1):
            values = {"code": f"A{number:03d}", "title": book["title"],
                      "authors": [people[name] for name in book["authors"]],
                      "curators": [people[name] for name in book["curators"]],
                      "translators": [people[name] for name in book["translators"]],
                      "edition": book["edition"], "year": book["year"], "written_year": book["written_year"],
                      "isbn": book["isbn"], "language": book["language"], "format": book["book_format"],
                      "publisher": publishers[book["publisher"]], "location": locations[book["location"]],
                      "donor": donors.get(book["donor"]), "original": book_ids.get(book["original"]),
                      "tags": [tag_ids[name] for name in book["tags"]],
                      "periods": [list(period) for period in book["periods"]], "notes": book["notes"]}
            data, errors = books.validate(db, values)
            if errors:
                raise ValueError(f"Sample book not correct: {book['title']}: {errors}")
            book_ids[book["title"]] = books.insert(db, data)
        _requests(db, user_ids, book_ids, tag_ids, publishers, donors, locations)


# The day of the mockups: the dates of the sample requests are those of the mockups if the sample data are loaded on
# this day; on another day they move by the same number of days, so that no concluded request is older than a month
# (RF-32: it would be deleted).
MOCKUP_DAY = date(2026, 10, 27)


def _moved(moment, days):
    return None if moment is None else (datetime.fromisoformat(moment) + timedelta(days=days)).isoformat()


def _requests(db, user_ids, book_ids, tag_ids, publishers, donors, locations):
    days = (clock.today() - MOCKUP_DAY).days
    rows = [  # user, created at, operation, entity, target, name, data, status, concluded at, message
        ("giulia.bianchi", "2026-10-24T16:05:00", "edit", "book", book_ids["Il linguaggio C"], "Il linguaggio C",
         {"location": locations["Sala lettura, scaffale B3"], "periods": [[2019, 2022], [2024, 2025]]},
         "pending", None, None),
        ("luca.neri", "2026-10-25T09:30:00", "add", "tag", None, "Rust",
         {"name": "Rust", "kind": "argomento", "parents": [tag_ids["Linguaggi di programmazione"]]},
         "pending", None, None),
        ("sara.gialli", "2026-10-26T10:12:00", "add", "publisher", None, "Zanichelli", {"name": "Zanichelli"},
         "pending", None, None),
        ("giulia.bianchi", "2026-10-26T11:20:00", "delete", "location", locations["Sala riunioni, armadio 2"],
         "Sala riunioni, armadio 2", {}, "pending", None, None),
        ("giulia.bianchi", "2026-10-21T15:40:00", "add", "publisher", None, "Apogeo", {"name": "Apogeo"},
         "approved", "2026-10-23T09:15:00", None),
        ("giulia.bianchi", "2026-10-19T10:05:00", "edit", "publisher", publishers["McGraw Hill"], "McGraw Hill",
         {"name": "McGraw-Hill"}, "rejected", "2026-10-22T11:30:00",
         "Sui libri del catalogo l'editore è stampato come «McGraw Hill»: lasciamo il nome com'è."),
        ("giulia.bianchi", "2026-10-15T17:30:00", "delete", "donor", donors["Mario Rossi"], "Mario Rossi", {},
         "rejected", "2026-10-16T10:00:00", None),
    ]
    for user, created, operation, entity, target, name, data, status, concluded, message in rows:
        db.execute("INSERT INTO requests (user_id, created_at, operation, entity, target_id, name, data, status, "
                   "concluded_at, message) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                   (user_ids[user], _moved(created, days), operation, entity, target, name, json.dumps(data), status,
                    _moved(concluded, days), message))


# --- Example file for the import (acceptance test RF-36.1) -------------------------------------

IMPORT_EXAMPLE_ROWS = [  # in the order of COLUMNS
    ["B001", "Programmare in Python", "Verdi, Lucia", "Fontana, Carlo", "Ferri, Laura", 1, 2021, 2020, "stampa",
     "italiano", "978-88-04-12345-3", "Hoepli", "Sala lettura, scaffale C1", "Python; Didattica dell'informatica",
     "Liceo scientifico", None, "2022/23-2024/25", "Associazione Amici della Biblioteca",
     "Importato dal foglio di esempio."],
    ["B002", "Libro del futuro", "Rossi, Paolo", None, "Galli, Teresa", 1, 2050, None, "stampa", "italiano", None,
     "Hoepli", "Sala lettura, scaffale A2", "Programmazione", "Università", None, None, None, None],
    ["B003", "Python Crash Course", "Matthes, Eric", None, None, 3, 2023, None, "stampa", "inglese", None,
     "No Starch Press", "Sala lettura, scaffale A2", "Python", "Laurea triennale", None, None, None, "Seconda copia."],
    ["B004", "Il linguaggio C (ristampa)", "Kernighan, Brian W.; Ritchie, Dennis M.", None, None, 2, 2010, None,
     "stampa", "italiano", None, "Pearson", "Sala lettura, scaffale B2", "C", "Istituto tecnico",
     "A002 - The C Programming Language", None, None, None],
    ["B005", "Algoritmi", "Bianchi, Anna", None, None, 1, 2020, None, "digitale", "italiano", None, "Apogeo",
     "Archivio digitale", "Università", None, None, None, None, None],
    ["B006", "Basi di dati: esercizi", "Atzeni, Paolo", None, None, 1, 2019, None, "stampa", "italiano", None,
     "McGraw Hill", "Sala lettura, scaffale B3", "SQL", "Laurea triennale", None, "2019/20", None, None],
    ["B007", "Reti: appunti di laboratorio", "Bianchi, Anna", None, None, 1, 2015, 2017, "stampa", "italiano", None,
     "Apogeo", "Sala lettura, scaffale B3", "Reti", "Laurea triennale", None, None, None, None],
    ["A001", "Sicurezza delle reti", "Bianchi, Anna", None, None, 1, 2022, None, "stampa", "italiano", None, "Apogeo",
     "Sala lettura, scaffale B3", "Sicurezza informatica", "Laurea magistrale", None, None, None, None],
]


def write_import_example(path):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Libri"
    sheet.append(COLUMNS)
    for row in IMPORT_EXAMPLE_ROWS:
        sheet.append(row)
    workbook.save(path)
