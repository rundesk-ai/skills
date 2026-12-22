import sqlite3
from typing import List


def medicines(conn: sqlite3.Connection) -> List[str]:
    """The medicine round: one line per animal that gets any."""
    rows = conn.execute("SELECT animal, medicine FROM sheets WHERE medicine != '' ORDER BY animal, animal_id")
    return [f"{row['animal']}: {row['medicine']}" for row in rows]
