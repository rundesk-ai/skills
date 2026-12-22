import sqlite3
from typing import Dict, List

SCHEMA = """
CREATE TABLE IF NOT EXISTS classes (id INTEGER PRIMARY KEY, name TEXT NOT NULL, teacher TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS marks (class_id INTEGER NOT NULL REFERENCES classes (id), pupil TEXT NOT NULL,
                                  mark INTEGER NOT NULL CHECK (mark BETWEEN 0 AND 100),
                                  PRIMARY KEY (class_id, pupil));
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def classes_of(conn: sqlite3.Connection, teacher: str) -> List[Dict]:
    rows = conn.execute("SELECT id, name FROM classes WHERE teacher = ? ORDER BY name, id", (teacher,))
    return [dict(row) for row in rows]


def class_exists(conn: sqlite3.Connection, class_id: int) -> bool:
    return conn.execute("SELECT 1 FROM classes WHERE id = ?", (class_id,)).fetchone() is not None


def marks_of(conn: sqlite3.Connection, class_id: int) -> List[Dict]:
    rows = conn.execute("SELECT pupil, mark FROM marks WHERE class_id = ? ORDER BY pupil", (class_id,))
    return [dict(row) for row in rows]
