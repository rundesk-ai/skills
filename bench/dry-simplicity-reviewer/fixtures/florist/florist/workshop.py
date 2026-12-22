from collections import Counter, defaultdict
from typing import Iterable

from . import catalog, emails, slots
from .models import Order

# One stem in ten arrives bruised or breaks on the bench.
BREAKAGE = 10


def stems_to_buy(orders: Iterable[Order]) -> dict[str, int]:
    """The stems the market run must bring back for `orders`, spares included."""
    needed: Counter = Counter()
    for order in orders:
        for sku, quantity in order.basket.items():
            for stem, count in catalog.find(sku).stems.items():
                needed[stem] += count * quantity
    # A part of a stem cannot be bought, so the spares round up.
    return {stem: count + -(-count // BREAKAGE) for stem, count in sorted(needed.items())}


def worksheet(order: Order) -> str:
    """The slip the florist works from, which travels with the bouquet."""
    return emails.fill("worksheet", order=order, items=catalog.basket_lines(order.basket))


def _round(postcode: str) -> str:
    """The driver's name for the part of town, such as BS3 for "BS3 4QT"."""
    return postcode.upper().replace(" ", "")[:-3]


def run_sheet(orders: Iterable[Order]) -> str:
    """The driver's stops by slot, with the stops of one area next to each other."""
    stops: dict[str, list[Order]] = defaultdict(list)
    for order in orders:
        stops[order.slot].append(order)
    lines = []
    for slot in slots.SLOT_STARTS:
        for order in sorted(stops[slot], key=lambda o: (_round(o.postcode), o.id)):
            area = _round(order.postcode)
            note = f"  ({order.driver_note})" if order.driver_note else ""
            lines.append(f"{slot:<10}{area:<5}{order.id}  {order.address}, {order.postcode}{note}")
    return "\n".join(lines)
