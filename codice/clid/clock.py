"""Today's date and the current time in Italy (also on a server in another time zone),
in one place so that tests can fix them."""
from datetime import datetime
from zoneinfo import ZoneInfo

ITALY = ZoneInfo("Europe/Rome")


def today():
    return datetime.now(ITALY).date()


def now():
    return datetime.now(ITALY).replace(tzinfo=None, microsecond=0)
