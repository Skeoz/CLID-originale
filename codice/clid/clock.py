"""Today's date and the current time, in one place so that tests can fix them."""
from datetime import date, datetime


def today():
    return date.today()


def now():
    return datetime.now().replace(microsecond=0)
