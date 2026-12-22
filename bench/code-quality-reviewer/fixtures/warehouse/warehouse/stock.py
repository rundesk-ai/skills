import sqlite3
from typing import Dict, List, Optional

from .db import StockError, product


def record(conn: sqlite3.Connection, at: str, sku: str, location: str, units: int, reason: str,
           ref: str) -> None:
    """Writes one movement, inside the caller's transaction.

    `units` is what the location gains: positive for stock coming in, negative for stock going out.
    """
    conn.execute("INSERT INTO movements (at, sku, location, units, reason, ref)"
                 " VALUES (?, ?, ?, ?, ?, ?)", (at, sku, location, units, reason, ref))


def on_hand(conn: sqlite3.Connection, sku: str, location: Optional[str] = None) -> int:
    """The units of a product at one location, or everywhere, on the dock and the truck included."""
    query, values = "SELECT COALESCE(SUM(units), 0) FROM movements WHERE sku = ?", [sku]
    if location is not None:
        query, values = query + " AND location = ?", [sku, location]
    return conn.execute(query, values).fetchone()[0]


def at_location(conn: sqlite3.Connection, location: str) -> Dict[str, int]:
    """The units of each product the records show at a location, leaving out those at zero."""
    rows = conn.execute("SELECT sku, SUM(units) AS units FROM movements WHERE location = ?"
                        " GROUP BY sku HAVING SUM(units) != 0", (location,))
    return {row["sku"]: row["units"] for row in rows}


def move(conn: sqlite3.Connection, sku: str, source: str, target: str, units: int, at: str) -> None:
    """Moves stock inside one building, such as from the dock to its shelf."""
    if units < 1:
        raise StockError("Move at least one unit.")
    product(conn, sku)
    with conn:
        record(conn, at, sku, source, -units, "move", target)
        record(conn, at, sku, target, units, "move", source)


def ship(conn: sqlite3.Connection, order: str, lines: List[dict], at: str) -> int:
    """Takes a customer order's lines off their shelves and returns the units shipped."""
    if any(line["units"] < 1 for line in lines):
        raise StockError("Ship at least one unit of each line.")
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        if conn.execute("SELECT 1 FROM movements WHERE reason = 'ship' AND ref = ?",
                        (order,)).fetchone():
            raise StockError(f"Order {order} has already shipped.")
        for line in lines:
            product(conn, line["sku"])
            record(conn, at, line["sku"], line["location"], -line["units"], "ship", order)
    return sum(line["units"] for line in lines)


def shipped_on(conn: sqlite3.Connection, day: str) -> int:
    """The units that left for customers on a day."""
    return -conn.execute("SELECT COALESCE(SUM(units), 0) FROM movements"
                         " WHERE reason = 'ship' AND substr(at, 1, 10) = ?", (day,)).fetchone()[0]
