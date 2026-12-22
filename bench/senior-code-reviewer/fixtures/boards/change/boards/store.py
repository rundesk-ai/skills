import sqlite3
from typing import Dict

SCHEMA = """
CREATE TABLE IF NOT EXISTS members (board_id INTEGER NOT NULL, member TEXT NOT NULL,
                                    PRIMARY KEY (board_id, member));
CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, board_id INTEGER NOT NULL,
                                  title TEXT NOT NULL);
"""


class NotFound(Exception):
    """No such task, or the member is not on its board."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get_task(conn: sqlite3.Connection, member: str, task_id: int) -> Dict:
    row = conn.execute(
        "SELECT t.id, t.board_id, t.title FROM tasks t"
        " JOIN members m ON m.board_id = t.board_id AND m.member = ? WHERE t.id = ?",
        (member, task_id),
    ).fetchone()
    if row is None:
        raise NotFound(task_id)
    return dict(row)


def delete_task(conn: sqlite3.Connection, member: str, task_id: int) -> None:
    task = get_task(conn, member, task_id)
    with conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task["id"],))


def rename_task(conn: sqlite3.Connection, member: str, task_id: int, title: str) -> Dict:
    task = get_task(conn, member, task_id)
    with conn:
        conn.execute("UPDATE tasks SET title = ? WHERE id = ?", (title, task["id"]))
    return {**task, "title": title}
