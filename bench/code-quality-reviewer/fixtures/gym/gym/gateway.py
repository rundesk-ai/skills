from typing import NamedTuple


class Declined(Exception):
    """The bank turned the charge down. The same reference may be sent again later."""


class GatewayTimeout(Exception):
    """No answer in time: the money may or may not have moved.

    Sending the same reference again is safe. If the first request went through, the gateway answers
    for that one and moves no more money.
    """


class Refund(NamedTuple):
    id: str
    accepted: bool


class Gateway:
    """The card gateway's client; production passes the real one, tests a fake."""

    def charge(self, card_token: str, cents: int, reference: str) -> str:
        """Charges the card and returns the charge's id. Raises Declined or GatewayTimeout."""
        raise NotImplementedError

    def refund(self, charge_id: str, cents: int, reference: str) -> Refund:
        """Asks the bank to send money back to the card that paid. Raises GatewayTimeout.

        A bank that will not take it, usually because the card has since been replaced, gives a
        Refund with `accepted` False, and no money moves.
        """
        raise NotImplementedError
