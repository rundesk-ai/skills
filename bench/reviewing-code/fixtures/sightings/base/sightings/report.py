import sqlite3
from typing import Dict, List


def yearly(conn: sqlite3.Connection, year: int) -> List[Dict]:
    """The year's confirmed species with how often each was seen, most seen first."""
    rows = conn.execute(
        "SELECT species, COUNT(*) AS seen FROM sightings"
        " WHERE status = 'confirmed' AND substr(seen_on, 1, 4) = ?"
        " GROUP BY species ORDER BY seen DESC, species",
        (f"{year:04d}",),
    )
    return [dict(row) for row in rows]
