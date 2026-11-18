"""The catalogue for everyone: books with their data, featured book (RF-02), searches (RF-06..RF-08),
order (RF-10)."""
import random

from clid import books as book_rules, entities, rules
from clid.text import clean_line, int_list, sort_key, to_int


def load_books(db, book_id=None):
    """Books with all their data, ready to be searched and shown (all of them, or only one)."""
    where = "WHERE b.id = ?" if book_id is not None else ""
    params = (book_id,) if book_id is not None else ()
    rows = db.execute(f"""
        SELECT b.*, p.name AS publisher_name, l.name AS location_name, d.name AS donor_name,
               o.title AS original_title, o.code AS original_code
        FROM books b
        JOIN publishers p ON p.id = b.publisher_id
        JOIN locations l ON l.id = b.location_id
        LEFT JOIN donors d ON d.id = b.donor_id
        LEFT JOIN books o ON o.id = b.original_id {where}""", params).fetchall()
    books = {row["id"]: dict(row, authors=[], curators=[], translators=[], tags=[], periods=[]) for row in rows}
    book_filter = "WHERE x.book_id = ?" if book_id is not None else ""
    for key, table in entities.ROLES.items():  # authors, curators and translators: professionals
        order = "x.position" if key == "authors" else "x.book_id"
        for row in db.execute(f"SELECT x.book_id, p.* FROM {table} x JOIN professionals p ON p.id = x.professional_id "
                              f"{book_filter} ORDER BY x.book_id, {order}", params):
            books[row["book_id"]][key].append(dict(row))
    for row in db.execute(f"SELECT x.book_id, t.id, t.name, t.kind FROM book_tags x JOIN tags t ON t.id = x.tag_id "
                          f"{book_filter}", params):
        books[row["book_id"]]["tags"].append(dict(row))
    for row in db.execute(f"SELECT x.book_id, x.first_year, x.last_year FROM book_periods x {book_filter} "
                          f"ORDER BY x.first_year", params):
        books[row["book_id"]]["periods"].append((row["first_year"], row["last_year"]))
    for book in books.values():
        book["tags"].sort(key=lambda tag: (tag["kind"] != "argomento", sort_key(tag["name"])))
        for key in ("curators", "translators"):  # they have no order: alphabetical order
            book[key].sort(key=entities.professional_order)
        # «Traduzione di» shows the code and the title of the original book (RF-12)
        book["original_label"] = (book_rules.book_label(book["original_code"], book["original_title"])
                                  if book["original_id"] else None)
    return list(books.values())


def get_book(db, book_id):
    found = load_books(db, book_id)
    return found[0] if found else None


def stats(db):
    count = lambda sql: db.execute(sql).fetchone()[0]  # noqa: E731
    return {"total": count("SELECT COUNT(*) FROM books"),
            "print": count("SELECT COUNT(*) FROM books WHERE format = 'stampa'"),
            "digital": count("SELECT COUNT(*) FROM books WHERE format = 'digitale'"),
            "topics": count("SELECT COUNT(*) FROM tags WHERE kind = 'argomento'"),
            "levels": count("SELECT COUNT(*) FROM tags WHERE kind = 'tipo di istruzione'")}


def featured_candidates(db):
    """The books among which the featured book is chosen, each with why it is there: the books with the
    oldest year, those with the highest edition and those used for the most academic years."""
    books = db.execute("SELECT id, year, edition FROM books").fetchall()
    years_used = {row["book_id"]: row["years"] for row in db.execute(
        "SELECT book_id, SUM(last_year - first_year + 1) AS years FROM book_periods GROUP BY book_id")}
    candidates = {}

    def add(chosen, one, many):
        for book in chosen:
            candidates.setdefault(book["id"], []).append(one if len(chosen) == 1 else many)

    if books:
        oldest = min(book["year"] for book in books)
        add([b for b in books if b["year"] == oldest], f"Il libro più vecchio della collezione ({oldest})",
            f"Tra i libri più vecchi della collezione ({oldest})")
        highest = max(book["edition"] for book in books)
        add([b for b in books if b["edition"] == highest], f"Il libro con l'edizione più alta ({highest}ª)",
            f"Tra i libri con l'edizione più alta ({highest}ª)")
    most = max(years_used.values(), default=0)
    if most:  # books never used do not count
        add([b for b in books if years_used.get(b["id"]) == most],
            f"Il libro usato per più anni accademici ({most})",
            f"Tra i libri usati per più anni accademici ({most})")
    return candidates


def featured_book(db):
    """RF-02: a book chosen at random, at every visit, among the candidates: (book, reasons) or (None, [])."""
    candidates = featured_candidates(db)
    if not candidates:
        return None, []
    book_id = random.choice(sorted(candidates))
    return get_book(db, book_id), candidates[book_id]


# --- Searches ---------------------------------------------------------------------------

TEXT_CONDITIONS = {"codice": "code", "titolo": "title", "isbn": "isbn", "note": "notes"}
# Authors, curators, translators: the book has all those chosen. {name in the address: data of the book}
LIST_CONDITIONS = {"autore": "authors", "curatore": "curators", "traduttore": "translators"}
CHOICE_CONDITIONS = {"editore": "publisher_id", "donatore": "donor_id", "locazione": "location_id",
                     "traduzione": "original_id"}
NUMBER_CONDITIONS = {"edizione": "edition", "anno": "year", "anno_scrittura": "written_year"}
OPERATORS = ["uguale", "maggiore", "minore", "tra"]
SORT_ORDERS = {
    "titolo": lambda book: sort_key(book["title"]),
    "autori": lambda book: sort_key(book["authors"][0]["last_name"]) if book["authors"] else "",
    "anno": lambda book: book["year"],
    "editore": lambda book: sort_key(book["publisher_name"]),
}


def parse_search(args):
    """The search written in the address of the page: (search, errors of the conditions)."""
    errors = {}
    conditions = {}
    for name in TEXT_CONDITIONS:
        text = clean_line(args.get(name))
        if text:
            conditions[name] = text
    for name in LIST_CONDITIONS:
        chosen = int_list(args.getlist(name))
        if chosen:
            conditions[name] = chosen
    for name in CHOICE_CONDITIONS:
        item_id = to_int(args.get(name))
        if item_id is not None:
            conditions[name] = item_id
    for name in NUMBER_CONDITIONS:
        condition, error = _number_condition(args.get(f"{name}_op", ""), args.get(name, ""), args.get(f"{name}_a", ""))
        if error:
            errors[name] = error
        elif condition:
            conditions[name] = condition
    for name, choices in (("formato", rules.FORMATS), ("lingua", rules.LANGUAGES)):
        if args.get(name) in choices:
            conditions[name] = args.get(name)
    academic_year = to_int(args.get("anno_accademico"))
    if academic_year is not None:
        conditions["anno_accademico"] = academic_year
    text = clean_line(args.get("q")) if "q" in args else None
    search = {"text": text, "required": int_list(args.getlist("richiesto")),
              "forbidden": int_list(args.getlist("vietato")), "conditions": conditions}
    search["forbidden"] = [tag for tag in search["forbidden"] if tag not in search["required"]]
    return search, errors


def _number_condition(operator, first, second):
    """(operator, value, second value) for edition, year and year of writing, or an error message."""
    first, second = first.strip(), second.strip()
    if not operator:
        if first or second:
            return None, "Scegli «uguale a», «maggiore di», «minore di» o «compreso tra»."
        return None, None
    if operator not in OPERATORS:
        return None, "Condizione non valida."
    values = [to_int(first), to_int(second)] if operator == "tra" else [to_int(first)]
    if any(value is None or value < 0 for value in values):
        if operator == "tra":
            return None, "Scrivi entrambi i valori dell'intervallo, con numeri interi non negativi."
        return None, "Scrivi un numero intero non negativo."
    if operator == "tra" and values[0] > values[1]:
        return None, "Il primo valore non può essere maggiore del secondo."
    return (operator, *values), None


def _contains(value, text):
    return value is not None and text.casefold() in str(value).casefold()


def _isbn_contains(isbn, text):
    """The ISBN contains the text, also if the text is written with or without hyphens."""
    if not isbn:
        return False
    digits = text.replace("-", "").replace(" ", "")
    return _contains(isbn, text) or (digits != "" and digits.upper() in rules.isbn_digits(isbn))


def matches_text(book, text):
    """RF-06: code, title, name or surname of an author, a curator or a translator (also the whole name, for
    example "marco gallo"), edition, year, year of writing, location, publisher, ISBN, original title, donor, notes."""
    fields = [book["code"], book["title"], book["edition"], book["year"], book["written_year"],
              book["location_name"], book["publisher_name"], book["original_title"], book["donor_name"], book["notes"]]
    for person in book["authors"] + book["curators"] + book["translators"]:
        fields += [person["first_name"], person["last_name"], entities.professional_full_name(person)]
    return any(_contains(field, text) for field in fields) or _isbn_contains(book["isbn"], text)


def _compare(value, condition):
    """A missing value (a book without the year of writing) satisfies no condition."""
    if value is None:
        return False
    operator, *limits = condition
    if operator == "uguale":
        return value == limits[0]
    if operator == "maggiore":
        return value > limits[0]
    if operator == "minore":
        return value < limits[0]
    return limits[0] <= value <= limits[1]


def matches_conditions(book, conditions):
    """RF-08: the book satisfies all the conditions."""
    for name, value in conditions.items():
        if name == "isbn":
            ok = _isbn_contains(book["isbn"], value)
        elif name in TEXT_CONDITIONS:
            ok = _contains(book[TEXT_CONDITIONS[name]], value)
        elif name in LIST_CONDITIONS:
            ok = set(value) <= {item["id"] for item in book[LIST_CONDITIONS[name]]}
        elif name in CHOICE_CONDITIONS:
            ok = book[CHOICE_CONDITIONS[name]] == value
        elif name in NUMBER_CONDITIONS:
            ok = _compare(book[NUMBER_CONDITIONS[name]], value)
        elif name == "formato":
            ok = book["format"] == value
        elif name == "lingua":
            ok = book["language"] == value
        else:  # anno_accademico
            ok = any(first <= value <= last for first, last in book["periods"])
        if not ok:
            return False
    return True


def search_books(books, search, hierarchy):
    """The selected books: those found by the search (all the books if the search is empty)."""
    found = books
    if search["text"]:
        found = [book for book in found if matches_text(book, search["text"])]
    if search["required"] or search["forbidden"]:
        required = [hierarchy.covered(tag) for tag in search["required"]]
        forbidden = [hierarchy.covered(tag) for tag in search["forbidden"]]

        def falls_within(book):
            tags = {tag["id"] for tag in book["tags"]}
            return all(tags & covered for covered in required) and not any(tags & covered for covered in forbidden)
        found = [book for book in found if falls_within(book)]
    if search["conditions"]:
        found = [book for book in found if matches_conditions(book, search["conditions"])]
    return found


def sort_books(books, order, descending):
    """Ascending or descending order; books with the same value stay in alphabetical order of title."""
    books.sort(key=lambda book: (sort_key(book["title"]), book["id"]))
    books.sort(key=SORT_ORDERS[order], reverse=descending)


# RF-11, RF-12: who exports chooses the order of the list or the order of the codes.
EXPORT_ORDERS = {"lista": "nell'ordine della lista", "codice": "in ordine di codice"}
_ORDER_NAMES = {"titolo": "titolo", "autori": "autore(i)", "anno": "anno di pubblicazione", "editore": "editore"}


def sort_by_code(books):
    """A001, A002, ..., B001...: the codes have all the same form, so their alphabetical order is right."""
    books.sort(key=lambda book: (book["code"] is None, book["code"] or ""))


def order_description(export_order, order, descending):
    """The order of the exported books, as the PDF says it: "in ordine di codice", "in ordine di titolo"..."""
    if export_order == "codice":
        return EXPORT_ORDERS["codice"]
    return f"in ordine di {_ORDER_NAMES[order]}" + (", decrescente" if descending else "")


def describe_search(db, search, hierarchy):
    """Summary of the search, shown above the selected books."""
    summary = {"text": search["text"], "tags": [], "conditions": []}
    for tag_id, sign in [(t, "+") for t in search["required"]] + [(t, "−") for t in search["forbidden"]]:
        if tag_id in hierarchy.tags:
            summary["tags"].append({"sign": sign, "name": hierarchy.tags[tag_id]["name"]})
    conditions = search["conditions"]
    lines = summary["conditions"]
    if "codice" in conditions:
        lines.append(("Il codice contiene", f"«{conditions['codice']}»"))
    if "titolo" in conditions:
        lines.append(("Il titolo contiene", f"«{conditions['titolo']}»"))
    if "isbn" in conditions:
        lines.append(("L'ISBN contiene", f"«{conditions['isbn']}»"))
    if "note" in conditions:
        lines.append(("Le note contengono", f"«{conditions['note']}»"))
    for name, label in (("autore", "Autore(i) comprende"), ("curatore", "Curatore(i) comprende"),
                        ("traduttore", "Traduttore(i) comprende")):
        if name in conditions:
            names = [entities.professional_label(person) if person else "(professionista non presente)"
                     for person in (entities.get_professional(db, item) for item in conditions[name])]
            lines.append((label, "; ".join(names)))
    for name, kind, label in (("editore", "publisher", "L'editore è"), ("donatore", "donor", "Il donatore è"),
                              ("locazione", "location", "La locazione è")):
        if name in conditions:
            row = entities.get_named(db, kind, conditions[name])
            lines.append((label, row["name"] if row else "(non presente)"))
    if "traduzione" in conditions:
        row = db.execute("SELECT code, title FROM books WHERE id = ?", (conditions["traduzione"],)).fetchone()
        lines.append(("È la traduzione di",
                      f"«{book_rules.book_label(row['code'], row['title'])}»" if row else "(libro non presente)"))
    for name, label, between in (("edizione", "L'edizione è", "compresa tra"),
                                 ("anno", "L'anno di pubblicazione è", "compreso tra"),
                                 ("anno_scrittura", "L'anno di scrittura è", "compreso tra")):
        if name in conditions:
            operator, *limits = conditions[name]
            words = {"uguale": "uguale a", "maggiore": "maggiore di", "minore": "minore di", "tra": between}
            value = f"{words[operator]} {limits[0]}" + (f" e {limits[1]}" if operator == "tra" else "")
            lines.append((label, value))
    if "formato" in conditions:
        lines.append(("Il formato è", conditions["formato"]))
    if "lingua" in conditions:
        lines.append(("La lingua è", conditions["lingua"]))
    if "anno_accademico" in conditions:
        lines.append(("Gli anni accademici di utilizzo comprendono",
                      rules.academic_year_label(conditions["anno_accademico"])))
    return summary
