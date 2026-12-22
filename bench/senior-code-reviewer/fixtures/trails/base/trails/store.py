import sqlite3
from typing import Dict

SCHEMA = """
CREATE TABLE IF NOT EXISTS trails (id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                                   condition TEXT NOT NULL DEFAULT 'dry');
"""


class NotFound(Exception):
    """No such trail."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get_trail(conn: sqlite3.Connection, trail_id: int) -> Dict:
    row = conn.execute("SELECT id, name, condition FROM trails WHERE id = ?", (trail_id,)).fetchone()
    if row is None:
        raise NotFound(trail_id)
    return dict(row)


def set_condition(conn: sqlite3.Connection, trail_id: int, condition: str) -> None:
    with conn:
        conn.execute("UPDATE trails SET condition = ? WHERE id = ?", (condition, trail_id))
