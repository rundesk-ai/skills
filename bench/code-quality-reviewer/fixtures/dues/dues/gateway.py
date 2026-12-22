class Declined(Exception):
    pass


class GatewayTimeout(Exception):
    """No answer in time; the charge may or may not have gone through."""


class Gateway:
    """The card gateway's client; the nightly job passes the real one, tests a fake."""

    def charge(self, card_token: str, cents: int, reference: str) -> str:
        """Charges the card and returns the charge's id, or raises Declined or GatewayTimeout."""
        raise NotImplementedError
