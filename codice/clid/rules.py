"""Rules of the requirements that do not need the database (sections 2.1 and 2.2)."""
import re

from clid import clock

MIN_YEAR = 1942
LANGUAGES = ["italiano", "inglese", "francese", "tedesco", "spagnolo"]
FORMATS = ["stampa", "digitale"]

# --- Users --------------------------------------------------------------------

_USERNAME_CHARS = re.compile(r"[A-Za-z0-9._-]+")
_EMAIL = re.compile(r"[^@\s]+@[^@\s.]+(\.[^@\s.]+)+")

PASSWORD_RULE = ("La password deve avere almeno 8 caratteri e contenere almeno una lettera maiuscola, "
                 "una minuscola, un numero e un carattere speciale.")


def username_error(username):
    """Message if the username is not correct; uniqueness is checked with the database."""
    if not 3 <= len(username) <= 50:
        return "Lo username deve avere da 3 a 50 caratteri."
    if not _USERNAME_CHARS.fullmatch(username):
        return "Lo username può contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso."
    return None


def email_error(email):
    if not _EMAIL.fullmatch(email):
        return "L'email deve avere la forma nome@dominio, con almeno un punto nel dominio."
    return None


def password_error(password):
    """Message if the password is not well formed."""
    well_formed = (len(password) >= 8
                   and any(ch.isupper() for ch in password)
                   and any(ch.islower() for ch in password)
                   and any(ch.isdigit() for ch in password)
                   and any(not ch.isalnum() and not ch.isspace() for ch in password))
    return None if well_formed else PASSWORD_RULE


# --- Years and academic years ---------------------------------------------------

def current_year():
    return clock.today().year


def current_academic_year():
    """First year of the academic year in progress (1 November - 31 October)."""
    today = clock.today()
    return today.year if today.month >= 11 else today.year - 1


def academic_year_label(first_year):
    """2023 -> "2023/24"."""
    return f"{first_year}/{(first_year + 1) % 100:02d}"


def period_label(period, dash="–"):
    """(2019, 2022) -> "2019/20–2022/23"; a single academic year is written once."""
    first, last = period
    if first == last:
        return academic_year_label(first)
    return f"{academic_year_label(first)}{dash}{academic_year_label(last)}"


def academic_year_choices():
    """Academic years that can be chosen: from 1942/43 to the one in progress."""
    return [(year, academic_year_label(year)) for year in range(MIN_YEAR, current_academic_year() + 1)]


def period_errors(periods, year):
    """Messages for the rules on the periods of use of a book with publication year `year`."""
    messages = []
    current = current_academic_year()
    if any(first < MIN_YEAR or last < MIN_YEAR for first, last in periods):
        messages.append("Gli anni accademici partono dal 1942/43.")
    if any(first > last for first, last in periods):
        messages.append("In ogni periodo il primo anno accademico non può essere successivo all'ultimo.")
    if year is not None and any(first + 1 < year for first, _ in periods):
        messages.append("Il primo anno accademico di ogni periodo deve finire nell'anno di pubblicazione "
                        f"({year}) o dopo.")
    if any(last > current for _, last in periods):
        messages.append("Nessun periodo può finire dopo l'anno accademico in corso "
                        f"({academic_year_label(current)}).")
    ordered = sorted((min(period), max(period)) for period in periods)
    if any(later[0] <= earlier[1] for earlier, later in zip(ordered, ordered[1:])):
        messages.append("I periodi di utilizzo non possono sovrapporsi.")
    return messages


# --- ISBN ------------------------------------------------------------------------

_ISBN_CHARS = re.compile(r"[0-9Xx\s-]+")
_WRONG_CHARS = "L'ISBN può contenere solo cifre, trattini e spazi (e una X finale nell'ISBN-10)."


def _compact(isbn):
    return re.sub(r"[\s-]", "", isbn).upper()


def _isbn13_check_digit(first_twelve):
    total = sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(first_twelve))
    return str((10 - total % 10) % 10)


def isbn_error(isbn):
    """Message if the ISBN is not valid: 10 or 13 characters and the right check digit."""
    if not _ISBN_CHARS.fullmatch(isbn):
        return _WRONG_CHARS
    compact = _compact(isbn)
    if len(compact) not in (10, 13):
        return "L'ISBN deve avere 10 o 13 caratteri, esclusi trattini e spazi."
    if "X" in compact[:-1] or (len(compact) == 13 and "X" in compact):
        return _WRONG_CHARS
    if len(compact) == 10:
        total = sum((10 - i) * (10 if ch == "X" else int(ch)) for i, ch in enumerate(compact))
        valid = total % 11 == 0
    else:
        valid = _isbn13_check_digit(compact[:12]) == compact[12]
    return None if valid else "L'ISBN non è valido: la cifra di controllo non è corretta."


def normalize_isbn(isbn):
    """ISBN-13 form of a valid ISBN, keeping the hyphens written by the user."""
    hyphenated = re.sub(r"[\s-]+", "-", isbn.strip()).strip("-").upper()
    compact = hyphenated.replace("-", "")
    if len(compact) == 13:
        return hyphenated
    body = hyphenated[:-1].rstrip("-")  # the ISBN-10 without its check digit
    separator = "-" if "-" in hyphenated else ""
    return f"978{separator}{body}{separator}{_isbn13_check_digit('978' + compact[:9])}"


def isbn_digits(isbn):
    return isbn.replace("-", "")
