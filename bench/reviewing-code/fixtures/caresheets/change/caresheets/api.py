import sqlite3
from typing import Dict, Tuple

from . import store

FIELDS = ("diet", "medicine", "watch")
MAX_LENGTH = 2000


def open_sheet(conn: sqlite3.Connection, animal_id: int) -> Tuple[int, Dict]:
    """The sheet as the app shows it, with the version it is at."""
    sheet = store.get(conn, animal_id)
    if sheet is None:
        return 404, {"error": "sheet not found"}
    return 200, sheet


def save_sheet(conn: sqlite3.Connection, keeper: str, animal_id: int, body: Dict) -> Tuple[int, Dict]:
    """Saves the sheet a keeper edited; `body` is the opened sheet with the keeper's changes."""
    fields = {name: body[name].strip() for name in FIELDS}
    if not fields["diet"]:
        return 400, {"error": "a sheet needs a diet"}
    for name, value in fields.items():
        if len(value) > MAX_LENGTH:
            return 400, {"error": f"{name} is at most {MAX_LENGTH} characters"}
    sheet = store.get(conn, animal_id)
    if sheet is None:
        return 404, {"error": "sheet not found"}
    if not store.save(conn, keeper, animal_id, sheet["version"], fields):
        return 409, {"error": "another keeper saved this sheet, open it again"}
    return open_sheet(conn, animal_id)
