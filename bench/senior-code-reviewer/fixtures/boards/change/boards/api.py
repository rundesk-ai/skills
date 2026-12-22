import sqlite3
from typing import Dict, Tuple

from . import store

MAX_TITLE = 200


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


def rename(conn: sqlite3.Connection, member: str, task_id: int, body: Dict) -> Tuple[int, Dict]:
    """Renames a task; `body` is the request's JSON object."""
    title = body.get("title")
    if not isinstance(title, str) or not title.strip():
        return 400, {"error": "a task needs a title"}
    title = title.strip()
    if len(title) > MAX_TITLE:
        return 400, {"error": f"a title is at most {MAX_TITLE} characters"}
    try:
        return 200, store.rename_task(conn, member, task_id, title)
    except store.NotFound:
        return 404, {"error": "task not found"}
