"""Date helpers."""
import datetime


def parse_date(text):
    """Validate a YYYY-MM-DD date and return it unchanged as a string."""
    datetime.date.fromisoformat(text)
    return text


def today():
    return datetime.date.today().isoformat()
