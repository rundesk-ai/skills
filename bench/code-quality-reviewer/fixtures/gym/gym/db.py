import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    card_token TEXT NOT NULL,
    monthly_cents INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',   -- active, suspended or left
    credits INTEGER NOT NULL DEFAULT 0,
    joined_on TEXT NOT NULL,
    left_on TEXT,
    bill_day INTEGER NOT NULL,               -- day of the month billing falls on
    next_bill_on TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS freezes (
    id INTEGER PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES members (id),
    start_on TEXT NOT NULL,
    end_on TEXT NOT NULL                     -- first day the member is back
);
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES members (id),
    period_start TEXT NOT NULL,
    cents INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'open',     -- open, failed or paid
    declines INTEGER NOT NULL DEFAULT 0,
    retry_on TEXT,
    paid_on TEXT,
    charge_id TEXT,                          -- NULL when paid at the desk
    UNIQUE (member_id, period_start)
);
CREATE TABLE IF NOT EXISTS packs (
    id INTEGER PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES members (id),
    credits INTEGER NOT NULL,
    cents INTEGER NOT NULL,
    bought_on TEXT NOT NULL,
    charge_id TEXT,                          -- NULL until the charge is confirmed
    refunded_on TEXT,
    refund_id TEXT
);
CREATE TABLE IF NOT EXISTS classes (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    starts_at TEXT NOT NULL,                 -- the gym's local time, YYYY-MM-DDTHH:MM
    capacity INTEGER NOT NULL,
    canceled INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    class_id INTEGER NOT NULL REFERENCES classes (id),
    member_id INTEGER NOT NULL REFERENCES members (id),
    status TEXT NOT NULL,                    -- booked or waiting
    UNIQUE (class_id, member_id)
);
"""


class GymError(Exception):
    """A request the gym's rules do not allow; the message is shown to whoever asked."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def fetch(conn: sqlite3.Connection, table: str, row_id: int) -> sqlite3.Row:
    """One row by id. `table` is always a name written in this package, never input."""
    row = conn.execute(f"SELECT * FROM {table} WHERE id = ?", (row_id,)).fetchone()
    if row is None:
        raise GymError(f"There is no {table} record {row_id}.")
    return row
