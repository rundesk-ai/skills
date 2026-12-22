"""The month-end figures the council reads."""

from datetime import date
from typing import Dict

from parking.fines import PAID, Fines, amount_due


def month_end(fines: Fines, last_day: date) -> Dict[str, int]:
    """Fines issued and paid in the month that ends on `last_day`, and all that is still owed."""
    month = (last_day.year, last_day.month)
    every = fines.all()
    issued = [f for f in every if (f.issued.year, f.issued.month) == month]
    paid = [f for f in every
            if f.status == PAID and (f.paid_on.year, f.paid_on.month) == month]
    return {
        "issued": len(issued),
        "collected_cents": sum(f.paid_cents for f in paid),
        "owed_cents": sum(amount_due(f, last_day) for f in every),
    }
