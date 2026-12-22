from datetime import date
from typing import List, NamedTuple


class PortalDown(Exception):
    """The insurers' portal cannot be reached and took nothing."""


class Remittance(NamedTuple):
    id: str
    claim_number: str
    cents: int
    paid_on: date
    is_final: bool


class Portal:
    """The insurers' portal's client. The evening job passes the real one, and tests pass a fake.

    Both methods raise PortalDown.
    """

    def submit(self, policy_number: str, invoice_id: int, cents: int) -> str:
        """Opens a claim and returns the number the portal gives it."""
        raise NotImplementedError

    def remittances(self, after: date) -> List[Remittance]:
        """Every remittance dated later than `after`, oldest first."""
        raise NotImplementedError
