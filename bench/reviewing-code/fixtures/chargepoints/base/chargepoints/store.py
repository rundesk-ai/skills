import sqlite3
from typing import Dict

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (id INTEGER PRIMARY KEY AUTOINCREMENT, card TEXT NOT NULL,
                                     watt_hours INTEGER NOT NULL, cents_per_kwh INTEGER NOT NULL,
                                     paid_cents INTEGER, receipt TEXT);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get(conn: sqlite3.Connection, session_id: int) -> Dict:
    return dict(conn.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone())


def mark_paid(conn: sqlite3.Connection, session_id: int, cents: int, receipt: str) -> None:
    with conn:
        conn.execute("UPDATE sessions SET paid_cents = ?, receipt = ? WHERE id = ?",
                     (cents, receipt, session_id))
