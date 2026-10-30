"""Helpers shared by the pages: who can open them and the steps of a form."""
from functools import wraps

from flask import abort, flash, g, redirect, request, url_for


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            flash("Accedi per continuare.", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped


def role_required(role):
    """Only users with this role ("contributore" or "amministratore") can open the page."""
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                flash("Accedi per continuare.", "warning")
                return redirect(url_for("auth.login"))
            if g.user["role"] != role:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def form_step():
    """Button pressed in a form that asks for confirmation:
    "verifica" (first send), "prosegui" (after a warning), "conferma" (final), "modifica" (back to the form)."""
    return request.form.get("azione", "verifica")


def confirm_box(question, button):
    return {"question": question, "button": button}
