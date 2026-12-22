import sqlite3
from datetime import datetime, timedelta
from typing import List, Optional

from .db import GymError, fetch
from .mail import Mailer, tell

NOTICE = timedelta(hours=12)


def add_class(conn: sqlite3.Connection, title: str, starts_at: str, capacity: int) -> int:
    with conn:
        return conn.execute("INSERT INTO classes (title, starts_at, capacity) VALUES (?, ?, ?)",
                            (title, starts_at, capacity)).lastrowid


def timetable(conn: sqlite3.Connection, day: str) -> List[sqlite3.Row]:
    """The day's classes with the places still free, for the website."""
    return conn.execute(
        "SELECT c.id, c.title, c.starts_at, c.capacity - COUNT(b.id) AS free"
        " FROM classes c LEFT JOIN bookings b ON b.class_id = c.id AND b.status = 'booked'"
        " WHERE substr(c.starts_at, 1, 10) = ? AND c.canceled = 0"
        " GROUP BY c.id ORDER BY c.starts_at, c.id", (day,)).fetchall()


def is_frozen(conn: sqlite3.Connection, member_id: int, day: str) -> bool:
    return conn.execute("SELECT 1 FROM freezes WHERE member_id = ? AND start_on <= ? AND end_on > ?",
                        (member_id, day, day)).fetchone() is not None


def upcoming(conn: sqlite3.Connection, member_id: int, start: str, end: str) -> List[sqlite3.Row]:
    """The member's bookings, waiting ones included, for classes from `start` until `end`."""
    return conn.execute(
        "SELECT b.*, c.starts_at FROM bookings b JOIN classes c ON c.id = b.class_id"
        " WHERE b.member_id = ? AND c.starts_at >= ? AND c.starts_at < ? ORDER BY c.starts_at",
        (member_id, start, end)).fetchall()


def book(conn: sqlite3.Connection, member_id: int, class_id: int, now: str) -> str:
    """Books a place for one credit, or joins the waiting list for none; returns which."""
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        member = fetch(conn, "members", member_id)
        gym_class = _open_class(conn, class_id, now)
        if member["status"] != "active":
            raise GymError(f"{member['name']}'s membership is {member['status']}.")
        if is_frozen(conn, member_id, gym_class["starts_at"][:10]):
            raise GymError(f"{member['name']}'s membership is frozen that day.")
        if member["credits"] < 1:
            raise GymError(f"{member['name']} has no class credits left.")
        if conn.execute("SELECT 1 FROM bookings WHERE class_id = ? AND member_id = ?",
                        (class_id, member_id)).fetchone():
            raise GymError(f"{member['name']} is already on the list for {gym_class['title']}.")
        taken = conn.execute("SELECT COUNT(*) FROM bookings WHERE class_id = ? AND status = 'booked'",
                             (class_id,)).fetchone()[0]
        status = "booked" if taken < gym_class["capacity"] else "waiting"
        conn.execute("INSERT INTO bookings (class_id, member_id, status) VALUES (?, ?, ?)",
                     (class_id, member_id, status))
        if status == "booked":
            _add_credits(conn, member_id, -1)
    return status


def cancel_booking(conn: sqlite3.Connection, mailer: Mailer, booking_id: int, now: str) -> bool:
    """Gives up a place and returns whether its credit came back."""
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        booking = fetch(conn, "bookings", booking_id)
        gym_class = _open_class(conn, booking["class_id"], now)
        conn.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
        if booking["status"] == "waiting":
            return False
        in_time = _time(gym_class["starts_at"]) - _time(now) >= NOTICE
        if in_time:
            _add_credits(conn, booking["member_id"], 1)
        promoted = _promote(conn, gym_class)
    tell_promoted(mailer, [promoted] if promoted else [])
    return in_time


def cancel_class(conn: sqlite3.Connection, mailer: Mailer, class_id: int, now: str) -> int:
    """Cancels a class, clears its list and returns how many people were on it."""
    gym_class = _open_class(conn, class_id, now)
    with conn:
        conn.execute("UPDATE classes SET canceled = 1 WHERE id = ?", (class_id,))
    people = conn.execute(
        "SELECT b.id, b.member_id, b.status, m.email FROM bookings b"
        " JOIN members m ON m.id = b.member_id WHERE b.class_id = ? ORDER BY b.id",
        (class_id,)).fetchall()
    for person in people:
        with conn:
            conn.execute("DELETE FROM bookings WHERE id = ?", (person["id"],))
            if person["status"] == "booked":
                _add_credits(conn, person["member_id"], 1)
        mailer.send(person["email"], f"{gym_class['title']} is canceled",
                    f"The class at {_when(gym_class)} will not run. If you had a place, your credit"
                    " is back on your account.")
    return len(people)


def release_places(conn: sqlite3.Connection, member_id: int, now: str) -> List[dict]:
    """Drops a leaving member's coming bookings, inside the caller's transaction.

    Returns the promoted members, for `tell_promoted` once the transaction is committed.
    """
    promoted = []
    for booking in upcoming(conn, member_id, now, "9999"):
        conn.execute("DELETE FROM bookings WHERE id = ?", (booking["id"],))
        if booking["status"] == "booked":
            promoted.append(_promote(conn, fetch(conn, "classes", booking["class_id"])))
    return [person for person in promoted if person]


def tell_promoted(mailer: Mailer, promoted: List[dict]) -> None:
    for person in promoted:
        tell(mailer, person["email"], f"You have a place in {person['title']}",
             f"A place came free for {person['when']}. It has used one of your credits.")


def _promote(conn: sqlite3.Connection, gym_class: sqlite3.Row) -> Optional[dict]:
    """Gives a freed place to the first person waiting who is active and has a credit."""
    first = conn.execute(
        "SELECT b.id, b.member_id, m.email FROM bookings b JOIN members m ON m.id = b.member_id"
        " WHERE b.class_id = ? AND b.status = 'waiting' AND m.status = 'active' AND m.credits > 0"
        " ORDER BY b.id LIMIT 1", (gym_class["id"],)).fetchone()
    if first is None:
        return None
    conn.execute("UPDATE bookings SET status = 'booked' WHERE id = ?", (first["id"],))
    _add_credits(conn, first["member_id"], -1)
    return {"email": first["email"], "title": gym_class["title"], "when": _when(gym_class)}


def _open_class(conn: sqlite3.Connection, class_id: int, now: str) -> sqlite3.Row:
    gym_class = fetch(conn, "classes", class_id)
    if gym_class["canceled"]:
        raise GymError(f"{gym_class['title']} is already canceled.")
    if gym_class["starts_at"] <= now:
        raise GymError(f"{gym_class['title']} has already started.")
    return gym_class


def _add_credits(conn: sqlite3.Connection, member_id: int, credits: int) -> None:
    conn.execute("UPDATE members SET credits = credits + ? WHERE id = ?", (credits, member_id))


def _time(text: str) -> datetime:
    return datetime.fromisoformat(text)


def _when(gym_class: sqlite3.Row) -> str:
    return _time(gym_class["starts_at"]).strftime("%H:%M on %A, %B %d")
