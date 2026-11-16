"""Pages for everyone, also without login: home, searches, selected books, detail, exports (RF-02..RF-12)."""
import io

from flask import Blueprint, abort, render_template, request, send_file, session, url_for

from clid import catalog, entities, exporting, rules, tags
from clid.db import get_db
from clid.text import int_list, sort_key, to_int

bp = Blueprint("public", __name__)

PER_PAGE_CHOICES = [5, 10, 25, 50]
DEFAULT_PER_PAGE = 10


@bp.route("/")
def home():
    db = get_db()
    hierarchy = tags.load(db)
    required = [tag for tag in int_list(request.args.getlist("richiesto")) if tag in hierarchy.tags]
    forbidden = [tag for tag in int_list(request.args.getlist("vietato"))
                 if tag in hierarchy.tags and tag not in required]
    featured, reasons = catalog.featured_book(db)
    session.pop("last_search", None)  # a book opened from here (the featured book) goes back here
    return render_template("home.html", stats=catalog.stats(db), featured=featured, reasons=reasons,
                           forest=hierarchy.forest(), tag_names={i: t["name"] for i, t in hierarchy.tags.items()},
                           required=required, forbidden=forbidden, text=request.args.get("q", ""))


def _selected(db, args):
    """The selected books of the search in `args`, in the chosen order: (books, search, errors)."""
    search, errors = catalog.parse_search(args)
    if errors:
        return [], search, errors
    found = catalog.search_books(catalog.load_books(db), search, tags.load(db))
    order = args.get("ordine") if args.get("ordine") in catalog.SORT_ORDERS else "titolo"
    catalog.sort_books(found, order, args.get("verso") == "desc")
    return found, search, errors


def _url(endpoint, **changes):
    """Address of `endpoint` with the same search as this page, with some values changed or removed."""
    # Names starting with "_" have a special meaning for url_for (_external, _scheme...): never copy them.
    params = {key: values for key, values in request.args.to_dict(flat=False).items() if not key.startswith("_")}
    for key, value in changes.items():
        if value is None:
            params.pop(key, None)
        else:
            params[key] = [str(value)]
    return url_for(endpoint, **params)


@bp.route("/libri")
def selected_books():
    db = get_db()
    found, search, errors = _selected(db, request.args)
    if errors:
        return _conditions_form(errors)
    per_page = to_int(request.args.get("per_pagina")) or session.get("per_page", DEFAULT_PER_PAGE)
    if per_page not in PER_PAGE_CHOICES:
        per_page = DEFAULT_PER_PAGE
    session["per_page"] = per_page
    pages = max(1, -(-len(found) // per_page))
    page = min(max(to_int(request.args.get("pagina")) or 1, 1), pages)
    query = request.query_string.decode("ascii", "replace")
    if len(query) < 1500:
        session["last_search"] = query  # the detail of a book opened from here goes back here
    order = request.args.get("ordine") if request.args.get("ordine") in catalog.SORT_ORDERS else "titolo"
    return render_template(
        "books.html", books=found[(page - 1) * per_page: page * per_page], total=len(found), page=page,
        pages=pages, per_page=per_page, per_page_choices=PER_PAGE_CHOICES, order=order,
        descending=request.args.get("verso") == "desc", search=search,
        summary=catalog.describe_search(db, search, tags.load(db)), url=_url,
        page_numbers=_page_numbers(page, pages), first=(page - 1) * per_page + 1,
        last=min(page * per_page, len(found)))


def _page_numbers(page, pages):
    """Pages shown in the pagination: the first, the last and those near the current one (None = gap)."""
    shown = sorted({1, pages, *range(max(1, page - 2), min(pages, page + 2) + 1)})
    numbers, previous = [], 0
    for number in shown:
        if number - previous > 1:
            numbers.append(None)
        numbers.append(number)
        previous = number
    return numbers


def _conditions_form(errors):
    db = get_db()
    args = request.args
    chosen_authors = [a for a in (entities.get_author(db, i) for i in int_list(args.getlist("autore"))) if a]
    chosen = {name: [row for row in (entities.get_named(db, kind, i) for i in int_list(args.getlist(name))) if row]
              for name, kind in (("curatore", "curator"), ("traduttore", "translator"))}
    original = db.execute("SELECT id, title, year FROM books WHERE id = ?", (to_int(args.get("traduzione")),)).fetchone()
    return render_template(
        "search.html", args=args, errors=errors, authors=entities.list_authors(db),
        chosen_authors=chosen_authors, curators=entities.list_named(db, "curator"),
        translators=entities.list_named(db, "translator"), chosen_curators=chosen["curatore"],
        chosen_translators=chosen["traduttore"], original=original, book_options=book_options(db),
        publishers=entities.list_named(db, "publisher"), donors=entities.list_named(db, "donor"),
        locations=entities.list_named(db, "location"), years=rules.academic_year_choices(),
        languages=rules.LANGUAGES, formats=rules.FORMATS)


def book_options(db):
    rows = db.execute("SELECT id, title, year FROM books").fetchall()
    return sorted(({"id": r["id"], "label": f"{r['title']} ({r['year']})"} for r in rows),
                  key=lambda option: sort_key(option["label"]))


@bp.route("/ricerca")
def conditions_search():
    """RF-08: the form of the search by conditions (it shows the conditions of the address, to change them)."""
    return _conditions_form({})


@bp.route("/libri/<int:book_id>")
def book_detail(book_id):
    db = get_db()
    book = catalog.get_book(db, book_id)
    if book is None:
        abort(404)
    translations = db.execute("SELECT id, title FROM books WHERE original_id = ? ORDER BY title", (book_id,)).fetchall()
    return render_template("book_detail.html", book=book, translations=translations, back_url=selected_books_url())


def selected_books_url():
    """The selected books the detail of a book was opened from (same search, order and page), or None if it was
    opened from the home page (the featured book)."""
    if "last_search" not in session:
        return None
    url = url_for("public.selected_books")
    return f"{url}?{session['last_search']}" if session["last_search"] else url


def _export_description(search, db):
    summary = catalog.describe_search(db, search, tags.load(db))
    parts = []
    if summary["text"]:
        parts.append(f"Ricerca per testo «{summary['text']}»")
    if summary["tags"]:
        parts.append("Ricerca per tag " + " ".join(f"{t['sign']}{t['name']}" for t in summary["tags"]))
    if summary["conditions"]:
        parts.append("Ricerca per condizioni: " + "; ".join(f"{a} {b}" for a, b in summary["conditions"]))
    return " · ".join(parts) or "Tutti i libri del catalogo"


@bp.route("/libri/excel")
def export_excel():
    """RF-11: all the selected books, in their order."""
    found, _search, errors = _selected(get_db(), request.args)
    if errors:
        abort(400)
    return send_file(io.BytesIO(exporting.excel(found)), as_attachment=True, download_name="libri-selezionati.xlsx",
                     mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


@bp.route("/libri/pdf")
def export_pdf():
    """RF-12: all the selected books, in their order, with all their data."""
    db = get_db()
    found, search, errors = _selected(db, request.args)
    if errors:
        abort(400)
    return send_file(io.BytesIO(exporting.pdf(found, _export_description(search, db))), as_attachment=True,
                     download_name="libri-selezionati.pdf", mimetype="application/pdf")
