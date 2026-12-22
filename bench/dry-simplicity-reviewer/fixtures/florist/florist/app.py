import argparse
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Callable

from . import catalog, emails, orders, pricing, reminders, slots, store, storefront, workshop
from .money import pounds

# Mistakes the person at the screen can put right; anything else is ours and should be seen.
CUSTOMER_ERRORS = (
    catalog.UnknownBouquet,
    orders.OrderError,
    pricing.NotServed,
    slots.SlotUnavailable,
)


def _basket(items: list[str]) -> dict[str, int]:
    """Reads "meadow=2 posy" into {"meadow": 2, "posy": 1}."""
    basket: dict[str, int] = {}
    for item in items:
        sku, _, quantity = item.partition("=")
        basket[sku] = basket.get(sku, 0) + int(quantity or 1)
    return basket


def show_shelf(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    return f"{storefront.shelf()}\n\n{storefront.slot_picker(shop, now)}"


def show_basket(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    return storefront.basket_page(shop.customers[args.customer], _basket(args.items))


def place(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    customer = shop.customers[args.customer]
    order = orders.place(
        shop,
        customer,
        _basket(args.items),
        args.postcode,
        args.address,
        args.day,
        args.slot,
        now,
        ribbon=args.ribbon,
        card_message=args.card,
        driver_note=args.note,
    )
    return emails.confirmation(customer, order)


def move(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    order = shop.orders[args.order]
    orders.move(shop, order, args.day, args.slot, now)
    return emails.confirmation(shop.customers[order.customer_id], order)


def cancel(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    order = shop.orders[args.order]
    orders.cancel(order, now)
    return emails.cancelled(shop.customers[order.customer_id], order)


def delivered(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    order = shop.orders[args.order]
    orders.mark_delivered(order, shop.customers[order.customer_id], now)
    return f"order {order.id} delivered"


def damaged(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    order = shop.orders[args.order]
    orders.claim_damage(order, now)
    return f"order {order.id}: pay {pounds(order.refunded)} back"


def papers(shop: store.Store, args: argparse.Namespace, now: datetime) -> str:
    """What to buy, what to make, where to drive and whom to remind today.

    Printed at opening, and again once same-day orders have closed.
    """
    today = shop.to_deliver(now.date())
    parts = [f"{count} {stem}" for stem, count in workshop.stems_to_buy(today).items()]
    parts += [workshop.worksheet(order) for order in today]
    parts.append(workshop.run_sheet(today))
    for address, text in reminders.take_due(shop.customers.values(), now.date()):
        parts.append(f"To: {address}\n{text}")
    return "\n".join(parts)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="florist")
    parser.add_argument("file", type=Path)
    commands = parser.add_subparsers(dest="command", required=True)

    def command(run: Callable, *arguments: str) -> argparse.ArgumentParser:
        sub = commands.add_parser(run.__name__.removeprefix("show_"))
        sub.set_defaults(run=run)
        if "customer" in arguments:
            sub.add_argument("customer", type=int)
        if "order" in arguments:
            sub.add_argument("order", type=int)
        if "slot" in arguments:
            sub.add_argument("day", type=date.fromisoformat)
            sub.add_argument("slot", choices=slots.SLOT_STARTS)
        return sub

    command(show_shelf)
    command(show_basket, "customer").add_argument("items", nargs="+")
    placing = command(place, "customer", "slot")
    placing.add_argument("postcode")
    placing.add_argument("address")
    placing.add_argument("items", nargs="+")
    placing.add_argument("--ribbon", default="natural")
    placing.add_argument("--card", default="")
    placing.add_argument("--note", default="")
    command(move, "order", "slot")
    command(cancel, "order")
    command(delivered, "order")
    command(damaged, "order")
    command(papers)
    return parser


def main(argv: list[str], now: datetime) -> int:
    args = _parser().parse_args(argv)
    shop = store.load(args.file)
    try:
        print(args.run(shop, args, now))
    except CUSTOMER_ERRORS as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 1
    store.save(shop, args.file)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], datetime.now()))
