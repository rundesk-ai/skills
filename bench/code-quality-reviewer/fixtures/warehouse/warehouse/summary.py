import sqlite3
from datetime import datetime, timedelta

from . import counts, reorder, stock, transfers
from .clock import bounds, day_of, stamp

FULL_RATE_UNITS = 3000
FULL_RATE_CENTS = 40
LOWER_RATE_CENTS = 25
LATE_TRANSFER = timedelta(days=2)


def handling_fee(units: int) -> int:
    """What the brand pays in cents for the units shipped in one day."""
    full = min(units, FULL_RATE_UNITS)
    return full * FULL_RATE_CENTS + (units - full) * LOWER_RATE_CENTS


def daily(conn: sqlite3.Connection, now: datetime) -> dict:
    """The figures for the day that is ending, with stock as it stands at `now`."""
    day = day_of(now)
    start, end = bounds(day)
    shipped = stock.shipped_on(conn, day)
    products = conn.execute("SELECT * FROM products ORDER BY sku").fetchall()
    units = {item["sku"]: stock.on_hand(conn, item["sku"]) for item in products}
    received = conn.execute("SELECT COALESCE(SUM(cases), 0) FROM deliveries WHERE day = ?",
                            (day,)).fetchone()[0]
    return {
        "day": day,
        "shipped_units": shipped,
        "handling_cents": handling_fee(shipped),
        "received_cases": received,
        "missing_units": counts.missing_between(conn, start, end),
        "stock_value_cents": sum(units[item["sku"]] * item["case_cents"] for item in products),
        "sold_out": [{"sku": item["sku"], "name": item["name"],
                      "cases_coming": reorder.on_order(conn, item["sku"])}
                     for item in products if units[item["sku"]] <= 0],
        "late_transfers": [row["id"] for row in
                           transfers.waiting_since(conn, stamp(now - LATE_TRANSFER))],
    }


def as_text(figures: dict) -> str:
    """The summary as the brand reads it."""
    lines = [
        f"Warehouse summary for {figures['day']}",
        f"Shipped: {figures['shipped_units']:,} units, handling {_dollars(figures['handling_cents'])}",
        f"Received: {figures['received_cases']:,} cases",
        f"Missing in counts: {figures['missing_units']:,} units",
        f"Stock at cost: {_dollars(figures['stock_value_cents'])}",
    ]
    lines += [f"Sold out: {item['name']} ({item['sku']}), {item['cases_coming']:,} cases coming"
              for item in figures["sold_out"]]
    if figures["late_transfers"]:
        late = ", ".join(map(str, figures["late_transfers"]))
        lines.append(f"On the truck for over {LATE_TRANSFER.days} days: transfer {late}")
    return "\n".join(lines)


def _dollars(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    return f"{sign}${abs(cents) // 100:,}.{abs(cents) % 100:02d}"
