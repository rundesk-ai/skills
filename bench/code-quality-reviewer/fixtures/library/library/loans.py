import sqlite3
from datetime import date, timedelta
from typing import List, NamedTuple, Optional

from . import fines, holds
from .errors import DeskError
from .open_days import OpenDays

LOAN_DAYS = {"book": 21, "dvd": 7}
FINE_PER_DAY = {"book": 20, "dvd": 100}
MOST_FINE_PER_LOAN = 1000
MOST_OWED_TO_BORROW = 1000
MOST_RENEWALS = 2

OPEN_LOANS = """
SELECT loans.*, titles.id AS title_id, titles.name AS title, titles.kind,
       patrons.name AS patron, patrons.is_child
FROM loans
JOIN copies ON copies.barcode = loans.barcode
JOIN titles ON titles.id = copies.title_id
JOIN patrons ON patrons.id = loans.patron_id
WHERE loans.returned_on IS NULL
"""


class Return(NamedTuple):
    fine_cents: int
    hold_for: Optional[str]  # the patron whose hold the copy goes on the shelf for


def of_patron(conn: sqlite3.Connection, patron_id: int) -> List[sqlite3.Row]:
    """What the patron has out, soonest due first."""
    return conn.execute(OPEN_LOANS + "AND loans.patron_id = ? ORDER BY loans.due_on, loans.id",
                        (patron_id,)).fetchall()


def late(conn: sqlite3.Connection, today: date) -> List[sqlite3.Row]:
    """Every loan past its due date, longest late first."""
    return conn.execute(OPEN_LOANS + "AND loans.due_on < ? ORDER BY loans.due_on, loans.id",
                        (today.isoformat(),)).fetchall()


def fine_cents(days: OpenDays, loan: sqlite3.Row, today: date) -> int:
    """What the loan's patron owes for it when the copy comes back today."""
    if loan["is_child"]:
        return 0
    days_late = days.count(date.fromisoformat(loan["due_on"]), today)
    return min(days_late * FINE_PER_DAY[loan["kind"]], MOST_FINE_PER_LOAN)


def check_out(conn: sqlite3.Connection, days: OpenDays, barcode: str, patron_id: int,
              today: date) -> date:
    """Lends the copy to the patron, ends their hold on its title, and returns the due date."""
    if _open_loan(conn, barcode):
        raise DeskError("This copy is still on loan. Check it in first.")
    if holds.shelved_for_another(conn, barcode, patron_id):
        raise DeskError("This copy is on the hold shelf for another patron.")
    if fines.balance(conn, patron_id) >= MOST_OWED_TO_BORROW:
        raise DeskError("This patron owes too much in fines to borrow.")
    title = conn.execute("SELECT titles.* FROM titles JOIN copies ON copies.title_id = titles.id"
                         " WHERE copies.barcode = ?", (barcode,)).fetchone()
    due_on = _due_date(days, title["kind"], today)
    with conn:
        conn.execute("INSERT INTO loans (barcode, patron_id, out_on, due_on) VALUES (?, ?, ?, ?)",
                     (barcode, patron_id, today.isoformat(), due_on.isoformat()))
        holds.pick_up(conn, title["id"], patron_id, barcode, today)
    return due_on


def renewal_refusal(conn: sqlite3.Connection, loan: sqlite3.Row, today: date) -> Optional[str]:
    """Why the loan cannot be renewed today, or None when it can."""
    if loan["due_on"] < today.isoformat():
        return "This loan is late."
    if loan["renewals"] >= MOST_RENEWALS:
        return "This loan has been renewed twice."
    if holds.anyone_waiting(conn, loan["title_id"]):
        return "Another patron is waiting for this title."
    return None


def renew(conn: sqlite3.Connection, days: OpenDays, barcode: str, today: date) -> date:
    """Starts a new loan period today and returns the new due date."""
    loan = _require_open_loan(conn, barcode)
    refusal = renewal_refusal(conn, loan, today)
    if refusal:
        raise DeskError(refusal)
    due_on = _due_date(days, loan["kind"], today)
    with conn:
        conn.execute("UPDATE loans SET due_on = ?, renewals = renewals + 1 WHERE id = ?",
                     (due_on.isoformat(), loan["id"]))
    return due_on


def check_in(conn: sqlite3.Connection, days: OpenDays, barcode: str, today: date) -> Return:
    """Takes the copy back, charges any fine, and gives the copy to the first patron waiting."""
    loan = _require_open_loan(conn, barcode)
    cents = fine_cents(days, loan, today)
    with conn:
        conn.execute("UPDATE loans SET returned_on = ? WHERE id = ?", (today.isoformat(), loan["id"]))
        if cents:
            conn.execute("INSERT INTO fines (loan_id, patron_id, cents) VALUES (?, ?, ?)",
                         (loan["id"], loan["patron_id"], cents))
        hold_for = holds.shelve(conn, barcode, today)
    return Return(cents, hold_for)


def _due_date(days: OpenDays, kind: str, today: date) -> date:
    return days.next_open(today + timedelta(days=LOAN_DAYS[kind]))


def _open_loan(conn: sqlite3.Connection, barcode: str) -> Optional[sqlite3.Row]:
    return conn.execute(OPEN_LOANS + "AND loans.barcode = ?", (barcode,)).fetchone()


def _require_open_loan(conn: sqlite3.Connection, barcode: str) -> sqlite3.Row:
    loan = _open_loan(conn, barcode)
    if loan is None:
        raise DeskError("This copy is not on loan.")
    return loan
