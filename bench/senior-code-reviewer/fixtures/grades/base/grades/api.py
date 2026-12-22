import sqlite3
from typing import Dict, List, Tuple

from . import store


def my_classes(conn: sqlite3.Connection, teacher: str) -> Tuple[int, List[Dict]]:
    return 200, store.classes_of(conn, teacher)
