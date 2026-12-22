"""The center's money rules, on plain values."""

from datetime import date, timedelta
from typing import List, Tuple

EARLY_DAYS = 30
EARLY_PERCENT = 10
SIBLING_PERCENT = 15
REGISTRATION_CENTS = 2500

Installment = Tuple[date, int]


def discounted_fee(fee_cents: int, starts: date, today: date, has_sibling: bool) -> int:
    percent = 0
    if starts - today >= timedelta(days=EARLY_DAYS):
        percent = EARLY_PERCENT
    if has_sibling:
        percent = max(percent, SIBLING_PERCENT)
    return fee_cents - round(fee_cents * percent / 100)


def split(fee_cents: int, count: int, today: date) -> List[Installment]:
    """Divides a fee into installments thirty days apart, the first due today.

    Cents that do not divide evenly go on the first.
    """
    share, left_over = divmod(fee_cents, count)
    return [
        (today + timedelta(days=30 * number), share + (left_over if number == 0 else 0))
        for number in range(count)
    ]


def unpaid(installments: List[Installment], paid_cents: int) -> List[Installment]:
    """What is still to pay of each installment, given all the family has paid."""
    remaining = []
    for due, cents in sorted(installments):
        covered = min(cents, paid_cents)
        paid_cents -= covered
        if cents > covered:
            remaining.append((due, cents - covered))
    return remaining


def lessons_held(starts: date, lessons: int, today: date) -> int:
    """Lessons are weekly from the start date; one held today counts."""
    if today < starts:
        return 0
    return min(lessons, (today - starts).days // 7 + 1)


def charge_on_withdrawing(fee_cents: int, lessons: int, held: int) -> int:
    if held * 2 > lessons:
        return fee_cents
    tuition_cents = fee_cents - REGISTRATION_CENTS
    return REGISTRATION_CENTS + round(tuition_cents * held / lessons)
