"""The SQLite file and the lookups several modules share."""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS families (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS children (
    id INTEGER PRIMARY KEY,
    family_id INTEGER NOT NULL REFERENCES families (id),
    name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    term TEXT NOT NULL,
    starts TEXT NOT NULL,
    lessons INTEGER NOT NULL,
    places INTEGER NOT NULL,
    fee_cents INTEGER NOT NULL
);
-- status is waiting, enrolled or withdrawn. fee_cents is set on enrolling and lowered to what
-- the family owes for the course on withdrawing.
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY,
    course_id INTEGER NOT NULL REFERENCES courses (id),
    child_id INTEGER NOT NULL REFERENCES children (id),
    plan INTEGER NOT NULL,
    status TEXT NOT NULL,
    fee_cents INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS installments (
    enrollment_id INTEGER NOT NULL REFERENCES enrollments (id),
    due TEXT NOT NULL,
    cents INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    enrollment_id INTEGER NOT NULL REFERENCES enrollments (id),
    reference TEXT NOT NULL,
    cents INTEGER NOT NULL,
    received TEXT NOT NULL
);
"""


def connect(path: str) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA)
    return db


def add_family(db: sqlite3.Connection, name: str, email: str) -> int:
    with db:
        return db.execute("INSERT INTO families (name, email) VALUES (?, ?)", (name, email)).lastrowid


def add_child(db: sqlite3.Connection, family_id: int, name: str) -> int:
    with db:
        return db.execute("INSERT INTO children (family_id, name) VALUES (?, ?)",
                          (family_id, name)).lastrowid


def add_course(db: sqlite3.Connection, title: str, term: str, starts: str, lessons: int,
               places: int, fee_cents: int) -> int:
    with db:
        return db.execute(
            "INSERT INTO courses (title, term, starts, lessons, places, fee_cents) VALUES (?, ?, ?, ?, ?, ?)",
            (title, term, starts, lessons, places, fee_cents)).lastrowid


def enrollment(db: sqlite3.Connection, enrollment_id: int) -> sqlite3.Row:
    """An enrollment with the course and family it belongs to."""
    return db.execute(
        "SELECT e.*, c.title, c.term, c.starts, c.lessons, k.name AS child, k.family_id"
        " FROM enrollments e JOIN courses c ON c.id = e.course_id JOIN children k ON k.id = e.child_id"
        " WHERE e.id = ?", (enrollment_id,)).fetchone()
