import sqlite3
from typing import Dict, Tuple

from . import categories, store, terms


def get_term(conn: sqlite3.Connection, translator: str, term_id: int) -> Tuple[int, Dict]:
    try:
        return 200, terms.get(conn, translator, term_id)
    except store.NotFound as missing:
        return 404, {"error": f"{missing} not found"}


def list_terms(conn: sqlite3.Connection, translator: str, glossary_id: int) -> Tuple[int, Dict]:
    member = conn.execute("SELECT 1 FROM translators WHERE glossary_id = ? AND translator = ?",
                          (glossary_id, translator)).fetchone()
    if member is None:
        return 404, {"error": "glossary not found"}
    return 200, {"terms": terms.listing(conn, translator, glossary_id)}


def delete_category(conn: sqlite3.Connection, translator: str, category_id: int) -> Tuple[int, Dict]:
    try:
        categories.delete(conn, translator, category_id)
    except store.NotFound as missing:
        return 404, {"error": f"{missing} not found"}
    return 204, {}


def move_term(conn: sqlite3.Connection, translator: str, term_id: int, body: Dict) -> Tuple[int, Dict]:
    """Moves a term to another category of its glossary; `body` is {"category_id": int}."""
    try:
        return 200, terms.move(conn, translator, term_id, body["category_id"])
    except store.NotFound as missing:
        return 404, {"error": f"{missing} not found"}
