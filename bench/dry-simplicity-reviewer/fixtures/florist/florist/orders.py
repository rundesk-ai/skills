from datetime import date, datetime, timedelta

from . import pricing, slots
from .models import Customer, Order
from .money import percent_of
from .store import Store

FULL_REFUND_NOTICE = timedelta(hours=24)
LATE_REFUND_BP = 5_000

# The growers pay for damaged flowers reported within this time of delivery.
CLAIM_WINDOW = timedelta(hours=24)

CARD_MESSAGE_LIMIT = 200


class OrderError(Exception):
    """Something the customer asked for that the order's state or the shop's terms do not allow."""


def clean_card_message(text: str) -> str:
    """The message as it is printed on the card: the customer's own line breaks are kept."""
    lines = [" ".join(line.split()) for line in text.strip().splitlines()]
    message = "\n".join(lines)
    if len(message) > CARD_MESSAGE_LIMIT:
        raise OrderError(f"a card holds {CARD_MESSAGE_LIMIT} characters")
    return message


def clean_driver_note(text: str) -> str:
    """The note as it fits the run sheet, which has one line per stop."""
    return " ".join(text.split())


def place(
    store: Store,
    customer: Customer,
    basket: dict[str, int],
    postcode: str,
    address: str,
    day: date,
    slot: str,
    now: datetime,
    ribbon: str = "natural",
    card_message: str = "",
    driver_note: str = "",
) -> Order:
    if not basket or min(basket.values()) < 1:
        raise OrderError("the basket is empty")
    if slot not in slots.open_slots(day, now, store.booked_on(day)):
        raise slots.SlotUnavailable(f"{day:%A %d %B}, {slot}")
    order = Order(
        id=store.next_order_id(),
        customer_id=customer.id,
        basket=basket,
        postcode=postcode,
        address=address,
        day=day,
        slot=slot,
        paid=pricing.total(customer, basket, postcode),
        ribbon=ribbon,
        card_message=clean_card_message(card_message),
        driver_note=clean_driver_note(driver_note),
    )
    store.orders[order.id] = order
    return order


def _require_upcoming(order: Order, now: datetime) -> None:
    if order.status != "booked" or now >= order.starts_at:
        raise OrderError(f"order {order.id} can no longer be changed")


def move(store: Store, order: Order, day: date, slot: str, now: datetime) -> None:
    """Moves a booked order to another delivery slot at no charge."""
    _require_upcoming(order, now)
    too_late = day == now.date() and now.hour >= 14
    full = store.booked_on(day)[slot] >= slots.VAN_CAPACITY
    if too_late or full or day.isoweekday() == 7 or slots.starts_at(day, slot) <= now:
        raise slots.SlotUnavailable(f"{day:%A %d %B}, {slot}")
    order.day = day
    order.slot = slot


def cancel(order: Order, now: datetime) -> None:
    """Cancels a booked order and records what is paid back."""
    _require_upcoming(order, now)
    if order.starts_at - now >= FULL_REFUND_NOTICE:
        order.refunded = order.paid
    else:
        order.refunded = percent_of(order.paid, LATE_REFUND_BP)
    order.status = "cancelled"


def mark_delivered(order: Order, customer: Customer, now: datetime) -> None:
    if order.status != "booked":
        raise OrderError(f"order {order.id} is {order.status}")
    order.status = "delivered"
    order.delivered_at = now
    customer.orders_delivered += 1


def claim_damage(order: Order, now: datetime) -> None:
    """Settles flowers that arrived damaged and records what is paid back."""
    if order.status != "delivered":
        raise OrderError(f"order {order.id} is {order.status}")
    if now - order.delivered_at > CLAIM_WINDOW:
        raise OrderError("it is too late to report damage for this order")
    order.refunded = order.paid
    order.status = "claimed"
