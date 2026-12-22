"""Payments from families, and who is late."""

import sqlite3
from datetime import date, timedelta
from typing import Dict, List

from tuition.fees import Installment, unpaid
from tuition.store import enrollment

GRACE_DAYS = 7


def record(db: sqlite3.Connection, enrollment_id: int, reference: str, cents: int, received: date) -> bool:
    """Stores a payment; returns False when its reference is already stored."""
    with db:
        if db.execute("SELECT 1 FROM payments WHERE reference = ?", (reference,)).fetchone():
            return False
        db.execute("INSERT INTO payments (enrollment_id, reference, cents, received) VALUES (?, ?, ?, ?)",
                   (enrollment_id, reference, cents, received.isoformat()))
        return True


def paid(db: sqlite3.Connection, enrollment_id: int) -> int:
    row = db.execute("SELECT COALESCE(SUM(cents), 0) AS cents FROM payments WHERE enrollment_id = ?",
                     (enrollment_id,)).fetchone()
    return row["cents"]


def to_pay(db: sqlite3.Connection, enrollment_id: int) -> List[Installment]:
    """The unpaid part of each installment of an enrollment, the oldest first."""
    rows = db.execute("SELECT due, cents FROM installments WHERE enrollment_id = ?", (enrollment_id,))
    installments = [(date.fromisoformat(row["due"]), row["cents"]) for row in rows]
    return unpaid(installments, paid(db, enrollment_id))


def late(db: sqlite3.Connection, today: date) -> List[Dict]:
    """Enrollments with money due more than the grace period ago, and how much."""
    found = []
    for row in db.execute("SELECT id FROM enrollments WHERE status = 'enrolled' ORDER BY id").fetchall():
        cents = sum(cents for due, cents in to_pay(db, row["id"])
                    if today > due + timedelta(days=GRACE_DAYS))
        if cents:
            owing = enrollment(db, row["id"])
            found.append({"enrollment_id": row["id"], "family_id": owing["family_id"],
                          "child": owing["child"], "title": owing["title"], "cents": cents})
    return found


def handle_notification(db: sqlite3.Connection, event: Dict, today: date) -> Dict:
    """Answers the payment provider, which sends an event again until it gets this answer."""
    if event["type"] == "payment.succeeded":
        record(db, int(event["order"]), event["reference"], event["amount"], today)
    return {"received": event["reference"]}
