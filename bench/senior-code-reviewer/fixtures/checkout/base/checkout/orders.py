import sqlite3
from typing import Dict

SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, customer TEXT NOT NULL,
                                   total_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'open',
                                   charge_id TEXT);
"""


class NotFound(Exception):
    """No such order, or it belongs to another customer."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get_order(conn: sqlite3.Connection, customer: str, order_id: int) -> Dict:
    row = conn.execute("SELECT * FROM orders WHERE id = ? AND customer = ?",
                       (order_id, customer)).fetchone()
    if row is None:
        raise NotFound(order_id)
    return dict(row)
