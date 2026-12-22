from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional

from . import slots

LOYAL_AFTER = 5


@dataclass
class Occasion:
    """A birthday or anniversary the customer asked to be reminded of."""

    label: str
    month: int
    day: int
    reminded_for: Optional[date] = None


@dataclass
class Customer:
    id: int
    name: str
    email: str
    orders_delivered: int = 0
    occasions: list[Occasion] = field(default_factory=list)

    @property
    def is_loyal(self) -> bool:
        return self.orders_delivered >= LOYAL_AFTER


@dataclass
class Order:
    id: int
    customer_id: int
    basket: dict[str, int]
    postcode: str
    address: str
    day: date
    slot: str
    paid: int
    ribbon: str = "natural"
    card_message: str = ""
    driver_note: str = ""
    status: str = "booked"
    delivered_at: Optional[datetime] = None
    refunded: int = 0

    @property
    def starts_at(self) -> datetime:
        return slots.starts_at(self.day, self.slot)
