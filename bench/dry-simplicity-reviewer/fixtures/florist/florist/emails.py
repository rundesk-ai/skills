from datetime import date, timedelta
from pathlib import Path

from . import catalog
from .models import Customer, Occasion, Order
from .money import pounds

TEMPLATES = Path(__file__).parent / "templates"


def fill(template: str, **values: object) -> str:
    return (TEMPLATES / f"{template}.txt").read_text(encoding="utf-8").format(**values)


def confirmation(customer: Customer, order: Order) -> str:
    return fill(
        "confirmation",
        customer=customer,
        order=order,
        items=catalog.basket_lines(order.basket),
        paid=pounds(order.paid),
        free_until=order.day - timedelta(days=1),
    )


def cancelled(customer: Customer, order: Order) -> str:
    return fill("cancelled", customer=customer, order=order, refund=pounds(order.refunded))


def reminder(customer: Customer, occasion: Occasion, falls_on: date) -> str:
    return fill("reminder", customer=customer, occasion=occasion, falls_on=falls_on)
