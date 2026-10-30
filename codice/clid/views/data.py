"""«Gestione Dati» of the contributor: requests about authors, publishers, donors, locations
and new tags (RF-15..RF-26, RT-01)."""
from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from clid import change_requests, entities, tags
from clid.db import get_db, transaction
from clid.views.helpers import confirm_box, form_step, role_required

bp = Blueprint("data", __name__, url_prefix="/dati")

NAMED_PAGES = {
    "editori": {"kind": "publisher", "title": "Editori", "add": "+ Aggiungi un editore", "new": "Nuovo editore",
                "edit": "Modifica di un editore", "delete": "Eliminazione di un editore",
                "similar": ("Esiste già un editore con un nome simile", "Esistono già editori con un nome simile")},
    "donatori": {"kind": "donor", "title": "Donatori", "add": "+ Aggiungi un donatore", "new": "Nuovo donatore",
                 "edit": "Modifica di un donatore", "delete": "Eliminazione di un donatore",
                 "similar": ("Esiste già un donatore con un nome simile", "Esistono già donatori con un nome simile")},
    "locazioni": {"kind": "location", "title": "Locazioni", "add": "+ Aggiungi una locazione",
                  "new": "Nuova locazione", "edit": "Modifica di una locazione",
                  "delete": "Eliminazione di una locazione", "similar": None},  # RF-24 and RF-25 do not ask it
}


def _steps(render, errors, warning, question, button, register):
    """Common steps of the forms: errors -> warning (similar data) -> confirmation -> request."""
    if form_step() == "modifica":
        return render()
    if errors:
        return render(errors=errors)
    if warning and form_step() == "verifica":
        return render(warning=warning)
    if form_step() != "conferma":
        return render(confirm=confirm_box(question, button))
    return register()


def _register(operation, entity, target_id, name, data):
    db = get_db()
    with transaction(db):
        change_requests.create(db, g.user["id"], operation, entity, target_id, name, data)
    flash(change_requests.registered_message(operation, entity, name), "success")
    return redirect(url_for("requests.mine"))


def _similar_warning(singular, plural, names):
    listed = ", ".join(f"«{name}»" for name in names)
    return f"{singular if len(names) == 1 else plural}: {listed}. Vuoi proseguire?"


@bp.route("/")
@role_required("contributore")
def index():
    return redirect(url_for("data.authors"))


# --- Authors ---------------------------------------------------------------------------------

@bp.route("/autori")
@role_required("contributore")
def authors():
    return render_template("data/authors.html", tab="autori", authors=entities.list_authors(get_db()))


@bp.route("/autori/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_author():
    return _author_form(None)


@bp.route("/autori/<int:author_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_author(author_id):
    return _author_form(author_id)


def _author_form(author_id):
    """RF-15 and RF-16."""
    db = get_db()
    author = entities.get_author(db, author_id) if author_id is not None else None
    if author_id is not None and author is None:
        abort(404)
    if request.method == "GET":
        values = {key: (author[key] or "") if author else "" for key in ("last_name", "first_name", "birth_date")}
    else:
        values = entities.author_values(request.form)

    def render(**extra):
        return render_template("data/author_form.html", tab="autori", values=values, author=author,
                               errors=extra.pop("errors", {}), **extra)

    if request.method == "GET":
        return render()
    data, errors = entities.validate_author(db, values, author_id)
    changes = {key: value for key, value in data.items() if author[key] != value} if author else data
    if author and not errors and not changes:
        return render(alert="Non hai cambiato nessun dato dell'autore.")
    similar = [entities.author_label(a) for a in entities.similar_authors(db, data, author_id)] if not errors else []
    warning = _similar_warning("Esiste già un autore simile", "Esistono già autori simili", similar) if similar else None
    operation = "edit" if author else "add"
    name = entities.author_name(author) if author else entities.author_name(data)
    return _steps(render, errors, warning, change_requests.confirm_question(operation, "author", name),
                  change_requests.confirm_button(operation, "author"),
                  lambda: _register(operation, "author", author_id, name, changes))


@bp.route("/autori/<int:author_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_author(author_id):
    """RF-17: refused if the author has books."""
    db = get_db()
    author = entities.get_author(db, author_id)
    if author is None:
        abort(404)
    problem = entities.author_delete_error(db, author)
    if problem:
        flash(problem, "error")
        return redirect(url_for("data.authors"))
    name = entities.author_name(author)
    if request.method == "POST":
        return _register("delete", "author", author_id, name, {})
    return render_template("confirm.html", heading="Eliminazione di un autore",
                           question=change_requests.confirm_question("delete", "author", name),
                           button=change_requests.confirm_button("delete", "author"), danger=True,
                           cancel_url=url_for("data.authors"), back_label="Autori")


# --- Publishers, donors, locations -------------------------------------------------------------

def _page(page):
    return NAMED_PAGES[page], NAMED_PAGES[page]["kind"]


@bp.route("/<any(editori, donatori, locazioni):page>")
@role_required("contributore")
def named_list(page):
    info, kind = _page(page)
    return render_template("data/named.html", tab=page, page=page, info=info,
                           items=entities.list_named(get_db(), kind))


@bp.route("/<any(editori, donatori, locazioni):page>/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_named(page):
    return _named_form(page, None)


@bp.route("/<any(editori, donatori, locazioni):page>/<int:item_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_named(page, item_id):
    return _named_form(page, item_id)


def _named_form(page, item_id):
    """RF-18, RF-19, RF-21, RF-22, RF-24, RF-25."""
    info, kind = _page(page)
    db = get_db()
    item = entities.get_named(db, kind, item_id) if item_id is not None else None
    if item_id is not None and item is None:
        abort(404)
    if item is not None and entities.named_edit_error(item):
        flash(entities.named_edit_error(item), "error")
        return redirect(url_for("data.named_list", page=page))
    values = {"name": request.form.get("name", "") if request.method == "POST" else (item["name"] if item else "")}

    def render(**extra):
        return render_template("data/named_form.html", tab=page, page=page, info=info, values=values, item=item,
                               errors=extra.pop("errors", {}), **extra)

    if request.method == "GET":
        return render()
    data, errors = entities.validate_named(db, kind, values, item_id)
    if item and not errors and data["name"] == item["name"]:
        return render(alert="Non hai cambiato il nome.")
    similar = []
    if info["similar"] and not errors:
        similar = [row["name"] for row in entities.similar_named(db, kind, data["name"], item_id)]
    warning = _similar_warning(*info["similar"], similar) if similar else None
    operation = "edit" if item else "add"
    name = item["name"] if item else data["name"]
    return _steps(render, errors, warning, change_requests.confirm_question(operation, kind, name),
                  change_requests.confirm_button(operation, kind),
                  lambda: _register(operation, kind, item_id, name, data))


@bp.route("/<any(editori, donatori, locazioni):page>/<int:item_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_named(page, item_id):
    """RF-20, RF-23, RF-26."""
    info, kind = _page(page)
    db = get_db()
    item = entities.get_named(db, kind, item_id)
    if item is None:
        abort(404)
    problem = entities.named_delete_error(db, kind, item)
    if problem:
        flash(problem, "error")
        return redirect(url_for("data.named_list", page=page))
    if request.method == "POST":
        return _register("delete", kind, item_id, item["name"], {})
    return render_template("confirm.html", heading=info["delete"],
                           question=change_requests.confirm_question("delete", kind, item["name"]),
                           button=change_requests.confirm_button("delete", kind), danger=True,
                           cancel_url=url_for("data.named_list", page=page), back_label=info["title"])


# --- Tags --------------------------------------------------------------------------------------

@bp.route("/tag")
@role_required("contributore")
def tag_list():
    db = get_db()
    return render_template("data/tags.html", tab="tag", forest=tags.load(db).forest(), counts=tags.book_counts(db))


@bp.route("/tag/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_tag():
    """RT-01: name, kind and super-tags; the hierarchy must stay well formed."""
    db = get_db()
    hierarchy = tags.load(db)
    values = {"name": request.form.get("name", ""), "kind": request.form.get("kind", ""),
              "parents": request.form.getlist("parent")}

    def render(**extra):
        return render_template("data/tag_form.html", tab="tag", values=values, forest=hierarchy.forest(),
                               chosen=set(int(p) for p in values["parents"] if p.isdigit()),
                               tag_info=hierarchy.tags, errors=extra.pop("errors", {}), **extra)

    if request.method == "GET":
        return render()
    data, errors = tags.validate_new(db, values)
    return _steps(render, errors, None, change_requests.confirm_question("add", "tag", data["name"]),
                  change_requests.confirm_button("add", "tag"),
                  lambda: _register("add", "tag", None, data["name"], data))
