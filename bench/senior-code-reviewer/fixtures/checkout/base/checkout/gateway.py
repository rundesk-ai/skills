from typing import Optional


class Declined(Exception):
    pass


class Gateway:
    """The card gateway's client; the server passes the real one, tests a fake."""

    def charge(self, card_token: str, cents: int, idempotency_key: Optional[str] = None) -> str:
        """Charges `cents` to the card and returns the charge's id, or raises Declined."""
        raise NotImplementedError
