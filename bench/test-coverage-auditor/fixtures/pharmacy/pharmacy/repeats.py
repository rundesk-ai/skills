"""When a prescription may be supplied again."""

from datetime import date, timedelta
from typing import Optional

from pharmacy.register import Prescription

EARLY_DAYS = 7
VALID_DAYS = 182
CONTROLLED_VALID_DAYS = 28


class Refused(Exception):
    """The request cannot be met; the message is what staff tell the patient."""


def last_valid_day(prescription: Prescription) -> date:
    days = CONTROLLED_VALID_DAYS if prescription.controlled else VALID_DAYS
    return prescription.written + timedelta(days=days)


def next_due(prescription: Prescription) -> Optional[date]:
    """The first day the next supply may be prepared, or None before the first supply."""
    if not prescription.supplied:
        return None
    runs_out = prescription.supplied[-1] + timedelta(days=prescription.days)
    return runs_out - timedelta(days=EARLY_DAYS)


def check(prescription: Prescription, today: date) -> None:
    """Raises Refused when the prescription may not be supplied today."""
    if today > last_valid_day(prescription):
        raise Refused("This prescription has expired. Please ask your doctor for a new one.")
    if prescription.supplies_left == 0:
        raise Refused("There are no repeats left. Please ask your doctor for a new prescription.")
    due = next_due(prescription)
    if due is not None and today < due:
        raise Refused(f"This repeat can be supplied from {due:%d %B}.")
