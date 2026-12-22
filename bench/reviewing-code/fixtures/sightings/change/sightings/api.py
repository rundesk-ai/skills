import sqlite3
from typing import Dict, Tuple

from . import store

REASONS = ("no photo", "wrong species", "outside the county", "sent twice")


def confirm(conn: sqlite3.Connection, member: str, sighting_id: int) -> Tuple[int, Dict]:
    if not store.is_moderator(conn, member):
        return 403, {"error": "only a moderator decides"}
    sighting = store.get(conn, sighting_id)
    if sighting is None:
        return 404, {"error": "sighting not found"}
    if sighting["status"] != "pending":
        return 409, {"error": f"already {sighting['status']} by {sighting['decided_by']}"}
    return 200, store.decide(conn, sighting_id, "confirmed", member)


def reopen(conn: sqlite3.Connection, member: str, sighting_id: int) -> Tuple[int, Dict]:
    if not store.is_moderator(conn, member):
        return 403, {"error": "only a moderator decides"}
    if store.get(conn, sighting_id) is None:
        return 404, {"error": "sighting not found"}
    return 200, store.decide(conn, sighting_id, "pending", None)


def reject(conn: sqlite3.Connection, member: str, sighting_id: int, body: Dict) -> Tuple[int, Dict]:
    """Turns a pending sighting down; `body` is {"reason": str}, one of REASONS."""
    if not store.is_moderator(conn, member):
        return 403, {"error": "only a moderator decides"}
    if body["reason"] not in REASONS:
        return 400, {"error": "choose a reason: " + ", ".join(REASONS)}
    sighting = store.get(conn, sighting_id)
    if sighting is None:
        return 404, {"error": "sighting not found"}
    if sighting["status"] != "pending":
        return 409, {"error": f"already {sighting['status']} by {sighting['decided_by']}"}
    return 200, store.decide(conn, sighting_id, "rejected", member, body["reason"])
