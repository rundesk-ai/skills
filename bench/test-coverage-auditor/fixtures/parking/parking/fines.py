"""Fines and what is owed on them from one day to the next."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List, Optional

from parking.errors import NotAllowed, NotFound
from parking.plates import normalize

OFFENSES = {
    "no ticket": 6000,
    "loading bay": 8000,
    "disabled bay": 12000,
}
HALF_PRICE = timedelta(days=14)
FULL_PRICE = timedelta(days=14)

OPEN = "open"
PAID = "paid"
CANCELED = "canceled"


@dataclass
class Fine:
    number: int
    plate: str
    zone: str
    offense: str
    issued: date
    half_until: date
    status: str = OPEN
    paid_cents: int = 0
    paid_on: Optional[date] = None
    appealed_on: Optional[date] = None


def amount_due(fine: Fine, today: date) -> int:
    """What the driver would pay today; nothing once the fine is paid or canceled."""
    if fine.status != OPEN:
        return 0
    day = fine.appealed_on or today
    whole = OFFENSES[fine.offense]
    if day <= fine.half_until:
        return whole // 2
    if day <= fine.half_until + FULL_PRICE:
        return whole
    return whole * 3 // 2


class Fines:
    def __init__(self, cards):
        self._cards = cards
        self._fines: Dict[int, Fine] = {}

    def issue(self, plate: str, zone: str, offense: str, today: date) -> Fine:
        fine = Fine(len(self._fines) + 1, normalize(plate), zone, offense, today,
                    half_until=today + HALF_PRICE)
        self._fines[fine.number] = fine
        return fine

    def find(self, number: int) -> Fine:
        fine = self._fines.get(number)
        if fine is None:
            raise NotFound("We have no fine with that number.")
        return fine

    def all(self) -> List[Fine]:
        return list(self._fines.values())

    def issued_on(self, plate: str, zone: str, day: date) -> bool:
        plate = normalize(plate)
        return any(f.plate == plate and f.zone == zone and f.issued == day
                   for f in self._fines.values())

    def pay(self, number: int, today: date) -> Fine:
        """Takes what is due today and settles the fine."""
        fine = self.find(number)
        if fine.status != OPEN:
            raise NotAllowed(f"This fine is already {fine.status}.")
        cents = amount_due(fine, today)
        self._cards.charge(cents)
        fine.status = PAID
        fine.paid_cents = cents
        fine.paid_on = today
        return fine
