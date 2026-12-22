from datetime import date

CHILD_CENTS = 600
ADULT_CENTS = 1200
RESIDENT_OFF_CENTS = 200
MONDAY = 0


class Closed(Exception):
    """The pool sells nothing that day; the message is shown on the till."""


def age(birthday: date, day: date) -> int:
    had_it = birthday.replace(year=day.year) <= day
    return day.year - birthday.year - (0 if had_it else 1)


def price_cents(birthday: date, day: date, resident: bool = False) -> int:
    if day.weekday() == MONDAY:
        raise Closed("Closed on Mondays.")
    years = age(birthday, day)
    if years < 5:
        return 0
    price = CHILD_CENTS if years < 16 else ADULT_CENTS
    return price - RESIDENT_OFF_CENTS if resident else price
