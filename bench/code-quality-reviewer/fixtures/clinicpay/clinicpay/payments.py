import sqlite3
from datetime import date
from typing import Dict

from . import invoices
from .errors import AccountError


def receive(conn: sqlite3.Connection, owner_id: int, cents: int, method: str, today: date) -> int:
    """Takes a payment, in full or in part, puts it toward the owner's oldest invoices first, and
    returns the receipt's id."""
    unpaid = invoices.unpaid(conn, owner_id)
    if cents > sum(invoice["due_cents"] for invoice in unpaid):
        raise AccountError("This is more than the owner is asked for.")
    with conn:
        receipt_id = conn.execute(
            "INSERT INTO receipts (owner_id, method, cents, received_on) VALUES (?, ?, ?, ?)",
            (owner_id, method, cents, today.isoformat())).lastrowid
        left = cents
        for invoice in unpaid:
            share = min(left, invoice["due_cents"])
            conn.execute("INSERT INTO allocations (receipt_id, invoice_id, cents) VALUES (?, ?, ?)",
                         (receipt_id, invoice["invoice_id"], share))
            left -= share
            if left == 0:
                break
    return receipt_id


def bounce(conn: sqlite3.Connection, receipt_id: int, today: date) -> None:
    """Records that the bank returned a check, so its invoices are owed again."""
    with conn:
        bounced = conn.execute("UPDATE receipts SET bounced_on = ? WHERE id = ?"
                               " AND method = 'check' AND bounced_on IS NULL",
                               (today.isoformat(), receipt_id)).rowcount
    if not bounced:
        raise AccountError("Only a check that has not bounced yet can bounce.")


def day_book(conn: sqlite3.Connection, day: date) -> Dict[str, int]:
    """The cents that came over the desk on a day under each method, to count the drawer against."""
    rows = conn.execute("SELECT method, SUM(cents) AS cents FROM receipts WHERE received_on = ?"
                        " GROUP BY method", (day.isoformat(),))
    return {"cash": 0, "card": 0, "check": 0, **{row["method"]: row["cents"] for row in rows}}
