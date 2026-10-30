"""Login, logout and the user's own account (RF-01, RF-40)."""
import threading
import time

from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from clid import users
from clid.db import get_db, transaction
from clid.views.helpers import confirm_box, form_step, login_required

bp = Blueprint("auth", __name__)

MAX_FAILURES = 10  # wrong logins from the same address...
FAILURE_WINDOW = 600  # ...within this many seconds block the login for a while


class LoginLimiter:
    """Slows down who tries many passwords: remembers the recent wrong logins of each address."""

    def __init__(self):
        self.failures = {}
        self.lock = threading.Lock()

    def _recent(self, address):
        now = time.monotonic()
        recent = [moment for moment in self.failures.get(address, []) if now - moment < FAILURE_WINDOW]
        self.failures[address] = recent
        return recent

    def blocked(self, address):
        with self.lock:
            return len(self._recent(address)) >= MAX_FAILURES

    def failed(self, address):
        with self.lock:
            self._recent(address).append(time.monotonic())

    def reset(self, address):
        with self.lock:
            self.failures.pop(address, None)


limiter = LoginLimiter()


@bp.route("/accedi", methods=["GET", "POST"])
def login():
    if g.user is not None:
        return redirect(url_for("public.home"))
    username, error = "", None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        address = request.remote_addr or "?"
        if limiter.blocked(address):
            error = "Troppi tentativi di accesso sbagliati. Riprova tra qualche minuto."
        else:
            user, error = users.check_login(get_db(), username, request.form.get("password", ""))
            if user is not None:
                limiter.reset(address)
                session.clear()  # a new session at every login
                session["user_id"], session["token"] = user["id"], user["session_token"]
                flash(f"Accesso effettuato come {user['username']} ({user['role']}).", "success")
                return redirect(url_for("public.home"))
            if error == users.WRONG_LOGIN:
                limiter.failed(address)
    return render_template("login.html", username=username, error=error)


@bp.route("/esci", methods=["POST"])
def logout():
    session.clear()
    flash("Sei uscito dall'applicazione.", "success")
    return redirect(url_for("public.home"))


@bp.route("/account", methods=["GET", "POST"])
@login_required
def account():
    """RF-40: change the own password (the current one is asked, for safety)."""
    values = {"current": "", "new": "", "repeat": ""}
    errors, confirm = {}, None
    if request.method == "POST":
        values = {key: request.form.get(key, "") for key in values}
        if form_step() != "modifica":
            errors = users.password_change_errors(g.user, values)
            if not errors and form_step() == "conferma":
                db = get_db()
                with transaction(db):
                    session["token"] = users.set_password(db, g.user["id"], values["new"])
                flash("Password cambiata.", "success")
                return redirect(url_for("auth.account"))
            if not errors:
                confirm = confirm_box("Vuoi cambiare la tua password? Dalla prossima volta entrerai con quella nuova.",
                                      "Cambia la password")
    return render_template("account.html", values=values, errors=errors, confirm=confirm)
