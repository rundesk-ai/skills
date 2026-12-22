import sqlite3
from typing import Dict, List

from . import categories
from .store import NotFound

UNCATEGORIZED = "Uncategorized"

SELECT = (
    "SELECT e.id, e.glossary_id, e.source, e.target, COALESCE(c.name, ?) AS category FROM terms e"
    " JOIN translators t ON t.glossary_id = e.glossary_id AND t.translator = ?"
    " LEFT JOIN categories c ON c.id = e.category_id"
)


def get(conn: sqlite3.Connection, translator: str, term_id: int) -> Dict:
    row = conn.execute(SELECT + " WHERE e.id = ?", (UNCATEGORIZED, translator, term_id)).fetchone()
    if row is None:
        raise NotFound("term")
    return dict(row)


def listing(conn: sqlite3.Connection, translator: str, glossary_id: int) -> List[Dict]:
    rows = conn.execute(SELECT + " WHERE e.glossary_id = ? ORDER BY category, e.source, e.id",
                        (UNCATEGORIZED, translator, glossary_id))
    return [dict(row) for row in rows]


def move(conn: sqlite3.Connection, translator: str, term_id: int, category_id: int) -> Dict:
    term = get(conn, translator, term_id)
    category = categories.get(conn, translator, category_id)
    if category["glossary_id"] != term["glossary_id"]:
        raise NotFound("category")
    with conn:
        conn.execute("UPDATE terms SET category_id = ? WHERE id = ?", (category["id"], term["id"]))
    return {**term, "category": category["name"]}
