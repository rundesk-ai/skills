"""Tickets bought at the meter or in the app."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict

from parking.errors import NotAllowed, NotFound
from parking.plates import normalize
from parking.tariffs import stay_cents

GRACE = timedelta(minutes=10)


@dataclass
class Ticket:
    number: int
    plate: str
    zone: str
    start: datetime
    end: datetime
    paid_cents: int


class Tickets:
    def __init__(self, cards):
        self._cards = cards
        self._tickets: Dict[int, Ticket] = {}

    def buy(self, plate: str, zone: str, start: datetime, end: datetime) -> Ticket:
        if end <= start:
            raise NotAllowed("Choose an end after the start.")
        if end.date() != start.date():
            raise NotAllowed("A ticket lasts until midnight at most.")
        cents = stay_cents(zone, start, end)
        if cents:
            self._cards.charge(cents)
        ticket = Ticket(len(self._tickets) + 1, normalize(plate), zone, start, end, cents)
        self._tickets[ticket.number] = ticket
        return ticket

    def extend(self, number: int, end: datetime) -> Ticket:
        """Moves the end of a ticket later, charging the whole stay less what was already paid."""
        ticket = self._tickets.get(number)
        if ticket is None:
            raise NotFound("We have no ticket with that number.")
        if end <= ticket.end:
            raise NotAllowed("Choose an end after the current one.")
        if end.date() != ticket.start.date():
            raise NotAllowed("A ticket lasts until midnight at most.")
        cents = stay_cents(ticket.zone, ticket.start, end)
        if cents > ticket.paid_cents:
            self._cards.charge(cents - ticket.paid_cents)
        ticket.end = end
        ticket.paid_cents = cents
        return ticket

    def covers(self, plate: str, zone: str, when: datetime) -> bool:
        """Whether a ticket holds for this car now, or ran out within the last few minutes."""
        plate = normalize(plate)
        return any(
            ticket.plate == plate and ticket.zone == zone
            and ticket.start <= when <= ticket.end + GRACE
            for ticket in self._tickets.values()
        )
