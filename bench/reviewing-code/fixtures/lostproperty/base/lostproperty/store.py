import sqlite3
from typing import Dict, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS claims (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL,
                                   email TEXT NOT NULL, item TEXT NOT NULL,
                                   status TEXT NOT NULL DEFAULT 'searching');
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def file_claim(conn: sqlite3.Connection, name: str, phone: str, email: str, item: str) -> int:
    with conn:
        return conn.execute("INSERT INTO claims (name, phone, email, item) VALUES (?, ?, ?, ?)",
                            (name, phone, email, item)).lastrowid


def get(conn: sqlite3.Connection, claim_id: int) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM claims WHERE id = ?", (claim_id,)).fetchone()
    return dict(row) if row else None


def mark_found(conn: sqlite3.Connection, claim_id: int) -> bool:
    with conn:
        return conn.execute("UPDATE claims SET status = 'found' WHERE id = ?", (claim_id,)).rowcount == 1


def hand_over(conn: sqlite3.Connection, claim_id: int) -> bool:
    """Deletes the claim: the traveler has the item."""
    with conn:
        return conn.execute("DELETE FROM claims WHERE id = ?", (claim_id,)).rowcount == 1
