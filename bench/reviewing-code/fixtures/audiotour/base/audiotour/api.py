import sqlite3
from typing import Dict, Tuple

from . import plan, store


def tour(conn: sqlite3.Connection, tour_id: int) -> Tuple[int, Dict]:
    stops = store.listing(conn, tour_id)
    return 200, {"stops": [stop["id"] for stop in stops], "map": plan.printed(stops)}


def remove_stop(conn: sqlite3.Connection, stop_id: int) -> Tuple[int, Dict]:
    if not store.remove(conn, stop_id):
        return 404, {"error": "stop not found"}
    return 204, {}
