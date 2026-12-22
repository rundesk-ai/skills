import sqlite3
from datetime import date
from typing import List, NamedTuple, Sequence

VAT_PERCENT = 20


class Line(NamedTuple):
    description: str
    quantity: int
    unit_cents: int


def issue(conn: sqlite3.Connection, pet_id: int, lines: Sequence[Line], today: date) -> int:
    """Writes the invoice for one visit and returns its id."""
    with conn:
        invoice_id = conn.execute(
            "INSERT INTO invoices (pet_id, issued_on, total_cents) VALUES (?, ?, ?)",
            (pet_id, today.isoformat(), total_cents(lines))).lastrowid
        conn.executemany(
            "INSERT INTO invoice_lines (invoice_id, description, quantity, unit_cents)"
            " VALUES (?, ?, ?, ?)",
            [(invoice_id, *line) for line in lines])
    return invoice_id


def total_cents(lines: Sequence[Line]) -> int:
    """The lines' net sum with VAT."""
    net = sum(line.quantity * line.unit_cents for line in lines)
    return net + (net * VAT_PERCENT + 50) // 100


def due_cents(conn: sqlite3.Connection, invoice_id: int) -> int:
    """What the owner is asked for on this invoice today."""
    return conn.execute("SELECT due_cents FROM owner_shares WHERE invoice_id = ?",
                        (invoice_id,)).fetchone()["due_cents"]


def unpaid(conn: sqlite3.Connection, owner_id: int) -> List[sqlite3.Row]:
    """The invoices the owner still owes a share of, oldest first."""
    return conn.execute("SELECT * FROM owner_shares WHERE owner_id = ? AND due_cents > 0"
                        " ORDER BY issued_on, invoice_id", (owner_id,)).fetchall()
