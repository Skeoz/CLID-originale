"""Pages of the administrator: tags (RT-02..RT-04), import from Excel (RF-34), contributors (RF-35..RF-41)."""
import re
import secrets
import time
from pathlib import Path

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, session, url_for

from clid import importing, rules, tags, users
from clid.db import get_db, transaction
from clid.views.helpers import confirm_box, form_step, role_required

bp = Blueprint("admin", __name__)


# --- Tags --------------------------------------------------------------------------------------

@bp.route("/tag")
@role_required("amministratore")
def tag_list():
    db = get_db()
    return render_template("admin/tags.html", forest=tags.load(db).forest(), counts=tags.book_counts(db))


@bp.route("/tag/<int:tag_id>", methods=["GET", "POST"])
@role_required("amministratore")
def tag_page(tag_id):
    """RT-02 (rename) and RT-03 (super-tags) of one tag, each with its confirmation."""
    db = get_db()
    hierarchy = tags.load(db)
    if tag_id not in hierarchy.tags:
        abort(404)
    tag = hierarchy.tags[tag_id]
    name, parents = tag["name"], hierarchy.sorted_ids(hierarchy.parents[tag_id])
    errors, confirm, form_id = {}, None, None
    if request.method == "POST":
        operation = request.form.get("operazione")
        if operation == "rinomina":
            form_id = "rename-form"
            name, error = tags.validate_rename(db, tag_id, request.form.get("name"))
            if error:
                errors["name"] = error
            elif name == tag["name"]:
                errors["name"] = "Il nome è uguale a quello attuale."
            elif form_step() == "conferma":
                with transaction(db):
                    tags.rename(db, tag_id, name)
                flash(f"Tag rinominato: «{tag['name']}» ora si chiama «{name}».", "success")
                return redirect(url_for("admin.tag_page", tag_id=tag_id))
            elif form_step() != "modifica":
                confirm = confirm_box(f"Vuoi rinominare il tag «{tag['name']}» in «{name}»?", "Rinomina")
        elif operation == "super-tag":
            form_id = "parents-form"
            parents, error = tags.validate_parents(db, tag_id, request.form.getlist("parent"))
            if error:
                errors["parents"] = error
            elif form_step() == "conferma":
                with transaction(db):
                    tags.set_parents(db, tag_id, parents)
                flash(f"Super-tag cambiati: «{tag['name']}» ora {_where(db, parents)}.", "success")
                return redirect(url_for("admin.tag_page", tag_id=tag_id))
            elif form_step() != "modifica":
                confirm = confirm_box(f"Vuoi cambiare i super-tag di «{tag['name']}»? Il tag {_where(db, parents)}.",
                                      "Salva i super-tag")
        else:
            abort(400)
    return render_template("admin/tag.html", tag=tag, name=name, parents=set(parents), forest=hierarchy.forest(),
                           tag_info=hierarchy.tags, current_parents=hierarchy.sorted_ids(hierarchy.parents[tag_id]),
                           children=hierarchy.sorted_ids(hierarchy.children[tag_id]),
                           books=tags.book_counts(db).get(tag_id, 0), errors=errors, confirm=confirm, form_id=form_id)


def _where(db, parent_ids):
    names = [tags.get_tag(db, parent_id)["name"] for parent_id in parent_ids]
    return f"è sotto {', '.join(names)}" if names else "non ha super-tag"


@bp.route("/tag/<int:tag_id>/elimina", methods=["GET", "POST"])
@role_required("amministratore")
def delete_tag(tag_id):
    """RT-04: only a tag without books and without sub-tags."""
    db = get_db()
    tag = tags.get_tag(db, tag_id)
    if tag is None:
        abort(404)
    problem = tags.delete_error(db, tag_id)
    if problem:
        flash(problem, "error")
        return redirect(url_for("admin.tag_page", tag_id=tag_id))
    if request.method == "POST":
        with transaction(db):
            tags.delete(db, tag_id)
        flash(f"Tag eliminato: «{tag['name']}».", "success")
        return redirect(url_for("admin.tag_list"))
    return render_template("confirm.html", heading="Eliminazione di un tag",
                           question=f"Vuoi eliminare il tag «{tag['name']}»?", button="Elimina il tag", danger=True,
                           cancel_url=url_for("admin.tag_page", tag_id=tag_id), back_label=f"Tag {tag['name']}")


# --- Import from Excel ----------------------------------------------------------------------------

def _upload_folder():
    folder = Path(current_app.instance_path) / "import"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.xlsx"):  # files of imports never confirmed
        if time.time() - old.stat().st_mtime > 24 * 3600:
            old.unlink(missing_ok=True)
    return folder


def _uploaded_file():
    """The file loaded by this administrator and waiting for the confirmation, if any."""
    token = request.form.get("token", "")
    if not re.fullmatch(r"[0-9a-f]{32}", token) or token != session.get("import_token"):
        return None
    path = _upload_folder() / f"{token}.xlsx"
    return path if path.exists() else None


@bp.route("/importa", methods=["GET", "POST"])
@role_required("amministratore")
def import_books():
    """RF-34: load the file -> confirmation -> import -> report."""
    if request.method == "GET":
        return render_template("admin/import.html")
    step = request.form.get("azione")
    if step == "carica":
        upload = request.files.get("file")
        if upload is None or not upload.filename:
            return render_template("admin/import.html", error="Scegli il file da importare.")
        if not upload.filename.lower().endswith(".xlsx"):
            return render_template("admin/import.html", error="Il file deve essere un foglio Excel (.xlsx).")
        token = secrets.token_hex(16)
        path = _upload_folder() / f"{token}.xlsx"
        upload.save(path)
        rows, problem = importing.read_sheet(path)
        if problem:
            path.unlink(missing_ok=True)
            return render_template("admin/import.html", error=problem)
        if not rows:
            path.unlink(missing_ok=True)
            return render_template("admin/import.html", error="Il foglio non contiene righe di libri.")
        session["import_token"] = token
        count = f"{len(rows)} {'riga' if len(rows) == 1 else 'righe'}"
        question = (f"Vuoi importare {'la' if len(rows) == 1 else 'le'} {count} del file «{upload.filename}»? "
                    "I libri delle righe corrette saranno aggiunti subito al catalogo, senza richieste in attesa.")
        return render_template("admin/import.html", confirm=confirm_box(question, "Importa"), token=token)
    path = _uploaded_file()
    if step == "annulla":
        if path:
            path.unlink(missing_ok=True)
        session.pop("import_token", None)
        return redirect(url_for("admin.import_books"))
    if step != "conferma":
        abort(400)
    if path is None:
        return render_template("admin/import.html", error="Il file non è più disponibile: caricalo di nuovo.")
    rows, problem = importing.read_sheet(path)
    path.unlink(missing_ok=True)
    session.pop("import_token", None)
    if problem:
        return render_template("admin/import.html", error=problem)
    report = importing.import_rows(get_db(), rows)
    return render_template("admin/import_report.html", report=report)


# --- Contributors -------------------------------------------------------------------------------

def _contributor(user_id):
    found = users.get_contributor(get_db(), user_id)
    if found is None:
        abort(404)
    return found


@bp.route("/contributori")
@role_required("amministratore")
def contributors():
    return render_template("admin/contributors.html", contributors=users.contributors(get_db()))


@bp.route("/contributori/nuovo", methods=["GET", "POST"])
@role_required("amministratore")
def new_contributor():
    """RF-35."""
    values = users.contributor_values(request.form) if request.method == "POST" else \
        {"username": "", "email": "", "password": ""}
    errors, confirm = {}, None
    if request.method == "POST" and form_step() != "modifica":
        db = get_db()
        errors = users.contributor_errors(db, values)
        if not errors and form_step() == "conferma":
            with transaction(db):
                users.create_contributor(db, values)
            flash(f"Contributore creato: {values['username']}.", "success")
            return redirect(url_for("admin.contributors"))
        if not errors:
            confirm = confirm_box(f"Vuoi creare il contributore «{values['username']}» ({values['email']})?",
                                  "Crea il contributore")
    return render_template("admin/contributor_new.html", values=values, errors=errors, confirm=confirm)


@bp.route("/contributori/<int:user_id>/email", methods=["GET", "POST"])
@role_required("amministratore")
def change_email(user_id):
    """RF-36."""
    contributor = _contributor(user_id)
    email = request.form.get("email", "").strip() if request.method == "POST" else (contributor["email"] or "")
    error, confirm = None, None
    if request.method == "POST" and form_step() != "modifica":
        error = rules.email_error(email)
        if not error and form_step() == "conferma":
            db = get_db()
            with transaction(db):
                users.set_email(db, user_id, email)
            flash(f"Email di {contributor['username']} cambiata.", "success")
            return redirect(url_for("admin.contributors"))
        if not error:
            confirm = confirm_box(f"Vuoi cambiare l'email di {contributor['username']} da "
                                  f"«{contributor['email'] or '—'}» a «{email}»?", "Cambia l'email")
    return render_template("admin/contributor_email.html", contributor=contributor, email=email, error=error,
                           confirm=confirm)


@bp.route("/contributori/<int:user_id>/password", methods=["GET", "POST"])
@role_required("amministratore")
def reset_password(user_id):
    """RF-41: also for a deactivated contributor."""
    contributor = _contributor(user_id)
    password = request.form.get("password", "") if request.method == "POST" else ""
    error, confirm = None, None
    if request.method == "POST" and form_step() != "modifica":
        error = rules.password_error(password)
        if not error and form_step() == "conferma":
            db = get_db()
            with transaction(db):
                users.set_password(db, user_id, password)
            flash(f"Password di {contributor['username']} reimpostata.", "success")
            return redirect(url_for("admin.contributors"))
        if not error:
            confirm = confirm_box(f"Vuoi reimpostare la password di {contributor['username']}? Dovrà usare la "
                                  "nuova password al prossimo login.", "Reimposta la password")
    return render_template("admin/contributor_password.html", contributor=contributor, password=password,
                           error=error, confirm=confirm)


_SIMPLE_ACTIONS = {
    "disattiva": ("Disattivazione di un contributore", "Vuoi disattivare {name}? Non potrà più fare il login.",
                  "Disattiva", "Contributore disattivato: {name}."),
    "riattiva": ("Riattivazione di un contributore", "Vuoi riattivare {name}? Potrà di nuovo fare il login.",
                 "Riattiva", "Contributore riattivato: {name}."),
    "elimina": ("Eliminazione di un contributore",
                "Vuoi eliminare il contributore {name}? Saranno eliminate anche tutte le sue richieste ({count}).",
                "Elimina", "Contributore eliminato: {name}."),
}


@bp.route("/contributori/<int:user_id>/<any(disattiva, riattiva, elimina):action>", methods=["GET", "POST"])
@role_required("amministratore")
def contributor_action(user_id, action):
    """RF-37, RF-38, RF-39."""
    contributor = _contributor(user_id)
    db = get_db()
    heading, question, button, done = _SIMPLE_ACTIONS[action]
    if request.method == "POST":
        with transaction(db):
            if action == "elimina":
                users.delete_contributor(db, user_id)
            else:
                users.set_active(db, user_id, action == "riattiva")
        flash(done.format(name=contributor["username"]), "success")
        return redirect(url_for("admin.contributors"))
    count = db.execute("SELECT COUNT(*) FROM requests WHERE user_id = ?", (user_id,)).fetchone()[0]
    return render_template("confirm.html", heading=heading, button=button, danger=action != "riattiva",
                           question=question.format(name=contributor["username"], count=count),
                           cancel_url=url_for("admin.contributors"), back_label="Contributori")
