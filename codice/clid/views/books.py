"""Requests to insert, change and delete books (RF-13..RF-16)."""
from flask import Blueprint, abort, flash, g, jsonify, redirect, render_template, request, url_for

from clid import books, catalog, change_requests, entities, rules, tags
from clid.db import get_db, transaction
from clid.views.helpers import ask, confirm_box, form_step, role_required, similar_warning
from clid.views.public import book_detail, book_option, book_options, selected_books_url

bp = Blueprint("books", __name__)

NOT_CORRECT = "Il libro non è corretto: correggi i dati segnalati."


def _render_form(values, book_id=None, errors=None, alert=None, warning=None, confirm=None):
    db = get_db()
    hierarchy = tags.load(db)
    options = [option for option in book_options(db) if option["id"] != book_id]
    # authors, curators and translators are chosen among all the people, and the new ones of the book
    people = [books.person_option(person) for person in entities.list_people(db)]
    return render_template(
        "book_form.html", values=values, book_id=book_id, errors=errors or {}, alert=alert, warning=warning,
        confirm=confirm, forest=hierarchy.forest(), tag_info=hierarchy.tags,
        tag_ids=[tag for tag in values["tags"] if not isinstance(tag, dict)], new_tags=books.new_tag_options(values),
        people=people + books.new_people_options(values), new_options=books.new_named_options(values),
        chosen={key: books.people_options(db, values[key]) for key in books.PEOPLE},
        original=book_option(db, values["original"]), book_options=options,
        publishers=entities.list_named(db, "publisher"), donors=entities.list_named(db, "donor"),
        locations=entities.list_named(db, "location"), years=rules.academic_year_choices(),
        current_academic_year=rules.current_academic_year(), languages=rules.LANGUAGES, formats=rules.FORMATS)


@bp.route("/libri/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_book():
    """RF-13: correct data -> possible duplicate warning -> confirmation -> pending request."""
    if request.method == "GET":  # an empty form, with the suggested code
        return _render_form(dict(books.EMPTY_VALUES, code=books.suggested_code(get_db())))
    values = books.form_values(request.form)
    if form_step() == "modifica":
        return _render_form(values)
    db = get_db()
    data, errors = books.validate(db, values)
    if errors:
        return _render_form(values, errors=errors, alert=NOT_CORRECT)
    if form_step() == "verifica":
        duplicates = books.possible_duplicates(db, data)
        if duplicates:
            return _render_form(values, warning=books.duplicate_message(db, duplicates, "l'inserimento"))
    if form_step() != "conferma":
        question = change_requests.confirm_question("add", "book", data["title"], f" ({data['year']})")
        return _render_form(values, confirm=confirm_box(question, change_requests.confirm_button("add", "book")))
    with transaction(db):
        change_requests.create(db, g.user["id"], "add", "book", None, data["title"], data)
    flash(change_requests.registered_message("add", "book", data["title"]), "success")
    return redirect(url_for("books.new_book"))  # an empty form, to insert another book


@bp.route("/libri/persona-nuova", methods=["POST"])
@role_required("contributore")
def check_new_person():
    """RF-15: the data of a new person, written in the window «Nuovo autore» («Nuovo curatore», «Nuovo
    traduttore») of the book form, checked as in RF-17; the other new people of the same book, in any role,
    are sent as "altro" (the same data are the same person). The answer (JSON) has the errors, or the
    warning about similar people, or the person to add to the book ("option")."""
    db = get_db()
    others = [person for person in books.parse_people(request.form.getlist("altro")) if isinstance(person, dict)]
    data, errors = entities.validate_person(db, entities.person_values(request.form), others=others)
    if errors:
        return jsonify(errors=errors)
    similar = [entities.person_label(person)
               for person in entities.similar_people(db, data, others=others)]
    if similar and data not in others and form_step() != "prosegui":
        return jsonify(warning=similar_warning("Esiste già una persona simile",
                                               "Esistono già persone simili", similar))
    return jsonify(option=books.new_person_option(data))


@bp.route("/libri/editore-nuovo", methods=["POST"], defaults={"kind": "publisher"})
@bp.route("/libri/donatore-nuovo", methods=["POST"], defaults={"kind": "donor"})
@bp.route("/libri/locazione-nuova", methods=["POST"], defaults={"kind": "location"})
@role_required("contributore")
def check_new_named(kind):
    """RF-15: a new publisher, donor or location, written in its window of the book form, checked as in RF-20,
    RF-23 and RF-26. The answer (JSON) has the errors, or the warning about similar names, or the item to choose
    in the book ("option")."""
    db = get_db()
    data, errors = entities.validate_named(db, kind, {"name": request.form.get("name", "")})
    if errors:
        return jsonify(errors=errors)
    similar = [item["name"] for item in entities.similar_named(db, kind, data["name"])]
    if similar and form_step() != "prosegui":
        return jsonify(warning=similar_warning(*entities.SIMILAR[kind], similar))
    return jsonify(option=books.new_named_option(kind, data))


@bp.route("/libri/tag-nuovo", methods=["POST"])
@role_required("contributore")
def check_new_tag():
    """RF-15: a new tag (name, kind and super-tags), written in the window «Nuovo tag» of the book form, checked as
    in RT-01; the other new tags of the same book are sent as "altro" (the same data are the same tag). The answer
    (JSON) has the errors, or the tag to add to the book ("option")."""
    db = get_db()
    others = [tag for tag in books.parse_tags(request.form.getlist("altro")) if isinstance(tag, dict)]
    values = {"name": request.form.get("name", ""), "kind": request.form.get("kind", ""),
              "parents": request.form.getlist("parent")}
    data, errors = tags.validate_new(db, values, others=others)
    if errors:
        return jsonify(errors=errors)
    return jsonify(option=books.new_tag_option(data))


@bp.route("/libri/<int:book_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_book(book_id):
    """RF-14: like the insertion; the request keeps only the changed data."""
    db = get_db()
    current = books.load_data(db, book_id)
    if current is None:
        abort(404)
    if request.method == "GET":
        return _render_form(books.values_from_data(current), book_id)
    values = books.form_values(request.form)
    if form_step() == "modifica":
        return _render_form(values, book_id)
    data, errors = books.validate(db, values, book_id)
    if errors:
        return _render_form(values, book_id, errors=errors, alert=NOT_CORRECT)
    changes = books.changes(current, data)
    if not changes:
        return _render_form(values, book_id, alert="Non hai cambiato nessun dato del libro.")
    if form_step() == "verifica":
        duplicates = books.possible_duplicates(db, data, book_id)
        if duplicates:
            return _render_form(values, book_id, warning=books.duplicate_message(db, duplicates, "la modifica"))
    if form_step() != "conferma":
        question = change_requests.confirm_question("edit", "book", current["title"], f" ({current['year']})")
        return _render_form(values, book_id,
                            confirm=confirm_box(question, change_requests.confirm_button("edit", "book")))
    with transaction(db):
        change_requests.create(db, g.user["id"], "edit", "book", book_id, current["title"], changes)
    flash(change_requests.registered_message("edit", "book", current["title"]), "success")
    return redirect(url_for("public.book_detail", book_id=book_id))  # the page the form was opened from


@bp.route("/libri/<int:book_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_book(book_id):
    """RF-16: refused if another book is its translation. After the request the contributor goes back to the
    selected books (or to the home page), not to the page of the requests."""
    db = get_db()
    book = catalog.get_book(db, book_id)
    if book is None:
        abort(404)
    problem = books.delete_error(db, book_id)
    if problem:
        flash(problem, "error")
        return redirect(url_for("public.book_detail", book_id=book_id))
    if request.method == "POST":
        with transaction(db):
            change_requests.create(db, g.user["id"], "delete", "book", book_id, book["title"], {})
        flash(change_requests.registered_message("delete", "book", book["title"]), "success")
        # back where the detail was opened from, to go on with other books
        return redirect(selected_books_url() or url_for("public.home"))
    ask("Eliminazione di un libro",
        change_requests.confirm_question("delete", "book", book["title"], f" ({book['year']})"),
        change_requests.confirm_button("delete", "book"), url_for("public.book_detail", book_id=book_id))
    return book_detail(book_id)

