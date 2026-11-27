"""Requests of the contributors (section 2.5, RF-29..RF-35).

A request keeps the data of the operation as JSON: all the data for an addition, only the
changed data for an edit. The operation is checked again and done when it is approved."""
import json
from datetime import datetime

from clid import books, clock, entities, tags
from clid.text import format_date

OPERATION_WORDS = {"add": "Aggiunta", "edit": "Modifica", "delete": "Eliminazione"}
ENTITY_WORDS = {"book": "di un libro", "person": "di una persona", "publisher": "di un editore",
                "donor": "di un donatore", "location": "di una locazione", "tag": "di un tag"}
_SUBJECTS = {"book": "il libro", "person": "la persona", "publisher": "l'editore",
             "donor": "il donatore", "location": "la locazione", "tag": "il tag"}
_VERBS = {"add": "inserire", "edit": "modificare", "delete": "eliminare"}
_PARTICIPLES = {"add": "inserito", "edit": "modificato", "delete": "eliminato"}
_BUTTONS = {"add": "Chiedi l'inserimento", "edit": "Chiedi la modifica", "delete": "Chiedi l'eliminazione"}
_FEMININE = {"person", "location"}  # «la persona … sarà inserita», «la locazione … sarà inserita»


class RequestError(Exception):
    """The request cannot be approved: its data are not correct any more."""

    def __init__(self, reasons):
        super().__init__(" ".join(reasons))
        self.reasons = reasons


# --- Words of the messages ------------------------------------------------------------------

def _participle(operation, entity):
    word = "aggiunto" if (entity, operation) == ("tag", "add") else _PARTICIPLES[operation]
    return word[:-1] + "a" if entity in _FEMININE else word


def _subject(entity, name):
    return f"{_SUBJECTS[entity]} «{name}»"


def confirm_question(operation, entity, name, detail=""):
    """Question asked before a request is registered (RF-13..RF-28, RT-01)."""
    verb = "aggiungere" if (entity, operation) == ("tag", "add") else _VERBS[operation]
    subject = _SUBJECTS[entity]
    return (f"Vuoi chiedere di {verb} {subject} «{name}»{detail}? {subject[0].upper()}{subject[1:]} sarà "
            f"{_participle(operation, entity)} quando l'amministratore approverà la richiesta.")


def confirm_button(operation, entity):
    return "Chiedi l'aggiunta" if (entity, operation) == ("tag", "add") else _BUTTONS[operation]


def registered_message(operation, entity, name):
    return (f"Richiesta registrata: {_subject(entity, name)} sarà {_participle(operation, entity)} "
            "quando l'amministratore approverà la richiesta.")


def title(request):
    """"Aggiunta di un libro: Python Crash Course"."""
    return f"{OPERATION_WORDS[request['operation']]} {ENTITY_WORDS[request['entity']]}: {request['name']}"


def approve_question(request):
    operation, entity = request["operation"], request["entity"]
    done = f"{_SUBJECTS[entity][0].upper()}{_SUBJECTS[entity][1:]} sarà {_participle(operation, entity)}"
    if entity == "book" and operation != "edit":
        done += " nel catalogo" if operation == "add" else " dal catalogo"
    return (f"Vuoi approvare la richiesta di {request['username']} «{title(request)}»? {done} e "
            f"{request['username']} vedrà l'esito in «Le mie richieste».")


def reject_question(request):
    return (f"Vuoi rifiutare la richiesta di {request['username']} «{title(request)}»? {request['username']} vedrà "
            "l'esito e il messaggio in «Le mie richieste».")


# --- Reading --------------------------------------------------------------------------------

_SELECT = "SELECT r.*, u.username FROM requests r JOIN users u ON u.id = r.user_id"


def get(db, request_id):
    return db.execute(f"{_SELECT} WHERE r.id = ?", (request_id,)).fetchone()


def pending(db, user_id=None):
    """Pending requests, oldest first (all of them, or those of one contributor)."""
    if user_id is None:
        return db.execute(f"{_SELECT} WHERE r.status = 'pending' ORDER BY r.created_at, r.id").fetchall()
    return db.execute(f"{_SELECT} WHERE r.status = 'pending' AND r.user_id = ? ORDER BY r.created_at, r.id",
                      (user_id,)).fetchall()


def concluded(db, user_id):
    """Approved or rejected requests of a contributor, most recent first."""
    return db.execute(f"{_SELECT} WHERE r.status <> 'pending' AND r.user_id = ? "
                      "ORDER BY r.concluded_at DESC, r.id DESC", (user_id,)).fetchall()


def pending_by_contributor(db):
    """[(username, number of pending requests)] for the filter of the administrator."""
    return db.execute("SELECT u.username, COUNT(*) AS count FROM requests r JOIN users u ON u.id = r.user_id "
                      "WHERE r.status = 'pending' GROUP BY u.id ORDER BY u.username COLLATE NOCASE").fetchall()


# --- Changes ---------------------------------------------------------------------------------

def create(db, user_id, operation, entity, target_id, name, data):
    db.execute("INSERT INTO requests (user_id, created_at, operation, entity, target_id, name, data) "
               "VALUES (?, ?, ?, ?, ?, ?, ?)",
               (user_id, clock.now().isoformat(), operation, entity, target_id, name, json.dumps(data)))


def withdraw(db, request_id):
    """RF-30 (pending request) and RF-32 (concluded request): the request is removed."""
    db.execute("DELETE FROM requests WHERE id = ?", (request_id,))


def delete_concluded(db, user_id):
    """RF-32: all the concluded requests of a contributor are removed at once; returns how many."""
    return db.execute("DELETE FROM requests WHERE status <> 'pending' AND user_id = ?", (user_id,)).rowcount


def delete_old_concluded(db):
    """RF-32: a concluded request is deleted one month after it was concluded (clock.one_month_after). Done when
    the application starts and when a contributor opens the outcomes of their requests."""
    now = clock.now()
    old = [(row["id"],) for row in db.execute(
        "SELECT id, concluded_at FROM requests WHERE status <> 'pending' AND concluded_at IS NOT NULL").fetchall()
        if clock.one_month_after(datetime.fromisoformat(row["concluded_at"])) <= now]
    db.executemany("DELETE FROM requests WHERE id = ?", old)


def reject(db, request_id, message):
    db.execute("UPDATE requests SET status = 'rejected', concluded_at = ?, message = ? WHERE id = ?",
               (clock.now().isoformat(), message or None, request_id))


def approve(db, request):
    """Do the operation and mark the request as approved; RequestError if the data are not correct."""
    _execute(db, request)
    db.execute("UPDATE requests SET status = 'approved', concluded_at = ?, message = NULL WHERE id = ?",
               (clock.now().isoformat(), request["id"]))
    operation, entity = request["operation"], request["entity"]
    done = f"{_subject(entity, request['name'])} è stat{'a' if entity in _FEMININE else 'o'} " \
           f"{_participle(operation, entity)}"
    if entity == "book" and operation != "edit":
        done += " nel catalogo" if operation == "add" else " dal catalogo"
    return f"Richiesta approvata: {done}. {request['username']} vedrà l'esito in «Le mie richieste»."


def _check(errors):
    if errors:
        raise RequestError(list(errors.values()))


def _execute(db, request):
    operation, entity, target = request["operation"], request["entity"], request["target_id"]
    data = json.loads(request["data"])
    if entity == "book":
        _execute_book(db, operation, target, data)
    elif entity == "person":
        _execute_person(db, operation, target, data)
    elif entity == "tag":
        data, errors = tags.validate_new(db, data)
        _check(errors)
        tags.insert(db, data)
    else:
        _execute_named(db, entity, operation, target, data)


def _book_to_save(db, operation, book_id, data):
    """The data of the book that approving an insertion or a change would save, with their errors."""
    if operation == "add":
        if "code" not in data:  # asked before codes existed: the first free code
            data = {**data, "code": books.suggested_code(db)}
        return books.validate(db, data)
    return books.validate(db, {**books.load_data(db, book_id), **data}, book_id)


def duplicate_warning(db, request):
    """RF-34 with section 2.2: before approving the insertion or the change of a book that is now a possible
    duplicate of another book (for example with the same ISBN), the warning that asks whether to go on; None if
    there is nothing to say (also if the data are not correct: the approval then explains why)."""
    if request["entity"] != "book" or request["operation"] not in ("add", "edit"):
        return None
    book_id = request["target_id"] if request["operation"] == "edit" else None
    if book_id is not None and books.load_data(db, book_id) is None:
        return None
    data, errors = _book_to_save(db, request["operation"], book_id, json.loads(request["data"]))
    duplicates = [] if errors else books.possible_duplicates(db, data, book_id)
    return books.duplicate_message(db, duplicates, "l'approvazione") if duplicates else None


def _execute_book(db, operation, book_id, data):
    if operation == "add":
        clean, errors = _book_to_save(db, operation, None, data)
        _check(errors)
        books.insert(db, clean)
        return
    current = books.load_data(db, book_id)
    if current is None:
        raise RequestError(["Il libro non esiste più."])
    if operation == "edit":
        clean, errors = _book_to_save(db, operation, book_id, data)
        _check(errors)
        books.update(db, book_id, clean)
    else:
        problem = books.delete_error(db, book_id)
        if problem:
            raise RequestError([problem])
        books.delete(db, book_id)


def _execute_person(db, operation, person_id, data):
    if operation == "add":
        clean, errors = entities.validate_person(db, data)
        _check(errors)
        entities.insert_person(db, clean)
        return
    person = entities.get_person(db, person_id)
    if person is None:
        raise RequestError(["La persona non esiste più."])
    if operation == "edit":
        clean, errors = entities.validate_person(db, {**entities.person_data(person), **data},
                                                       person_id)
        _check(errors)
        entities.update_person(db, person_id, clean)
    else:
        problem = entities.person_delete_error(db, person)
        if problem:
            raise RequestError([problem])
        entities.delete_person(db, person_id)


def _execute_named(db, kind, operation, item_id, data):
    if operation == "add":
        clean, errors = entities.validate_named(db, kind, data)
        _check(errors)
        entities.insert_named(db, kind, clean)
        return
    item = entities.get_named(db, kind, item_id)
    if item is None:
        raise RequestError(["Il dato non esiste più."])
    if operation == "edit":
        problem = entities.named_edit_error(item)
        if problem:
            raise RequestError([problem])
        clean, errors = entities.validate_named(db, kind, data, item_id)
        _check(errors)
        entities.update_named(db, kind, item_id, clean)
    else:
        problem = entities.named_delete_error(db, kind, item)
        if problem:
            raise RequestError([problem])
        entities.delete_named(db, kind, item_id)


# --- Showing a request ------------------------------------------------------------------------

_PERSON_LABELS = {"last_name": "Cognome", "first_name": "Nome", "birth_date": "Data di nascita"}


def _person_value(key, value):
    if not value:
        return "—"
    return format_date(value) if key == "birth_date" else value


def view(db, request):
    """What a page shows of a request: kind, name, date, outcome and data (before and after for an edit)."""
    data = json.loads(request["data"])
    operation, entity, target = request["operation"], request["entity"], request["target_id"]
    shown = {"id": request["id"], "operation": operation, "word": OPERATION_WORDS[operation],
             "entity_words": ENTITY_WORDS[entity], "name": request["name"], "username": request["username"],
             "created_at": request["created_at"], "status": request["status"],
             "concluded_at": request["concluded_at"], "message": request["message"], "title": title(request),
             "fields": [], "changes": [], "note": None}
    if request["status"] != "pending":
        return shown  # concluded requests show only kind, name and outcome
    if entity == "book":
        current = books.load_data(db, target) if target else None
        if operation == "add":
            # data.get: a request made before a datum existed (the year of writing) does not have it
            shown["fields"] = [(label, books.describe(db, key, data.get(key))) for key, label in books.FIELDS[1:]]
        elif current is None:
            shown["note"] = "Il libro non esiste più."
        elif operation == "edit":
            shown["changes"] = [(books.LABELS[key], books.describe(db, key, current[key]), books.describe(db, key, value))
                                for key, value in data.items()]
            shown["note"] = "Gli altri dati del libro non cambiano."
        else:
            shown["fields"] = [(label, books.describe(db, key, current[key])) for key, label in books.FIELDS[1:]]
    elif entity == "person":
        current = entities.get_person(db, target) if target else None
        labels = _PERSON_LABELS
        if operation == "add":
            shown["fields"] = [(label, _person_value(key, data.get(key))) for key, label in labels.items()]
        elif current is None:
            shown["note"] = "La persona non esiste più."
        elif operation == "edit":
            shown["changes"] = [(labels[key], _person_value(key, current[key]), _person_value(key, value))
                                for key, value in data.items() if key in labels]
            shown["note"] = "Gli altri dati della persona non cambiano."
        else:
            shown["fields"] = [(label, _person_value(key, current[key])) for key, label in labels.items()]
    elif entity == "tag":
        parents = [tags.get_tag(db, tag_id) for tag_id in data["parents"]]
        names = ", ".join(p["name"] if p else "(tag non più presente)" for p in parents) or "nessuno"
        shown["fields"] = [("Nome", data["name"]), ("Tipo", data["kind"]), ("Super-tag", names)]
    else:
        current = entities.get_named(db, entity, target) if target else None
        if operation == "add":
            shown["fields"] = [("Nome", data["name"])]
        elif current is None:
            shown["note"] = "Il dato non esiste più."
        elif operation == "edit":
            shown["changes"] = [("Nome", current["name"], data["name"])]
        else:
            shown["fields"] = [("Nome", current["name"])]
    return shown
