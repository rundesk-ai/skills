import sqlite3
from typing import Dict, Tuple

from . import store


def get(conn: sqlite3.Connection, member: str, task_id: int) -> Tuple[int, Dict]:
    try:
        return 200, store.get_task(conn, member, task_id)
    except store.NotFound:
        return 404, {"error": "task not found"}


def delete(conn: sqlite3.Connection, member: str, task_id: int) -> Tuple[int, Dict]:
    try:
        store.delete_task(conn, member, task_id)
    except store.NotFound:
        return 404, {"error": "task not found"}
    return 204, {}
