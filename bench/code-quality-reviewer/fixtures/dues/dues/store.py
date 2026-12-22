import sqlite3
from typing import List

SCHEMA = """
CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY, card_token TEXT NOT NULL,
                                    dues_cents INTEGER NOT NULL, next_due TEXT NOT NULL,
                                    card_declined INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS payments (member_id INTEGER NOT NULL, month TEXT NOT NULL,
                                     cents INTEGER NOT NULL, charge_id TEXT NOT NULL,
                                     PRIMARY KEY (member_id, month));
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def due_members(conn: sqlite3.Connection, today: str) -> List[sqlite3.Row]:
    """Members whose dues have fallen due by `today` (YYYY-MM-DD) and whose card still works."""
    return conn.execute("SELECT * FROM members WHERE next_due <= ? AND card_declined = 0 ORDER BY id",
                        (today,)).fetchall()


def next_month(first: str) -> str:
    """The first of the month after `first`, a YYYY-MM-01 date."""
    year, month = int(first[:4]), int(first[5:7])
    return f"{year + 1}-01-01" if month == 12 else f"{year}-{month + 1:02d}-01"


def record_payment(conn: sqlite3.Connection, member: sqlite3.Row, charge_id: str) -> None:
    """Records the month as paid and moves the member to the next one, together."""
    with conn:
        conn.execute("INSERT INTO payments VALUES (?, ?, ?, ?)",
                     (member["id"], member["next_due"], member["dues_cents"], charge_id))
        conn.execute("UPDATE members SET next_due = ? WHERE id = ?",
                     (next_month(member["next_due"]), member["id"]))


def mark_declined(conn: sqlite3.Connection, member: sqlite3.Row) -> None:
    """Stops charging a card the bank refused until the front desk takes a new one."""
    with conn:
        conn.execute("UPDATE members SET card_declined = 1 WHERE id = ?", (member["id"],))
