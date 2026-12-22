from typing import Dict

MAX_PARTY = 12
DEPOSIT_PARTY = 6
DEPOSIT_CENTS = 1000


class Invalid(Exception):
    """The form's input cannot be booked; the message is shown to the guest."""


class Full(Exception):
    pass


class NotFound(Exception):
    pass


class NotYours(Exception):
    pass


class Book:
    def __init__(self, seats: int):
        self._seats = seats
        self._bookings: Dict[int, Dict] = {}
        self._next_ref = 1

    @property
    def seats(self) -> int:
        return self._seats

    def seats_left(self, slot: str) -> int:
        return self._seats - sum(b["party"] for b in self._bookings.values() if b["slot"] == slot)

    def reserve(self, slot: str, guest: str, email: str, party: int) -> Dict:
        guest, email = guest.strip(), _clean_email(email)
        if not guest:
            raise Invalid("Please give a name.")
        if "@" not in email:
            raise Invalid("Please give an email address.")
        if not 1 <= party <= MAX_PARTY:
            raise Invalid(f"We take bookings for 1 to {MAX_PARTY} guests.")
        if party > self.seats_left(slot):
            raise Full(slot)
        booking = {"ref": self._next_ref, "slot": slot, "guest": guest, "email": email,
                   "party": party, "deposit_cents": deposit_cents(party)}
        self._bookings[booking["ref"]] = booking
        self._next_ref += 1
        return booking

    def cancel(self, ref: int, email: str) -> None:
        """Removes a booking and frees its seats."""
        booking = self._bookings.get(ref)
        if booking is None:
            raise NotFound(ref)
        if booking["email"] != _clean_email(email):
            raise NotYours(ref)
        del self._bookings[ref]


def deposit_cents(party: int) -> int:
    return party * DEPOSIT_CENTS if party >= DEPOSIT_PARTY else 0


def _clean_email(email: str) -> str:
    return email.strip().lower()
