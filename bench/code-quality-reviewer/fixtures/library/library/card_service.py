class CardTimeout(Exception):
    """No answer in time; the card may or may not have been charged."""


class CardService:
    """The card service's client. The desk program passes the real one, and tests pass a fake."""

    def charge(self, card: str, cents: int, reference: str) -> bool:
        """Charges the card and returns whether the bank accepted, or raises CardTimeout."""
        raise NotImplementedError

    def was_charged(self, reference: str) -> bool:
        """Whether a charge with this reference went through, or raises CardTimeout."""
        raise NotImplementedError
