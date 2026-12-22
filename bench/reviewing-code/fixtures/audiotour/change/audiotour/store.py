import sqlite3
from typing import Dict, List, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS stops (id INTEGER PRIMARY KEY AUTOINCREMENT, tour_id INTEGER NOT NULL,
                                  title TEXT NOT NULL, seconds INTEGER NOT NULL,
                                  position INTEGER NOT NULL);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get(conn: sqlite3.Connection, stop_id: int) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM stops WHERE id = ?", (stop_id,)).fetchone()
    return dict(row) if row else None


def listing(conn: sqlite3.Connection, tour_id: int) -> List[Dict]:
    rows = conn.execute("SELECT * FROM stops WHERE tour_id = ? ORDER BY position, id", (tour_id,))
    return [dict(row) for row in rows]


def remove(conn: sqlite3.Connection, stop_id: int) -> bool:
    with conn:
        return conn.execute("DELETE FROM stops WHERE id = ?", (stop_id,)).rowcount == 1


def arrange(conn: sqlite3.Connection, stop_ids: List[int]) -> None:
    """Gives the stops the positions 1, 2, 3 and so on, in the order of `stop_ids`."""
    with conn:
        conn.executemany("UPDATE stops SET position = ? WHERE id = ?",
                         [(position, stop_id) for position, stop_id in enumerate(stop_ids, start=1)])
