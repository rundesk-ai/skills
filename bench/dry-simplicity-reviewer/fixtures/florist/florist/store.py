import json
import os
from collections import Counter
from dataclasses import asdict
from datetime import date, datetime
from pathlib import Path

from .models import Customer, Occasion, Order


class Store:
    """The shop's customers and orders, kept in memory and saved as one JSON file."""

    def __init__(self) -> None:
        self.customers: dict[int, Customer] = {}
        self.orders: dict[int, Order] = {}

    def next_order_id(self) -> int:
        return max(self.orders, default=1000) + 1

    def to_deliver(self, day: date) -> list[Order]:
        return [o for o in self.orders.values() if o.day == day and o.status == "booked"]

    def booked_on(self, day: date) -> Counter:
        """How many orders each slot on `day` holds."""
        return Counter(order.slot for order in self.to_deliver(day))


def _order_to_row(order: Order) -> dict:
    row = asdict(order)
    row["day"] = order.day.isoformat()
    row["delivered_at"] = order.delivered_at.isoformat() if order.delivered_at else None
    return row


def _order_from_row(row: dict) -> Order:
    order = Order(**row)
    order.day = date.fromisoformat(row["day"])
    order.delivered_at = datetime.fromisoformat(row["delivered_at"]) if row["delivered_at"] else None
    return order


def _customer_to_row(customer: Customer) -> dict:
    row = asdict(customer)
    for occasion in row["occasions"]:
        sent = occasion["reminded_for"]
        occasion["reminded_for"] = sent.isoformat() if sent else None
    return row


def _customer_from_row(row: dict) -> Customer:
    customer = Customer(**row)
    customer.occasions = [Occasion(**occasion) for occasion in row["occasions"]]
    for occasion in customer.occasions:
        if occasion.reminded_for:
            occasion.reminded_for = date.fromisoformat(occasion.reminded_for)
    return customer


def load(path: Path) -> Store:
    raw = json.loads(path.read_text(encoding="utf-8"))
    store = Store()
    store.customers = {row["id"]: _customer_from_row(row) for row in raw["customers"]}
    store.orders = {row["id"]: _order_from_row(row) for row in raw["orders"]}
    return store


def save(store: Store, path: Path) -> None:
    raw = {
        "customers": [_customer_to_row(customer) for customer in store.customers.values()],
        "orders": [_order_to_row(order) for order in store.orders.values()],
    }
    # Written beside the file and then swapped in, so a crash never leaves half an order book.
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(raw, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(temporary, path)
