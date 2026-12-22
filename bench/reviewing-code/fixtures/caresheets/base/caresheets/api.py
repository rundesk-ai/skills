import sqlite3
from typing import Dict, Tuple

from . import store


def open_sheet(conn: sqlite3.Connection, animal_id: int) -> Tuple[int, Dict]:
    """The sheet as the app shows it, with the version it is at."""
    sheet = store.get(conn, animal_id)
    if sheet is None:
        return 404, {"error": "sheet not found"}
    return 200, sheet
