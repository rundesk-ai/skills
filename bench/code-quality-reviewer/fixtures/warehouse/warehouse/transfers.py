import sqlite3
from typing import List

from .db import StockError, product
from .stock import record

TRANSIT = "TRANSIT"


def send(conn: sqlite3.Connection, sku: str, source: str, target: str, units: int, at: str) -> int:
    """Loads stock on the truck to the other building and returns the transfer's id."""
    if units < 1:
        raise StockError("Send at least one unit.")
    product(conn, sku)
    with conn:
        transfer_id = conn.execute(
            "INSERT INTO transfers (sku, to_location, units, sent_at) VALUES (?, ?, ?, ?)",
            (sku, target, units, at)).lastrowid
        record(conn, at, sku, source, -units, "transfer", str(transfer_id))
        record(conn, at, sku, TRANSIT, units, "transfer", str(transfer_id))
    return transfer_id


def receive(conn: sqlite3.Connection, transfer_id: int, units: int, at: str) -> int:
    """Unloads a transfer and returns how many units did not arrive.

    The whole load leaves the truck, whatever was unloaded, so a loss is off the books at once.
    """
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        transfer = conn.execute("SELECT * FROM transfers WHERE id = ?", (transfer_id,)).fetchone()
        if transfer is None or transfer["received_at"]:
            raise StockError(f"Transfer {transfer_id} is not on its way.")
        if not 0 <= units <= transfer["units"]:
            raise StockError(f"Transfer {transfer_id} holds {transfer['units']} units.")
        conn.execute("UPDATE transfers SET received_at = ?, received_units = ? WHERE id = ?",
                     (at, units, transfer_id))
        ref = str(transfer_id)
        record(conn, at, transfer["sku"], TRANSIT, -transfer["units"], "transfer", ref)
        if units:
            record(conn, at, transfer["sku"], transfer["to_location"], units, "transfer", ref)
    return transfer["units"] - units


def waiting_since(conn: sqlite3.Connection, before: str) -> List[sqlite3.Row]:
    """Transfers sent before a moment and not received yet, the oldest first."""
    return conn.execute("SELECT * FROM transfers WHERE received_at IS NULL AND sent_at < ?"
                        " ORDER BY sent_at, id", (before,)).fetchall()
