"""The statements and reminders the office emails to families."""

import sqlite3
from datetime import date
from typing import List, Tuple

from tuition import payments
from tuition.store import enrollment


def statement(db: sqlite3.Connection, enrollment_id: int) -> str:
    """What an enrolled family has paid and has still to pay."""
    row = enrollment(db, enrollment_id)
    lines = [
        f"{row['child']}, {row['title']} ({row['term']})",
        f"Fee: {dollars(row['fee_cents'])}",
        f"Paid: {dollars(payments.paid(db, enrollment_id))}",
    ]
    remaining = payments.to_pay(db, enrollment_id)
    lines += [f"Due {due.isoformat()}: {dollars(cents)}" for due, cents in remaining]
    if not remaining:
        lines.append("Paid in full. Thank you.")
    return "\n".join(lines)


def reminders(db: sqlite3.Connection, today: date) -> List[Tuple[str, str]]:
    """An email address and text for each enrollment that is late."""
    letters = []
    for entry in payments.late(db, today):
        family = db.execute("SELECT * FROM families WHERE id = ?", (entry["family_id"],)).fetchone()
        text = f"{family['name']}, {dollars(entry['cents'])} is overdue for {entry['child']}'s {entry['title']}."
        letters.append((family["email"], text))
    return letters


def dollars(cents: int) -> str:
    return f"${cents / 100:,.2f}"
