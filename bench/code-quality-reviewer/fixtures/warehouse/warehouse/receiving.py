import sqlite3
from typing import Iterator

from .clock import days_after
from .db import product
from .stock import record
from .supplier import DeliveryLine, Supplier

DOCK = "DOCK"
PAGE_SIZE = 100


def receive_deliveries(conn: sqlite3.Connection, supplier: Supplier, today: str, at: str) -> int:
    """Puts everything delivered since the last run on the dock; returns the cases received.

    A day counts as done once all its lines are in, so a run the supplier cut short is made up for
    by the next one. A line that is already in is passed over.
    """
    done = conn.execute("SELECT day FROM progress WHERE name = 'deliveries'").fetchone()
    days = days_after(done["day"], today) if done else [today]
    cases = 0
    for day in days:
        for line in _lines(supplier, day):
            cases += _receive(conn, line, day, at)
        with conn:
            conn.execute("INSERT OR REPLACE INTO progress VALUES ('deliveries', ?)", (day,))
    return cases


def _lines(supplier: Supplier, day: str) -> Iterator[DeliveryLine]:
    """Every line of a day's deliveries, page by page."""
    page = 1
    while True:
        lines = supplier.deliveries(day, page, PAGE_SIZE)
        yield from lines
        if len(lines) < PAGE_SIZE:
            return
        page += 1


def _receive(conn: sqlite3.Connection, line: DeliveryLine, day: str, at: str) -> int:
    order_id = int(line.reference[len("po-"):])
    with conn:
        added = conn.execute("INSERT OR IGNORE INTO deliveries VALUES (?, ?, ?, ?)",
                             (line.id, order_id, line.cases, day)).rowcount
        if not added:
            return 0
        order = conn.execute("SELECT * FROM purchase_orders WHERE id = ?", (order_id,)).fetchone()
        units = line.cases * product(conn, order["sku"])["case_size"]
        record(conn, at, order["sku"], DOCK, units, "delivery", line.id)
        conn.execute("UPDATE purchase_orders SET received_cases = received_cases + ? WHERE id = ?",
                     (line.cases, order_id))
    return line.cases
