import sqlite3
from typing import Dict, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS members (name TEXT PRIMARY KEY, moderator INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS sightings (id INTEGER PRIMARY KEY AUTOINCREMENT, species TEXT NOT NULL,
                                      seen_on TEXT NOT NULL, seen_by TEXT NOT NULL,
                                      status TEXT NOT NULL DEFAULT 'pending', decided_by TEXT,
                                      reason TEXT);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def is_moderator(conn: sqlite3.Connection, name: str) -> bool:
    row = conn.execute("SELECT moderator FROM members WHERE name = ?", (name,)).fetchone()
    return row is not None and bool(row["moderator"])


def get(conn: sqlite3.Connection, sighting_id: int) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM sightings WHERE id = ?", (sighting_id,)).fetchone()
    return dict(row) if row else None


def decide(conn: sqlite3.Connection, sighting_id: int, status: str, moderator: Optional[str],
           reason: Optional[str] = None) -> Dict:
    with conn:
        conn.execute("UPDATE sightings SET status = ?, decided_by = ?, reason = ? WHERE id = ?",
                     (status, moderator, reason, sighting_id))
    return get(conn, sighting_id)
