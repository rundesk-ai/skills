"""What a warden's handheld does when a plate is keyed in."""

from datetime import datetime
from typing import Optional

from parking.fines import Fine, Fines
from parking.permits import Permits
from parking.tariffs import is_charged
from parking.tickets import Tickets


class Patrol:
    def __init__(self, permits: Permits, tickets: Tickets, fines: Fines):
        self._permits = permits
        self._tickets = tickets
        self._fines = fines

    def check(self, plate: str, zone: str, when: datetime) -> Optional[Fine]:
        """Fines a car that has neither permit nor ticket, once a day in each zone."""
        if not is_charged(when):
            return None
        if self._permits.covers(plate, zone, when.date()):
            return None
        if self._tickets.covers(plate, zone, when):
            return None
        if self._fines.issued_on(plate, zone, when.date()):
            return None
        return self._fines.issue(plate, zone, "no ticket", when.date())

    def bay(self, plate: str, zone: str, offense: str, when: datetime) -> Fine:
        """Fines a car standing in a reserved bay, at any hour and whatever it has paid."""
        return self._fines.issue(plate, zone, offense, when.date())
