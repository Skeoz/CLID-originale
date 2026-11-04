"""Users, login and passwords (RF-01, RF-37..RF-43)."""
import secrets

from werkzeug.security import check_password_hash, generate_password_hash

from clid import rules
from clid.text import clean_line

HASH_METHOD = "scrypt"
WRONG_LOGIN = "Username o password sbagliati."
DISABLED = "Il tuo account è disattivato. Contatta l'amministratore."
_dummy_hash = {}


def hash_password(password):
    """Passwords are saved only as a salted hash."""
    return generate_password_hash(password, method=HASH_METHOD)


def get_user(db, user_id):
    return db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def find_by_username(db, username):
    """The username column ignores upper and lower case."""
    return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()


def check_login(db, username, password):
    """(user, None) if the login is accepted, otherwise (None, message)."""
    user = find_by_username(db, username)
    if user is None:
        # Check a password anyway, so that a wrong username takes as long as a wrong password.
        check_password_hash(_dummy_hash.setdefault(HASH_METHOD, hash_password("x")), password)
        return None, WRONG_LOGIN
    if not check_password_hash(user["password_hash"], password):
        return None, WRONG_LOGIN
    if not user["active"]:
        return None, DISABLED
    return user, None


# --- Contributors (administrator) ---------------------------------------------------

def contributors(db):
    return db.execute(
        "SELECT u.*, (SELECT COUNT(*) FROM requests r WHERE r.user_id = u.id AND r.status = 'pending') "
        "AS pending FROM users u WHERE u.role = 'contributore' ORDER BY u.username COLLATE NOCASE").fetchall()


def get_contributor(db, user_id):
    return db.execute("SELECT * FROM users WHERE id = ? AND role = 'contributore'", (user_id,)).fetchone()


def contributor_values(form):
    return {"username": clean_line(form.get("username")), "email": clean_line(form.get("email")),
            "password": form.get("password", "")}


def contributor_errors(db, values):
    """Errors of a new contributor: correct username and email, well-formed password."""
    errors = {}
    problem = rules.username_error(values["username"])
    if problem:
        errors["username"] = problem
    elif find_by_username(db, values["username"]):
        errors["username"] = "Esiste già un utente con questo username."
    problem = rules.email_error(values["email"])
    if problem:
        errors["email"] = problem
    problem = rules.password_error(values["password"])
    if problem:
        errors["password"] = problem
    return errors


def create_contributor(db, values):
    db.execute("INSERT INTO users (username, email, password_hash, role, active, session_token) "
               "VALUES (?, ?, ?, 'contributore', 1, ?)",
               (values["username"], values["email"], hash_password(values["password"]), secrets.token_hex(16)))


def set_email(db, user_id, email):
    db.execute("UPDATE users SET email = ? WHERE id = ?", (email, user_id))


def set_active(db, user_id, active):
    db.execute("UPDATE users SET active = ? WHERE id = ?", (1 if active else 0, user_id))


def delete_contributor(db, user_id):
    """Also deletes the contributor's requests (foreign key ON DELETE CASCADE)."""
    db.execute("DELETE FROM users WHERE id = ? AND role = 'contributore'", (user_id,))


# --- Passwords ------------------------------------------------------------------------

def set_password(db, user_id, password):
    """Save the new password; sessions opened with the old one stop working. Returns the new token."""
    token = secrets.token_hex(16)
    db.execute("UPDATE users SET password_hash = ?, session_token = ? WHERE id = ?",
               (hash_password(password), token, user_id))
    return token


def password_change_errors(user, values):
    """Errors when a user changes their own password (RF-42)."""
    errors = {}
    if not check_password_hash(user["password_hash"], values["current"]):
        errors["current"] = "La password attuale non è corretta."
    problem = rules.password_error(values["new"])
    if problem:
        errors["new"] = problem
    elif check_password_hash(user["password_hash"], values["new"]):
        errors["new"] = "La nuova password deve essere diversa da quella attuale."
    if values["repeat"] != values["new"]:
        errors["repeat"] = "Le due password nuove non coincidono."
    return errors
