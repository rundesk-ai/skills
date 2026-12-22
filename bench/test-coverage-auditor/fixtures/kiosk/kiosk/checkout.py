"""Paying for an order, and the day's paid orders."""

from dataclasses import dataclass
from datetime import datetime
from typing import Callable, List, Optional

from kiosk.discounts import Discount, LoyaltyCard, best_discount, update_card
from kiosk.menu import Menu
from kiosk.order import Line, Order


class CannotPay(Exception):
    """The order stays open; the message is shown on the screen."""


class CardDeclined(Exception):
    """Raised by the card terminal when the bank says no."""


@dataclass(frozen=True)
class Sale:
    number: int
    paid_at: datetime
    lines: List[Line]
    discount: Optional[Discount]
    total_cents: int


class Till:
    def __init__(self, menu: Menu, charge: Callable[[int], None]) -> None:
        self._menu = menu
        self._charge = charge
        self.sales: List[Sale] = []

    def pay(self, order: Order, now: datetime, card: Optional[LoyaltyCard] = None,
            is_staff: bool = False) -> Sale:
        """Charges the customer and records the sale. An order that comes to nothing needs no card."""
        if not order.lines:
            raise CannotPay("Your order is empty.")
        gone = [line.item.name for line in order.lines if self._menu.is_sold_out(line.item.name)]
        if gone:
            raise CannotPay(f"Sorry, we have just sold out of {gone[0]}. Please take it off your order.")

        discount = best_discount(order, now, card, is_staff)
        total = order.subtotal_cents - (discount.cents if discount else 0)
        if total > 0:
            try:
                self._charge(total)
            except CardDeclined as declined:
                raise CannotPay("Your card was declined. Please try another.") from declined

        sale = Sale(len(self.sales) + 1, now, order.lines, discount, total)
        self.sales.append(sale)
        if card is not None:
            update_card(card, order, discount)
        return sale
