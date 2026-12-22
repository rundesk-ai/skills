from datetime import datetime, timedelta

from . import catalog, pricing, slots
from .models import Customer
from .money import pounds
from .store import Store

DAYS_SHOWN = 7


def shelf() -> str:
    return "\n".join(f"{b.sku:<8}{b.name:<16}{pounds(b.price)}" for b in catalog.BOUQUETS.values())


def basket_page(customer: Customer, basket: dict[str, int]) -> str:
    """The basket as the customer sees it before giving an address."""
    goods = pricing.goods_total(basket)
    lines = [catalog.basket_lines(basket), f"Flowers {pounds(goods)}"]
    saving = pricing.loyalty_discount(customer, goods)
    if saving:
        lines.append(f"Regular customer discount -{pounds(saving)}")
    to_go = 50_00 - goods
    if to_go > 0:
        lines.append(f"Spend {pounds(to_go)} more and delivery is free")
    else:
        lines.append("Delivery is free")
    return "\n".join(lines)


def slot_picker(store: Store, now: datetime) -> str:
    """The coming week's days that still have room, with their open slots."""
    lines = []
    for offset in range(DAYS_SHOWN):
        day = now.date() + timedelta(days=offset)
        free = slots.open_slots(day, now, store.booked_on(day))
        if free:
            lines.append(f"{day.isoformat()}  {', '.join(free)}")
    return "\n".join(lines)
