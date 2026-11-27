"""Requests: «Le mie richieste» of a contributor, with the tabs «In attesa» (RF-29, RF-30) and «Esiti»
(RF-31, RF-32), and the pending requests for the administrator (RF-33..RF-35)."""
from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from clid import change_requests
from clid.db import get_db, transaction
from clid.text import clean_text, to_int
from clid.views.helpers import role_required

bp = Blueprint("requests", __name__, url_prefix="/richieste")


def _own(request_id, status_pending):
    """A request of the logged contributor, pending or concluded (otherwise 404)."""
    found = change_requests.get(get_db(), request_id)
    if (found is None or found["user_id"] != g.user["id"]
            or (found["status"] == "pending") != status_pending):
        abort(404)
    return found


@bp.route("/mie")
@role_required("contributore")
def mine():
    """RF-29: the pending requests of the contributor, oldest first; ?ritira= asks confirmation."""
    db = get_db()
    pending = [change_requests.view(db, r) for r in change_requests.pending(db, g.user["id"])]
    asking = next((r for r in pending if r["id"] == to_int(request.args.get("ritira"))), None)
    return render_template("requests_mine.html", pending=pending, asking=asking)


@bp.route("/esiti")
@role_required("contributore")
def outcomes():
    """RF-31: the concluded requests of the contributor, most recent first (those concluded more than a month ago
    are deleted first, RF-32); ?elimina= asks confirmation for one, ?elimina=tutte for all of them."""
    db = get_db()
    with transaction(db):
        change_requests.delete_old_concluded(db)
    concluded = [change_requests.view(db, r) for r in change_requests.concluded(db, g.user["id"])]
    asking = next((r for r in concluded if r["id"] == to_int(request.args.get("elimina"))), None)
    asking_all = bool(concluded) and request.args.get("elimina") == "tutte"
    return render_template("requests_outcomes.html", concluded=concluded, asking=asking, asking_all=asking_all)


@bp.route("/<int:request_id>/ritira", methods=["POST"])
@role_required("contributore")
def withdraw(request_id):
    """RF-30: a pending request is discarded."""
    _own(request_id, status_pending=True)
    db = get_db()
    with transaction(db):
        change_requests.withdraw(db, request_id)
    flash("Richiesta ritirata.", "success")
    return redirect(url_for("requests.mine"))


@bp.route("/<int:request_id>/elimina", methods=["POST"])
@role_required("contributore")
def delete_concluded(request_id):
    """RF-32: a concluded request is removed from the list."""
    _own(request_id, status_pending=False)
    db = get_db()
    with transaction(db):
        change_requests.withdraw(db, request_id)
    flash("Richiesta eliminata.", "success")
    return redirect(url_for("requests.outcomes"))


@bp.route("/esiti/elimina-tutte", methods=["POST"])
@role_required("contributore")
def delete_all_concluded():
    """RF-32: all the concluded requests of the contributor are removed with one operation."""
    db = get_db()
    with transaction(db):
        count = change_requests.delete_concluded(db, g.user["id"])
    if count:
        flash(f"Richieste concluse eliminate: {count}.", "success")
    return redirect(url_for("requests.outcomes"))


@bp.route("")
@role_required("amministratore")
def pending():
    """RF-33: all the pending requests, or those of one contributor; ?approva= and ?rifiuta= ask confirmation."""
    db = get_db()
    contributor = request.args.get("contributore") or None
    rows = [r for r in change_requests.pending(db) if contributor is None or r["username"] == contributor]
    if contributor and not rows:
        return redirect(url_for("requests.pending"))
    shown = [change_requests.view(db, r) for r in rows]
    approving = next((r for r in rows if r["id"] == to_int(request.args.get("approva"))), None)
    rejecting = next((r for r in rows if r["id"] == to_int(request.args.get("rifiuta"))), None)
    # a possible duplicate is shown first; «Prosegui» (?prosegui=1) leads to the confirmation
    warning = None
    if approving and request.args.get("prosegui") != "1":
        warning = change_requests.duplicate_warning(db, approving)
    return render_template("requests_admin.html", requests=shown, contributor=contributor,
                           contributors=change_requests.pending_by_contributor(db),
                           approve_question=change_requests.approve_question(approving) if approving else None,
                           reject_question=change_requests.reject_question(rejecting) if rejecting else None,
                           approving=approving, rejecting=rejecting, duplicate_warning=warning)


def _pending_request(request_id):
    found = change_requests.get(get_db(), request_id)
    if found is None or found["status"] != "pending":
        flash("La richiesta non è più in attesa.", "error")
        return None
    return found


def _back():
    contributor = request.form.get("contributore") or None
    if contributor:
        return redirect(url_for("requests.pending", contributore=contributor))
    return redirect(url_for("requests.pending"))


@bp.route("/<int:request_id>/approva", methods=["POST"])
@role_required("amministratore")
def approve(request_id):
    """RF-34: the operation is done (if its data are still correct) and the request becomes approved."""
    found = _pending_request(request_id)
    if found is not None:
        db = get_db()
        try:
            with transaction(db):
                message = change_requests.approve(db, found)
        except change_requests.RequestError as error:
            flash("La richiesta non può essere approvata perché i dati non sono più corretti: "
                  f"{' '.join(error.reasons)} Puoi rifiutarla con un messaggio per il contributore.", "error")
        else:
            flash(message, "success")
    return _back()


@bp.route("/<int:request_id>/rifiuta", methods=["POST"])
@role_required("amministratore")
def reject(request_id):
    """RF-35: the request becomes rejected, with an optional message for the contributor."""
    found = _pending_request(request_id)
    if found is not None:
        db = get_db()
        with transaction(db):
            change_requests.reject(db, request_id, clean_text(request.form.get("messaggio")))
        flash(f"Richiesta rifiutata: {found['username']} vedrà l'esito in «Le mie richieste».", "success")
    return _back()
