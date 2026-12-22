import csv
import io
import sqlite3
from typing import Dict, List, Tuple

from . import store


def my_classes(conn: sqlite3.Connection, teacher: str) -> Tuple[int, List[Dict]]:
    return 200, store.classes_of(conn, teacher)


def download(conn: sqlite3.Connection, teacher: str, class_id: int) -> Tuple[int, str]:
    """Answers the Download button on a teacher's class: one row per pupil, by name."""
    if not store.class_exists(conn, class_id):
        return 404, "class not found"
    out = io.StringIO()
    writer = csv.DictWriter(out, ["pupil", "mark"])
    writer.writeheader()
    writer.writerows(store.marks_of(conn, class_id))
    return 200, out.getvalue()
