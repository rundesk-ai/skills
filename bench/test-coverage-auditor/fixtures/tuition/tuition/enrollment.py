"""Places on courses: enrolling, waiting and withdrawing."""

import sqlite3
from dataclasses import dataclass
from datetime import date
from typing import Optional

from tuition import payments
from tuition.fees import charge_on_withdrawing, discounted_fee, lessons_held, split
from tuition.store import enrollment


class Refused(Exception):
    """The child cannot be enrolled; the message is what the office tells the family."""


@dataclass
class Withdrawal:
    refund_cents: int
    owed_cents: int
    enrolled_next: Optional[int]


def places_left(db: sqlite3.Connection, course_id: int) -> int:
    row = db.execute(
        "SELECT places - (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id AND status = 'enrolled')"
        " AS places_left FROM courses c WHERE id = ?", (course_id,)).fetchone()
    return row["places_left"]


def enroll(db: sqlite3.Connection, course_id: int, child_id: int, plan: int, today: date) -> sqlite3.Row:
    """Enrolls a child, or puts them on the waiting list when the course is full."""
    course = db.execute("SELECT * FROM courses WHERE id = ?", (course_id,)).fetchone()
    child = db.execute("SELECT * FROM children WHERE id = ?", (child_id,)).fetchone()
    if today >= date.fromisoformat(course["starts"]):
        raise Refused("Enrollment for this course has closed.")
    if db.execute("SELECT 1 FROM enrollments WHERE course_id = ? AND child_id = ? AND status != 'withdrawn'",
                  (course_id, child_id)).fetchone():
        raise Refused(f"{child['name']} already has a place or is on the waiting list.")
    if any(entry["family_id"] == child["family_id"] for entry in payments.late(db, today)):
        raise Refused("An installment is overdue. Please pay it first.")

    with db:
        enrollment_id = db.execute(
            "INSERT INTO enrollments (course_id, child_id, plan, status) VALUES (?, ?, ?, 'waiting')",
            (course_id, child_id, plan)).lastrowid
        if places_left(db, course_id) > 0:
            _give_place(db, enrollment_id, today)
    return enrollment(db, enrollment_id)


def withdraw(db: sqlite3.Connection, enrollment_id: int, today: date) -> Withdrawal:
    """Ends an enrollment, settles its fee and gives the place to the next child waiting."""
    leaving = enrollment(db, enrollment_id)
    if leaving["status"] == "withdrawn":
        raise Refused(f"{leaving['child']} has already been withdrawn.")
    starts = date.fromisoformat(leaving["starts"])
    enrolled_next = None
    with db:
        charge = 0
        if leaving["status"] == "enrolled":
            held = lessons_held(starts, leaving["lessons"], today)
            charge = charge_on_withdrawing(leaving["fee_cents"], leaving["lessons"], held)
        db.execute("UPDATE enrollments SET status = 'withdrawn', fee_cents = ? WHERE id = ?",
                   (charge, enrollment_id))
        if today < starts and places_left(db, leaving["course_id"]) > 0:
            waiting = db.execute(
                "SELECT id FROM enrollments WHERE course_id = ? AND status = 'waiting' ORDER BY id",
                (leaving["course_id"],)).fetchone()
            if waiting is not None:
                enrolled_next = waiting["id"]
                _give_place(db, enrolled_next, today)
    balance = payments.paid(db, enrollment_id) - charge
    return Withdrawal(max(0, balance), max(0, -balance), enrolled_next)


def _give_place(db: sqlite3.Connection, enrollment_id: int, today: date) -> None:
    """Turns a waiting enrollment into a place, with its fee and installments as of today."""
    joining = enrollment(db, enrollment_id)
    course = db.execute("SELECT * FROM courses WHERE id = ?", (joining["course_id"],)).fetchone()
    sibling = db.execute(
        "SELECT 1 FROM enrollments e JOIN children k ON k.id = e.child_id JOIN courses c ON c.id = e.course_id"
        " WHERE k.family_id = ? AND e.child_id != ? AND c.term = ? AND e.status = 'enrolled'",
        (joining["family_id"], joining["child_id"], joining["term"])).fetchone()
    fee = discounted_fee(course["fee_cents"], date.fromisoformat(course["starts"]), today,
                         sibling is not None)
    db.execute("UPDATE enrollments SET status = 'enrolled', fee_cents = ? WHERE id = ?", (fee, enrollment_id))
    db.executemany(
        "INSERT INTO installments (enrollment_id, due, cents) VALUES (?, ?, ?)",
        [(enrollment_id, due.isoformat(), cents) for due, cents in split(fee, joining["plan"], today)])
