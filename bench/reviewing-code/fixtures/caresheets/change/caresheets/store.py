import sqlite3
from typing import Dict, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS sheets (animal_id INTEGER PRIMARY KEY, animal TEXT NOT NULL,
                                   diet TEXT NOT NULL, medicine TEXT NOT NULL, watch TEXT NOT NULL,
                                   saved_by TEXT, version INTEGER NOT NULL DEFAULT 1);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get(conn: sqlite3.Connection, animal_id: int) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM sheets WHERE animal_id = ?", (animal_id,)).fetchone()
    return dict(row) if row else None


def save(conn: sqlite3.Connection, keeper: str, animal_id: int, version: int, fields: Dict) -> bool:
    """Stores the sheet and raises its version, unless the stored one is no longer `version`."""
    with conn:
        saved = conn.execute(
            "UPDATE sheets SET diet = ?, medicine = ?, watch = ?, saved_by = ?, version = version + 1"
            " WHERE animal_id = ? AND version = ?",
            (fields["diet"], fields["medicine"], fields["watch"], keeper, animal_id, version),
        )
    return saved.rowcount == 1
