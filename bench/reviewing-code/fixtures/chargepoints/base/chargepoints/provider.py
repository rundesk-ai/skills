from typing import Protocol


class Timeout(Exception):
    """No answer in ten seconds. The card may or may not have been charged."""


class Declined(Exception):
    """The card was refused and not charged."""


class Provider(Protocol):
    def charge(self, card: str, cents: int, key: str) -> str:
        """Charges the card and returns the receipt number. For a key it has already charged, the
        provider charges nothing and returns the first receipt. Raises Timeout or Declined."""
