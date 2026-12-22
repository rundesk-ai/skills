import sqlite3
from typing import List

from .stock import on_hand
from .supplier import Supplier


def on_order(conn: sqlite3.Connection, sku: str) -> int:
    """How much of a product the supplier has yet to deliver, orders not sent yet included."""
    return conn.execute("SELECT COALESCE(SUM(MAX(cases - received_cases, 0)), 0)"
                        " FROM purchase_orders WHERE sku = ?", (sku,)).fetchone()[0]


def place_orders(conn: sqlite3.Connection, at: str) -> List[int]:
    """Writes an order for each product that is running low and returns the orders' ids."""
    placed = []
    for item in conn.execute("SELECT * FROM products ORDER BY sku").fetchall():
        expected = on_hand(conn, item["sku"]) + on_order(conn, item["sku"])
        if expected >= item["reorder_point"]:
            continue
        cases = -(-(item["target"] - expected) // item["case_size"])
        with conn:
            placed.append(conn.execute(
                "INSERT INTO purchase_orders (sku, cases, placed_at) VALUES (?, ?, ?)",
                (item["sku"], cases, at)).lastrowid)
    return placed


def send_orders(conn: sqlite3.Connection, supplier: Supplier, at: str) -> int:
    """Sends the orders the supplier does not have yet and returns how many went out."""
    unsent = conn.execute("SELECT * FROM purchase_orders WHERE sent_at IS NULL ORDER BY id").fetchall()
    for order in unsent:
        supplier.order(order["sku"], order["cases"], f"po-{order['id']}")
        with conn:
            conn.execute("UPDATE purchase_orders SET sent_at = ? WHERE id = ?", (at, order["id"]))
    return len(unsent)
