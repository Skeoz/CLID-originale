"""Today's date and the current time in Italy (also on a server in another time zone),
in one place so that tests can fix them."""
import calendar
from datetime import datetime
from zoneinfo import ZoneInfo

ITALY = ZoneInfo("Europe/Rome")


def today():
    return datetime.now(ITALY).date()


def now():
    return datetime.now(ITALY).replace(tzinfo=None, microsecond=0)


def one_month_after(moment):
    """The same day and time of the next month; the last day of the next month if it is shorter (31/10 -> 30/11)."""
    year, month = (moment.year + 1, 1) if moment.month == 12 else (moment.year, moment.month + 1)
    return moment.replace(year=year, month=month, day=min(moment.day, calendar.monthrange(year, month)[1]))
