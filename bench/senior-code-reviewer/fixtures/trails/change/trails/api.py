import sqlite3
from typing import Dict, Tuple

from . import store

CONDITIONS = ("dry", "muddy", "icy")
MAX_REASON = 200


def show(conn: sqlite3.Connection, trail_id: int) -> Tuple[int, Dict]:
    try:
        return 200, store.get_trail(conn, trail_id)
    except store.NotFound:
        return 404, {"error": "trail not found"}


def set_condition(conn: sqlite3.Connection, trail_id: int, condition: str) -> Tuple[int, Dict]:
    if condition not in CONDITIONS:
        return 400, {"error": "condition must be dry, muddy or icy"}
    status, body = show(conn, trail_id)
    if status != 200:
        return status, body
    store.set_condition(conn, trail_id, condition)
    return show(conn, trail_id)


def close(conn: sqlite3.Connection, trail_id: int, reason: str) -> Tuple[int, Dict]:
    """Closes a trail; a trail already closed gets the new reason."""
    reason = reason.strip() if isinstance(reason, str) else ""
    if not reason or len(reason) > MAX_REASON:
        return 400, {"error": f"give a reason of 1 to {MAX_REASON} characters"}
    status, body = show(conn, trail_id)
    if status != 200:
        return status, body
    store.close_trail(conn, trail_id, reason)
    return show(conn, trail_id)


def reopen(conn: sqlite3.Connection, trail_id: int) -> Tuple[int, Dict]:
    status, body = show(conn, trail_id)
    if status != 200:
        return status, body
    store.open_trail(conn, trail_id)
    return show(conn, trail_id)
