"""CLID - Collezione Libri di Informatica per la Didattica: the Flask web application."""
import os
import secrets
from pathlib import Path

from flask import Flask, abort, g, render_template, request, session
from markupsafe import Markup, escape
from werkzeug.middleware.proxy_fix import ProxyFix

from clid import about, entities, rules, users
from clid import db as database
from clid.text import format_date, format_time

# Folder of the database and of the secret key; on a server it can be a permanent disk (CLID_DATA_DIR).
INSTANCE_DIR = Path(os.environ.get("CLID_DATA_DIR") or Path(__file__).resolve().parent.parent / "instance")

CONTENT_SECURITY_POLICY = ("default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
                           "frame-ancestors 'none'; form-action 'self'; base-uri 'none'; object-src 'none'")

ERRORS = {
    400: ("Richiesta non valida", "La richiesta non è valida: torna indietro, ricarica la pagina e riprova."),
    403: ("Accesso negato", "Non hai il permesso di vedere questa pagina."),
    404: ("Pagina non trovata", "La pagina che cerchi non esiste."),
    405: ("Operazione non permessa", "Questa operazione non si può fare da qui."),
    413: ("File troppo grande", "Il file è troppo grande: al massimo 10 MB."),
    500: ("Errore", "Si è verificato un errore inatteso. Riprova; se il problema resta, avvisa l'amministratore."),
}


def create_app(config=None):
    app = Flask(__name__, instance_path=str(INSTANCE_DIR))
    app.config.update(DATABASE=str(INSTANCE_DIR / "clid.sqlite3"), MAX_CONTENT_LENGTH=10 * 1024 * 1024,
                      SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")
    if config:
        app.config.update(config)
    if not app.config.get("SECRET_KEY"):
        app.config["SECRET_KEY"] = _secret_key(Path(app.instance_path))
    if app.config.get("BEHIND_PROXY"):
        # On a server the requests arrive through a proxy that speaks HTTPS with the visitors:
        # take the visitor's address (used by the login limit) and protocol from its headers.
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)
        app.config["SESSION_COOKIE_SECURE"] = True
    database.upgrade_database(app.config["DATABASE"])
    app.teardown_appcontext(database.close_db)
    _add_security(app)
    _add_template_helpers(app)

    from clid.views import admin, auth, books, data, public, requests
    for module in (public, auth, books, data, requests, admin):
        app.register_blueprint(module.bp)
    return app


def _secret_key(folder):
    """Key that signs the session cookies, created at the first start and kept in the instance folder."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "secret_key"
    if not path.exists():
        path.write_text(secrets.token_hex(32), encoding="ascii")
    return path.read_text(encoding="ascii").strip()


def csrf_token():
    """Token put in every form: a form sent from another site is refused."""
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]


def _add_security(app):
    @app.before_request
    def check_csrf():
        if request.method == "POST":
            expected = session.get("csrf", "")
            sent = request.form.get("csrf_token", "")
            if not expected or not secrets.compare_digest(sent.encode(), expected.encode()):
                abort(400)

    @app.before_request
    def load_user():
        """The logged user; a deleted or deactivated user, or one whose password changed, is logged out."""
        g.user = None
        if request.endpoint == "static" or "user_id" not in session:
            return
        user = users.get_user(database.get_db(), session["user_id"])
        token = str(session.get("token", ""))
        if user and user["active"] and secrets.compare_digest(user["session_token"].encode(), token.encode()):
            g.user = user
        else:
            session.clear()

    @app.after_request
    def security_headers(response):
        response.headers["Content-Security-Policy"] = CONTENT_SECURITY_POLICY
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "same-origin"
        if request.endpoint != "static":
            response.headers["Cache-Control"] = "no-store"
        return response

    def show_error(error):
        code = getattr(error, "code", 500) or 500
        title, message = ERRORS.get(code, ERRORS[500])
        return render_template("error.html", title=title, message=message), code

    for code in ERRORS:
        app.register_error_handler(code, show_error)


def _authors_text(authors):
    return ", ".join(entities.author_full_name(author) for author in authors)


def _periods_text(periods):
    return ", ".join(rules.period_label(period) for period in periods)


def _author_option(author):
    """An author as an option of the fields where authors are chosen."""
    return {"id": author["id"], "label": entities.author_label(author)}


def _named_option(item):
    """A curator or a translator as an option of the fields where they are chosen."""
    return {"id": item["id"], "label": item["name"]}


def _names_text(items):
    return ", ".join(item["name"] for item in items)


def _data_label(label):
    """The name of a datum of a book where the names are written in capital letters: the «(i)» of Autore(i),
    Curatore(i) and Traduttore(i) stays small (RNF-03), it must not look like a Roman one."""
    text = str(escape(label))
    if text.endswith("(i)"):
        return Markup(f'{text[:-3]}<span class="plural">(i)</span>')
    return Markup(text)


def _add_template_helpers(app):
    app.jinja_env.globals.update(csrf_token=csrf_token, author_name=entities.author_name,
                                 author_label=entities.author_label, author_full_name=entities.author_full_name,
                                 academic_year_label=rules.academic_year_label, about=about)
    app.jinja_env.filters.update(date_it=format_date, time_it=format_time, authors_text=_authors_text,
                                 periods_text=_periods_text, author_option=_author_option,
                                 named_option=_named_option, names_text=_names_text, data_label=_data_label)

    @app.context_processor
    def current_user():
        return {"current_user": g.get("user")}
