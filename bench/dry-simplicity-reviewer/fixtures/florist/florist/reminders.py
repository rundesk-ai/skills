from calendar import isleap
from datetime import date, timedelta
from typing import Iterable, Iterator

from . import emails
from .models import Customer, Occasion

LEAD = timedelta(days=10)


def _in_year(occasion: Occasion, year: int) -> date:
    """The occasion's date in `year`; a 29 February is kept on the 28th in other years."""
    if (occasion.month, occasion.day) == (2, 29) and not isleap(year):
        return date(year, 2, 28)
    return date(year, occasion.month, occasion.day)


def next_date(occasion: Occasion, today: date) -> date:
    this_year = _in_year(occasion, today.year)
    return this_year if this_year >= today else _in_year(occasion, today.year + 1)


def take_due(customers: Iterable[Customer], today: date) -> Iterator[tuple[str, str]]:
    """Yields (address, text) for each reminder due by `today` and marks it as sent for this year.

    A morning on which the job did not run is caught up the next day.
    """
    for customer in customers:
        for occasion in customer.occasions:
            falls_on = next_date(occasion, today)
            if falls_on - today <= LEAD and occasion.reminded_for != falls_on:
                occasion.reminded_for = falls_on
                yield customer.email, emails.reminder(customer, occasion, falls_on)
