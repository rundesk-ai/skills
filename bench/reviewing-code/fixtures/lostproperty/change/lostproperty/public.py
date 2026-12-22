import sqlite3
from typing import Dict, Tuple

from . import links, store

GONE = {"error": "this claim is closed or the link is wrong"}


def follow(conn: sqlite3.Connection, key: bytes, claim_id: int, signature: str) -> Tuple[int, Dict]:
    """The page behind the link a traveler gets by email. It needs no login."""
    if not links.valid(key, claim_id, signature):
        return 404, GONE
    claim = store.get(conn, claim_id)
    if claim is None:
        return 404, GONE
    return 200, {name: claim[name] for name in ("name", "phone", "item", "status")}
