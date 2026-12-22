"""What a patient pays for one supply."""

from datetime import date

from pharmacy.register import Patient

ITEM_CENTS = 990
FREE_UNDER = 16
FREE_FROM = 60


def charge_cents(patient: Patient, today: date) -> int:
    age = _age(patient.birth_date, today)
    if age < FREE_UNDER or age >= FREE_FROM:
        return 0
    if patient.prepaid_until is not None and patient.prepaid_until >= today:
        return 0
    return ITEM_CENTS


def _age(birth_date: date, today: date) -> int:
    had_birthday = (today.month, today.day) >= (birth_date.month, birth_date.day)
    return today.year - birth_date.year - (0 if had_birthday else 1)
