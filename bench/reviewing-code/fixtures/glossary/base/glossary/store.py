import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS translators (glossary_id INTEGER NOT NULL, translator TEXT NOT NULL,
                                        PRIMARY KEY (glossary_id, translator));
CREATE TABLE IF NOT EXISTS categories (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                       glossary_id INTEGER NOT NULL, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS terms (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                  glossary_id INTEGER NOT NULL, source TEXT NOT NULL,
                                  target TEXT NOT NULL, category_id INTEGER);
"""


class NotFound(Exception):
    """No such row, or the translator is not on its glossary."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
