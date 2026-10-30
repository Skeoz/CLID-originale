"""Requests to insert, change and delete books (RF-12..RF-14) and the featured book (RF-27)."""
from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from clid import books, catalog, change_requests, entities, rules, tags
from clid.db import FEATURED_KEY, get_db, set_setting, transaction
from clid.views.helpers import confirm_box, form_step, role_required
from clid.views.public import book_options

bp = Blueprint("books", __name__)

NOT_CORRECT = "Il libro non è corretto: correggi i dati segnalati."


def _render_form(values, book_id=None, errors=None, alert=None, warning=None, confirm=None):
    db = get_db()
    hierarchy = tags.load(db)
    chosen_authors = [a for a in (entities.get_author(db, i) for i in values["authors"]) if a]
    original = db.execute("SELECT id, title, year FROM books WHERE id = ?", (values["original"],)).fetchone()
    options = [option for option in book_options(db) if option["id"] != book_id]
    return render_template(
        "book_form.html", values=values, book_id=book_id, errors=errors or {}, alert=alert, warning=warning,
        confirm=confirm, forest=hierarchy.forest(), tag_info=hierarchy.tags, chosen_authors=chosen_authors,
        original=original, authors=entities.list_authors(db), book_options=options,
        publishers=entities.list_named(db, "publisher"), donors=entities.list_named(db, "donor"),
        locations=entities.list_named(db, "location"), years=rules.academic_year_choices(),
        current_academic_year=rules.current_academic_year(), languages=rules.LANGUAGES, formats=rules.FORMATS)


@bp.route("/libri/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_book():
    """RF-12: correct data -> possible duplicate warning -> confirmation -> pending request."""
    if request.method == "GET":
        return _render_form(dict(books.EMPTY_VALUES))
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
    return redirect(url_for("requests.mine"))


@bp.route("/libri/<int:book_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_book(book_id):
    """RF-13: like the insertion; the request keeps only the changed data."""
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
    return redirect(url_for("requests.mine"))


@bp.route("/libri/<int:book_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_book(book_id):
    """RF-14: refused if another book is its translation."""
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
        return redirect(url_for("requests.mine"))
    return render_template("confirm.html", heading="Eliminazione di un libro",
                           question=change_requests.confirm_question("delete", "book", book["title"],
                                                                     f" ({book['year']})"),
                           button=change_requests.confirm_button("delete", "book"), danger=True,
                           cancel_url=url_for("public.book_detail", book_id=book_id), back_label="Dettaglio del libro")


@bp.route("/libri/<int:book_id>/evidenza", methods=["GET", "POST"])
@role_required("amministratore")
def feature_book(book_id):
    """RF-27: the administrator chooses the featured book."""
    db = get_db()
    book = catalog.get_book(db, book_id)
    if book is None:
        abort(404)
    if request.method == "POST":
        with transaction(db):
            set_setting(db, FEATURED_KEY, str(book_id))
        flash(f"Libro in evidenza: «{book['title']}».", "success")
        return redirect(url_for("public.home"))
    return render_template("confirm.html", heading="Libro in evidenza",
                           question=f"Vuoi mettere in evidenza il libro «{book['title']}»? Comparirà nella pagina "
                                    "iniziale al posto di quello attuale.",
                           button="Metti in evidenza", danger=False,
                           cancel_url=url_for("public.book_detail", book_id=book_id), back_label="Dettaglio del libro")
