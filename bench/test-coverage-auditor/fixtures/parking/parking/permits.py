"""Resident permits: two a household, each for one car in one zone."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List

from parking.errors import NotAllowed, NotFound
from parking.plates import normalize

FIRST_CENTS = 6000
SECOND_CENTS = 12000
HOUSEHOLD_LIMIT = 2
RENEWAL_WINDOW = timedelta(days=30)


@dataclass
class Permit:
    number: int
    address: str
    plate: str
    zone: str
    starts: date
    ends: date
    price_cents: int


def _year_from(start: date) -> date:
    """The last day of a permit year that begins on `start`."""
    if (start.month, start.day) == (2, 29):
        return date(start.year + 1, 2, 28)
    return start.replace(year=start.year + 1) - timedelta(days=1)


def _same_home(address: str) -> str:
    return " ".join(address.lower().split())


class Permits:
    def __init__(self, cards):
        self._cards = cards
        self._permits: Dict[int, Permit] = {}

    def issue(self, address: str, plate: str, zone: str, today: date) -> Permit:
        """Sells a permit that starts today. A household's second permit costs more."""
        held = self._held(address, today)
        if len(held) >= HOUSEHOLD_LIMIT:
            raise NotAllowed(f"A household can hold {HOUSEHOLD_LIMIT} permits.")
        price = SECOND_CENTS if held else FIRST_CENTS
        self._cards.charge(price)
        permit = Permit(len(self._permits) + 1, address, normalize(plate), zone,
                        today, _year_from(today), price)
        self._permits[permit.number] = permit
        return permit

    def renew(self, number: int, today: date) -> Permit:
        """Sells one more year at the permit's own price, up to its last day."""
        permit = self._find(number)
        if today > permit.ends:
            raise NotAllowed("This permit has ended. Please buy a new one.")
        if today < permit.ends - RENEWAL_WINDOW:
            raise NotAllowed("You can renew in the last 30 days of a permit.")
        self._cards.charge(permit.price_cents)
        permit.ends = _year_from(permit.ends + timedelta(days=1))
        return permit

    def change_car(self, number: int, plate: str) -> Permit:
        """Moves a permit to another car, free of charge."""
        permit = self._find(number)
        permit.plate = normalize(plate)
        return permit

    def covers(self, plate: str, zone: str, day: date) -> bool:
        plate = normalize(plate)
        return any(
            permit.plate == plate and permit.zone == zone and permit.starts <= day <= permit.ends
            for permit in self._permits.values()
        )

    def _held(self, address: str, day: date) -> List[Permit]:
        home = _same_home(address)
        return [p for p in self._permits.values()
                if _same_home(p.address) == home and p.ends >= day]

    def _find(self, number: int) -> Permit:
        permit = self._permits.get(number)
        if permit is None:
            raise NotFound("We have no permit with that number.")
        return permit
