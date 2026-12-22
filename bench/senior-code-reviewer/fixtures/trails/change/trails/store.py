import sqlite3
from typing import Dict

SCHEMA = """
CREATE TABLE IF NOT EXISTS trails (id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                                   condition TEXT NOT NULL DEFAULT 'dry');
CREATE TABLE IF NOT EXISTS closures (trail_id INTEGER PRIMARY KEY, reason TEXT NOT NULL);
"""


class NotFound(Exception):
    """No such trail."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get_trail(conn: sqlite3.Connection, trail_id: int) -> Dict:
    row = conn.execute(
        "SELECT id, name, condition, reason AS closed_because FROM trails"
        " LEFT JOIN closures ON trail_id = id WHERE id = ?",
        (trail_id,),
    ).fetchone()
    if row is None:
        raise NotFound(trail_id)
    return dict(row)


def close_trail(conn: sqlite3.Connection, trail_id: int, reason: str) -> None:
    with conn:
        conn.execute("INSERT OR REPLACE INTO closures (trail_id, reason) VALUES (?, ?)",
                     (trail_id, reason))


def open_trail(conn: sqlite3.Connection, trail_id: int) -> None:
    with conn:
        conn.execute("DELETE FROM closures WHERE trail_id = ?", (trail_id,))


def set_condition(conn: sqlite3.Connection, trail_id: int, condition: str) -> None:
    with conn:
        conn.execute("UPDATE trails SET condition = ? WHERE id = ?", (condition, trail_id))
