import sqlite3
from typing import Callable, Dict, Tuple

from . import links, store

Send = Callable[[str, str], None]  # address, text


def file_claim(conn: sqlite3.Connection, send: Send, key: bytes, name: str, phone: str,
               email: str, item: str) -> Tuple[int, Dict]:
    claim_id = store.file_claim(conn, name, phone, email, item)
    send(email, f"We are looking for your {item}. Follow your claim: {links.make(key, claim_id)}")
    return 201, {"id": claim_id}


def hand_over(conn: sqlite3.Connection, claim_id: int) -> Tuple[int, Dict]:
    if not store.hand_over(conn, claim_id):
        return 404, {"error": "claim not found"}
    return 204, {}
