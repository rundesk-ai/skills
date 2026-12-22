import sqlite3
from typing import Dict

from .db import product
from .stock import at_location, record


def close_count(conn: sqlite3.Connection, location: str, counted: Dict[str, int],
                at: str) -> Dict[str, int]:
    """Closes the count of one shelf and brings the records in line with it.

    `counted` holds the units found of each product; one that is left out was not on the shelf.
    Returns the units missing of each product that was off, below zero where there were too many.
    """
    for sku in counted:
        product(conn, sku)
    differences = {}
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        expected = at_location(conn, location)
        for sku in sorted(expected.keys() | counted.keys()):
            missing = expected.get(sku, 0) - counted.get(sku, 0)
            count_id = conn.execute(
                "INSERT INTO counts (at, sku, location, expected, counted) VALUES (?, ?, ?, ?, ?)",
                (at, sku, location, expected.get(sku, 0), counted.get(sku, 0))).lastrowid
            if missing:
                record(conn, at, sku, location, missing, "count", str(count_id))
                differences[sku] = missing
    return differences


def missing_between(conn: sqlite3.Connection, start: str, end: str) -> int:
    """The units found missing by counts closed from `start` until `end`, less any found extra."""
    return conn.execute("SELECT COALESCE(SUM(expected - counted), 0) FROM counts"
                        " WHERE at >= ? AND at < ?", (start, end)).fetchone()[0]
