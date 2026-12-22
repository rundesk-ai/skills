import sqlite3
from datetime import date, timedelta
from typing import List, NamedTuple

from .wording import euros, treatment


class Entry(NamedTuple):
    day: str
    text: str
    cents: int  # above zero for an invoice, below zero for money received


class Statement(NamedTuple):
    opening_cents: int
    entries: List[Entry]
    closing_cents: int


def build(conn: sqlite3.Connection, owner_id: int, year: int, month: int) -> Statement:
    """The owner's account for one month, with the balance carried in and the balance at the end."""
    first = date(year, month, 1)
    next_first = (first + timedelta(days=31)).replace(day=1)
    history = _entries(conn, owner_id, next_first)
    opening = sum(entry.cents for entry in history if entry.day < first.isoformat())
    entries = [entry for entry in history if entry.day >= first.isoformat()]
    return Statement(opening, entries, opening + sum(entry.cents for entry in entries))


def as_text(statement: Statement) -> str:
    """The statement as the desk prints it."""
    rows = [("", "Brought forward", statement.opening_cents), *statement.entries,
            ("", "Balance", statement.closing_cents)]
    return "\n".join(f"{day:<12}{text:<40}{euros(cents):>12}" for day, text, cents in rows)


def _entries(conn: sqlite3.Connection, owner_id: int, before: date) -> List[Entry]:
    """Everything on the owner's account dated before `before`, oldest first."""
    until = {"owner": owner_id, "before": before.isoformat()}
    invoices = conn.execute(
        "SELECT invoices.*, pets.name, pets.died_on FROM invoices"
        " JOIN pets ON pets.id = invoices.pet_id"
        " WHERE pets.owner_id = :owner AND invoices.issued_on < :before ORDER BY invoices.id",
        until)
    entries = [Entry(row["issued_on"], treatment(row["name"], row["died_on"]), row["total_cents"])
               for row in invoices]
    receipts = conn.execute(
        "SELECT * FROM receipts WHERE owner_id = :owner AND received_on < :before ORDER BY id",
        until)
    entries += [Entry(row["received_on"], f"Received by {row['method']}, thank you", -row["cents"])
                for row in receipts]
    remittances = conn.execute(
        "SELECT remittances.paid_on, remittances.cents FROM remittances"
        " JOIN claims ON claims.id = remittances.claim_id"
        " JOIN invoices ON invoices.id = claims.invoice_id"
        " JOIN pets ON pets.id = invoices.pet_id"
        " WHERE pets.owner_id = :owner AND remittances.paid_on < :before AND remittances.cents > 0"
        " ORDER BY remittances.paid_on, remittances.id", until)
    entries += [Entry(row["paid_on"], "Received from your insurer", -row["cents"])
                for row in remittances]
    return sorted(entries, key=lambda entry: entry.day)
