from typing import List, NamedTuple


class SupplierDown(Exception):
    """The supplier's system did not answer. Every call here is safe to make again."""


class DeliveryLine(NamedTuple):
    id: str
    reference: str  # the reference the order was sent with
    cases: int


class Supplier:
    """The supplier's ordering system; production passes the real client, tests a fake."""

    def order(self, sku: str, cases: int, reference: str) -> None:
        """Orders whole cases. A reference it has already seen is not ordered again.

        Raises SupplierDown.
        """
        raise NotImplementedError

    def deliveries(self, day: str, page: int, per_page: int) -> List[DeliveryLine]:
        """One page of the lines unloaded at our dock on a Denver day, in a fixed order.

        Pages start at 1, and a page past the end is empty. The supplier gives at most 50 lines a
        page, whatever `per_page` asks for. Raises SupplierDown.
        """
        raise NotImplementedError
