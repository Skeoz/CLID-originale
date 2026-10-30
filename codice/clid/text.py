"""Small helpers for text typed by users and for comparing names."""
import re
import unicodedata
from datetime import date, datetime

_REMOVED_CATEGORIES = {"Cc", "Cf", "Cs"}  # control and invisible formatting characters
_INTEGER = re.compile(r"\s*-?\d{1,9}\s*")


def clean_line(value):
    """One-line text without control characters, extra spaces and spaces at the ends."""
    if value is None:
        return ""
    text = "".join(ch for ch in str(value) if unicodedata.category(ch) not in _REMOVED_CATEGORIES or ch == "\t")
    return " ".join(text.split())


def clean_text(value):
    """Multi-line text (notes): keeps line breaks, removes control characters."""
    if value is None:
        return ""
    text = str(value).replace("\r\n", "\n").replace("\r", "\n")
    text = "".join(ch for ch in text if ch == "\n" or unicodedata.category(ch) not in _REMOVED_CATEGORIES)
    return text.strip()


def strip_accents(text):
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def sort_key(text):
    """Key for alphabetical order, ignoring case and accents."""
    return strip_accents(text or "").casefold()


def _without_punctuation(text):
    return "".join(ch for ch in text if not unicodedata.category(ch).startswith("P"))


def title_key(title):
    """Titles are compared ignoring case, accents and punctuation (possible duplicates)."""
    return " ".join(_without_punctuation(sort_key(title)).split())


def similar_key(name):
    """Names are similar if equal ignoring case, accents, spaces and punctuation."""
    return "".join(_without_punctuation(sort_key(name)).split())


def to_int(value):
    """Integer from a form value or a stored value, or None if it is not a (reasonable) integer."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer() and abs(value) < 1e9:
        return int(value)
    if isinstance(value, str) and _INTEGER.fullmatch(value):
        return int(value)
    return None


def int_list(values):
    """Integers from a list of form values, without repetitions, in the same order."""
    result = []
    for value in values:
        number = to_int(value)
        if number is not None and number not in result:
            result.append(number)
    return result


def parse_date(value):
    """Date from YYYY-MM-DD (date fields) or DD/MM/YYYY, or None if not valid."""
    text = clean_line(value)
    for pattern in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(text, pattern).date()
        except ValueError:
            pass
    return None


def format_date(value):
    """DD/MM/YYYY from a date or from an ISO string (date or date and time)."""
    if not value:
        return ""
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    if isinstance(value, datetime):
        value = value.date()
    return value.strftime("%d/%m/%Y") if isinstance(value, date) else ""


def format_time(value):
    """HH:MM from an ISO date and time string."""
    if not value:
        return ""
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    return value.strftime("%H:%M")
