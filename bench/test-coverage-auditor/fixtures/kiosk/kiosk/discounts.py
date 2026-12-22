"""The cafe's discounts. A customer gets the largest one that applies."""

from dataclasses import dataclass
from datetime import datetime, time
from typing import List, Optional

from kiosk.menu import HOT_DRINK, PASTRY
from kiosk.order import Line, Order

BREAKFAST_ENDS = time(11, 0)
BREAKFAST_CENTS = 150
STAFF_PERCENT = 20
STAMPS_FOR_A_DRINK = 9


@dataclass
class LoyaltyCard:
    """Collects a stamp for each paid order with a drink in it."""

    stamps: int = 0

    @property
    def is_full(self) -> bool:
        return self.stamps >= STAMPS_FOR_A_DRINK


@dataclass(frozen=True)
class Discount:
    label: str
    cents: int


def best_discount(order: Order, now: datetime, card: Optional[LoyaltyCard] = None,
                  is_staff: bool = False) -> Optional[Discount]:
    offers = [Discount("Breakfast deal", _breakfast_cents(order.lines, now))]
    if card is not None and card.is_full:
        offers.append(Discount("Free drink", _dearest_drink_cents(order.lines)))
    if is_staff:
        offers.append(Discount("Staff", round(order.subtotal_cents * STAFF_PERCENT / 100)))
    best = max(offers, key=lambda offer: offer.cents)
    return best if best.cents > 0 else None


def update_card(card: LoyaltyCard, order: Order, discount: Optional[Discount]) -> None:
    """Stamps the card for a paid order, or empties it when it paid for a drink."""
    if discount is not None and discount.label == "Free drink":
        card.stamps = 0
    elif any(line.item.is_drink for line in order.lines) and not card.is_full:
        card.stamps += 1


def _breakfast_cents(lines: List[Line], now: datetime) -> int:
    if now.time() >= BREAKFAST_ENDS:
        return 0
    pairs = min(_quantity(lines, HOT_DRINK), _quantity(lines, PASTRY))
    return pairs * BREAKFAST_CENTS


def _dearest_drink_cents(lines: List[Line]) -> int:
    return max((line.unit_cents for line in lines if line.item.is_drink), default=0)


def _quantity(lines: List[Line], kind: str) -> int:
    return sum(line.quantity for line in lines if line.item.kind == kind)
