import sqlite3
from datetime import date, timedelta
from typing import List, Optional

from .errors import DeskError

SHELF_DAYS = 7


def place(conn: sqlite3.Connection, title_id: int, patron_id: int, today: date) -> None:
    """Puts the patron at the end of the line for the title."""
    if _has_free_copy(conn, title_id):
        raise DeskError("A copy of this title is free to borrow now.")
    if _has_on_loan(conn, title_id, patron_id):
        raise DeskError("This patron already has this title on loan.")
    if _live_hold(conn, title_id, patron_id):
        raise DeskError("This patron already has a hold on this title.")
    with conn:
        conn.execute("INSERT INTO holds (title_id, patron_id, placed_on) VALUES (?, ?, ?)",
                     (title_id, patron_id, today.isoformat()))


def cancel(conn: sqlite3.Connection, title_id: int, patron_id: int, today: date) -> Optional[str]:
    """Ends the patron's hold. Returns who a copy on the hold shelf goes to next, if anyone."""
    hold = _live_hold(conn, title_id, patron_id)
    if hold is None:
        raise DeskError("This patron has no hold on this title.")
    with conn:
        _end(conn, hold, "cancelled")
        return shelve(conn, hold["barcode"], today) if hold["barcode"] else None


def expire(conn: sqlite3.Connection, today: date) -> None:
    """Ends the holds nobody picked up in time and passes each copy to the next patron waiting."""
    expired = conn.execute("SELECT * FROM holds WHERE status = 'ready' AND pickup_by < ? ORDER BY id",
                           (today.isoformat(),)).fetchall()
    for hold in expired:
        with conn:
            _end(conn, hold, "expired")
            shelve(conn, hold["barcode"], today)


def of_patron(conn: sqlite3.Connection, patron_id: int) -> List[sqlite3.Row]:
    """The patron's live holds, each with its title and how many patrons wait ahead of it."""
    return conn.execute(
        "SELECT holds.*, titles.name AS title,"
        " (SELECT COUNT(*) FROM holds AS other WHERE other.title_id = holds.title_id"
        "  AND other.status = 'waiting' AND other.id < holds.id) AS ahead"
        " FROM holds JOIN titles ON titles.id = holds.title_id"
        " WHERE holds.patron_id = ? AND holds.status IN ('waiting', 'ready') ORDER BY holds.id",
        (patron_id,)).fetchall()


def anyone_waiting(conn: sqlite3.Connection, title_id: int) -> bool:
    """Whether a patron still needs a copy of the title; a ready hold already has one."""
    return conn.execute("SELECT 1 FROM holds WHERE title_id = ? AND status = 'waiting'",
                        (title_id,)).fetchone() is not None


def shelved_for_another(conn: sqlite3.Connection, barcode: str, patron_id: int) -> bool:
    return conn.execute("SELECT 1 FROM holds WHERE barcode = ? AND status = 'ready'"
                        " AND patron_id <> ?", (barcode, patron_id)).fetchone() is not None


def pick_up(conn: sqlite3.Connection, title_id: int, patron_id: int, barcode: str,
            today: date) -> None:
    """Ends the hold a loan answers. Runs inside the caller's transaction."""
    hold = _live_hold(conn, title_id, patron_id)
    if hold is None:
        return
    _end(conn, hold, "picked_up")
    if hold["barcode"] not in (None, barcode):
        shelve(conn, hold["barcode"], today)  # they took another copy, so theirs is free again


def shelve(conn: sqlite3.Connection, barcode: str, today: date) -> Optional[str]:
    """Puts a copy on the hold shelf for the first patron waiting for its title and returns their
    name, or None when nobody waits. Runs inside the caller's transaction."""
    hold = conn.execute(
        "SELECT holds.id, patrons.name FROM holds"
        " JOIN copies ON copies.title_id = holds.title_id"
        " JOIN patrons ON patrons.id = holds.patron_id"
        " WHERE copies.barcode = ? AND holds.status = 'waiting' ORDER BY holds.id LIMIT 1",
        (barcode,)).fetchone()
    if hold is None:
        return None
    conn.execute("UPDATE holds SET status = 'ready', barcode = ?, pickup_by = ? WHERE id = ?",
                 (barcode, (today + timedelta(days=SHELF_DAYS)).isoformat(), hold["id"]))
    return hold["name"]


def _end(conn: sqlite3.Connection, hold: sqlite3.Row, status: str) -> None:
    conn.execute("UPDATE holds SET status = ? WHERE id = ?", (status, hold["id"]))


def _live_hold(conn: sqlite3.Connection, title_id: int, patron_id: int) -> Optional[sqlite3.Row]:
    return conn.execute("SELECT * FROM holds WHERE title_id = ? AND patron_id = ?"
                        " AND status IN ('waiting', 'ready')", (title_id, patron_id)).fetchone()


def _has_on_loan(conn: sqlite3.Connection, title_id: int, patron_id: int) -> bool:
    return conn.execute(
        "SELECT 1 FROM loans JOIN copies ON copies.barcode = loans.barcode"
        " WHERE copies.title_id = ? AND loans.patron_id = ? AND loans.returned_on IS NULL",
        (title_id, patron_id)).fetchone() is not None


def _has_free_copy(conn: sqlite3.Connection, title_id: int) -> bool:
    return conn.execute(
        "SELECT 1 FROM copies WHERE title_id = ?"
        " AND NOT EXISTS (SELECT 1 FROM loans"
        "                 WHERE loans.barcode = copies.barcode AND loans.returned_on IS NULL)"
        " AND NOT EXISTS (SELECT 1 FROM holds"
        "                 WHERE holds.barcode = copies.barcode AND holds.status = 'ready')",
        (title_id,)).fetchone() is not None
