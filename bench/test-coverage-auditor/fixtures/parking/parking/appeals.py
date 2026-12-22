"""Appeals against fines, opened by the driver and decided at the town hall."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List, Optional

from parking.errors import NotAllowed, NotFound
from parking.fines import CANCELED, HALF_PRICE, OPEN, Fines
from parking.plates import normalize

APPEAL_WINDOW = timedelta(days=28)


@dataclass
class Appeal:
    fine_number: int
    reason: str
    opened: date
    accepted: Optional[bool] = None


class Appeals:
    def __init__(self, fines: Fines, cards):
        self._fines = fines
        self._cards = cards
        self._appeals: Dict[int, Appeal] = {}

    def open(self, number: int, plate: str, reason: str, today: date) -> Appeal:
        """Starts the one appeal a fine can have, whether or not it has been paid."""
        fine = self._fines.find(number)
        if fine.plate != normalize(plate):
            raise NotAllowed("That plate does not match the fine.")
        if number in self._appeals:
            raise NotAllowed("This fine has already been appealed.")
        if today > fine.issued + APPEAL_WINDOW:
            raise NotAllowed("You can appeal within 28 days of the fine.")
        if not reason.strip():
            raise NotAllowed("Please say why you are appealing.")
        appeal = Appeal(number, reason.strip(), today)
        self._appeals[number] = appeal
        fine.appealed_on = today
        return appeal

    def waiting(self) -> List[Appeal]:
        """Appeals still to be decided, the oldest first."""
        return sorted((a for a in self._appeals.values() if a.accepted is None),
                      key=lambda appeal: appeal.opened)

    def decide(self, number: int, accept: bool, today: date) -> Appeal:
        appeal = self._appeals.get(number)
        if appeal is None:
            raise NotFound("This fine has no appeal.")
        if appeal.accepted is not None:
            raise NotAllowed("This appeal has already been decided.")
        fine = self._fines.find(number)
        appeal.accepted = accept
        fine.appealed_on = None
        if accept:
            fine.status = CANCELED
            if fine.paid_cents:
                self._cards.refund(fine.paid_cents)
        elif fine.status == OPEN:
            fine.half_until = today + HALF_PRICE
        return appeal
