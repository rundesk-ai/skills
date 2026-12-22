import sqlite3
from datetime import date
from typing import List, NamedTuple

SCHEMA = """
CREATE TABLE IF NOT EXISTS rentals (id INTEGER PRIMARY KEY, customer TEXT NOT NULL, tool TEXT NOT NULL,
                                    daily_cents INTEGER NOT NULL, tool_price_cents INTEGER NOT NULL,
                                    due TEXT NOT NULL, returned TEXT, late_fee_cents INTEGER);
CREATE INDEX IF NOT EXISTS rentals_by_customer ON rentals (customer);
"""

FREE_DAYS = 1
HALF_PRICE_UNTIL_DAY = 7


class NotFound(Exception):
    """No such rental, or its tool is already back."""


class OpenRental(NamedTuple):
    id: int
    tool: str
    due: date


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    return conn


class Rentals:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def rent(self, customer: str, tool: str, daily_cents: int, tool_price_cents: int, due: date) -> int:
        """Records a tool going out and returns the rental's id."""
        with self._conn:
            cursor = self._conn.execute(
                "INSERT INTO rentals (customer, tool, daily_cents, tool_price_cents, due)"
                " VALUES (?, ?, ?, ?, ?)",
                (customer, tool, daily_cents, tool_price_cents, due.isoformat()),
            )
        return cursor.lastrowid

    def open_for(self, customer: str) -> List[OpenRental]:
        """The tools a customer still has, the one due first at the top."""
        rows = self._conn.execute(
            "SELECT id, tool, due FROM rentals WHERE customer = ? AND returned IS NULL"
            " ORDER BY due, id",
            (customer,),
        )
        return [OpenRental(id, tool, date.fromisoformat(due)) for id, tool, due in rows]

    def take_back(self, rental_id: int, returned: date) -> int:
        """Records a tool coming back and returns the late fee in cents."""
        row = self._conn.execute(
            "SELECT due, daily_cents, tool_price_cents FROM rentals WHERE id = ? AND returned IS NULL",
            (rental_id,),
        ).fetchone()
        if row is None:
            raise NotFound(rental_id)
        due, daily_cents, tool_price_cents = row
        days_late = (returned - date.fromisoformat(due)).days
        if days_late <= FREE_DAYS:
            fee = 0
        else:
            half = min(days_late, HALF_PRICE_UNTIL_DAY) - FREE_DAYS
            full = max(days_late - HALF_PRICE_UNTIL_DAY, 0)
            fee = min(half * daily_cents // 2 + full * daily_cents, tool_price_cents)
        with self._conn:
            self._conn.execute(
                "UPDATE rentals SET returned = ?, late_fee_cents = ? WHERE id = ?",
                (returned.isoformat(), fee, rental_id),
            )
        return fee
