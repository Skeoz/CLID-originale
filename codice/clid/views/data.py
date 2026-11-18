"""«Gestione Dati» of the contributor: requests about professionals (authors, curators and translators of the
books), publishers, donors, locations and new tags (RF-17..RF-28, RT-01)."""
from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from clid import change_requests, entities, tags
from clid.db import get_db, transaction
from clid.views.helpers import ask, confirm_box, form_step, role_required, similar_warning

bp = Blueprint("data", __name__, url_prefix="/dati")

NAMED_PAGES = {
    "editori": {"kind": "publisher", "title": "Editori", "add": "+ Aggiungi un editore", "new": "Nuovo editore",
                "edit": "Modifica di un editore", "delete": "Eliminazione di un editore"},
    "donatori": {"kind": "donor", "title": "Donatori", "add": "+ Aggiungi un donatore", "new": "Nuovo donatore",
                 "edit": "Modifica di un donatore", "delete": "Eliminazione di un donatore"},
    "locazioni": {"kind": "location", "title": "Locazioni", "add": "+ Aggiungi una locazione",
                  "new": "Nuova locazione", "edit": "Modifica di una locazione",
                  "delete": "Eliminazione di una locazione"},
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


def _register(operation, entity, target_id, name, data, list_url):
    """The request is registered; the contributor stays in the list of the data (`list_url`), with the message,
    to go on working there (the request can be seen in «Le mie richieste»)."""
    db = get_db()
    with transaction(db):
        change_requests.create(db, g.user["id"], operation, entity, target_id, name, data)
    flash(change_requests.registered_message(operation, entity, name), "success")
    return redirect(list_url)


@bp.route("/")
@role_required("contributore")
def index():
    return redirect(url_for("data.professionals"))


# --- Professionals -----------------------------------------------------------------------------

@bp.route("/professionisti")
@role_required("contributore")
def professionals():
    return render_template("data/professionals.html", tab="professionisti",
                           professionals=entities.list_professionals(get_db()))


@bp.route("/professionisti/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_professional():
    return _professional_form(None)


@bp.route("/professionisti/<int:professional_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_professional(professional_id):
    return _professional_form(professional_id)


def _professional_form(professional_id):
    """RF-17 and RF-18."""
    db = get_db()
    person = entities.get_professional(db, professional_id) if professional_id is not None else None
    if professional_id is not None and person is None:
        abort(404)
    if request.method == "GET":
        values = {key: (person[key] or "") if person else "" for key in ("last_name", "first_name", "birth_date")}
    else:
        values = entities.professional_values(request.form)

    def render(**extra):
        return render_template("data/professional_form.html", tab="professionisti", values=values, person=person,
                               errors=extra.pop("errors", {}), **extra)

    if request.method == "GET":
        return render()
    data, errors = entities.validate_professional(db, values, professional_id)
    changes = {key: value for key, value in data.items() if person[key] != value} if person else data
    if person and not errors and not changes:
        return render(alert="Non hai cambiato nessun dato del professionista.")
    similar = ([entities.professional_label(other) for other in entities.similar_professionals(db, data, professional_id)]
               if not errors else [])
    warning = (similar_warning("Esiste già un professionista simile", "Esistono già professionisti simili", similar)
               if similar else None)
    operation = "edit" if person else "add"
    name = entities.professional_name(person if person else data)
    return _steps(render, errors, warning, change_requests.confirm_question(operation, "professional", name),
                  change_requests.confirm_button(operation, "professional"),
                  lambda: _register(operation, "professional", professional_id, name, changes,
                                    url_for("data.professionals")))


@bp.route("/professionisti/<int:professional_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_professional(professional_id):
    """RF-19: refused if the professional is author, curator or translator of a book."""
    db = get_db()
    person = entities.get_professional(db, professional_id)
    if person is None:
        abort(404)
    problem = entities.professional_delete_error(db, person)
    if problem:
        flash(problem, "error")
        return redirect(url_for("data.professionals"))
    name = entities.professional_name(person)
    if request.method == "POST":
        return _register("delete", "professional", professional_id, name, {}, url_for("data.professionals"))
    ask("Eliminazione di un professionista", change_requests.confirm_question("delete", "professional", name),
        change_requests.confirm_button("delete", "professional"), url_for("data.professionals"))
    return professionals()


# --- Publishers, donors, locations -------------------------------------------------------------

_NAMED_PAGE = "<any(editori, donatori, locazioni):page>"  # a page of NAMED_PAGES


def _page(page):
    return NAMED_PAGES[page], NAMED_PAGES[page]["kind"]


@bp.route(f"/{_NAMED_PAGE}")
@role_required("contributore")
def named_list(page):
    info, kind = _page(page)
    return render_template("data/named.html", tab=page, page=page, info=info,
                           items=entities.list_named(get_db(), kind))


@bp.route(f"/{_NAMED_PAGE}/nuovo", methods=["GET", "POST"])
@role_required("contributore")
def new_named(page):
    return _named_form(page, None)


@bp.route(f"/{_NAMED_PAGE}/<int:item_id>/modifica", methods=["GET", "POST"])
@role_required("contributore")
def edit_named(page, item_id):
    return _named_form(page, item_id)


def _named_form(page, item_id):
    """RF-20, RF-21, RF-23, RF-24, RF-26, RF-27."""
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
    similar = [row["name"] for row in entities.similar_named(db, kind, data["name"], item_id)] if not errors else []
    warning = similar_warning(*entities.SIMILAR[kind], similar) if similar else None
    operation = "edit" if item else "add"
    name = item["name"] if item else data["name"]
    return _steps(render, errors, warning, change_requests.confirm_question(operation, kind, name),
                  change_requests.confirm_button(operation, kind),
                  lambda: _register(operation, kind, item_id, name, data, url_for("data.named_list", page=page)))


@bp.route(f"/{_NAMED_PAGE}/<int:item_id>/elimina", methods=["GET", "POST"])
@role_required("contributore")
def delete_named(page, item_id):
    """RF-22, RF-25, RF-28."""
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
        return _register("delete", kind, item_id, item["name"], {}, url_for("data.named_list", page=page))
    ask(info["delete"], change_requests.confirm_question("delete", kind, item["name"]),
        change_requests.confirm_button("delete", kind), url_for("data.named_list", page=page))
    return named_list(page)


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
                  lambda: _register("add", "tag", None, data["name"], data, url_for("data.tag_list")))
