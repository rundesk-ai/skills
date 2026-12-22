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


def move_stop(conn: sqlite3.Connection, stop_id: int, body: Dict) -> Tuple[int, Dict]:
    """Moves a stop within its tour; `body` is {"place": int}, 1 for the first stop."""
    stop = store.get(conn, stop_id)
    if stop is None:
        return 404, {"error": "stop not found"}
    order = [other["id"] for other in store.listing(conn, stop["tour_id"])]
    if not 1 <= body["place"] <= len(order):
        return 400, {"error": f"choose a place from 1 to {len(order)}"}
    order = [other for other in order if other != stop_id]
    order.insert(body["place"] - 1, stop_id)
    store.arrange(conn, order)
    return tour(conn, stop["tour_id"])
