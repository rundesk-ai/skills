import sqlite3
from typing import Dict

from .store import NotFound


def get(conn: sqlite3.Connection, translator: str, category_id: int) -> Dict:
    row = conn.execute(
        "SELECT c.id, c.glossary_id, c.name FROM categories c"
        " JOIN translators t ON t.glossary_id = c.glossary_id AND t.translator = ? WHERE c.id = ?",
        (translator, category_id),
    ).fetchone()
    if row is None:
        raise NotFound("category")
    return dict(row)


def delete(conn: sqlite3.Connection, translator: str, category_id: int) -> None:
    category = get(conn, translator, category_id)
    with conn:
        conn.execute("UPDATE terms SET category_id = NULL WHERE category_id = ?", (category["id"],))
        conn.execute("DELETE FROM categories WHERE id = ?", (category["id"],))
