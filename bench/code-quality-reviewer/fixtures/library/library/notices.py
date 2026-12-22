import logging
import sqlite3
from datetime import date, timedelta

REMINDER_DAYS = 2

log = logging.getLogger(__name__)


class MailError(Exception):
    """The mail service is down and took nothing."""


class Mailer:
    """The mail service's client. The nightly job passes the real one, and tests pass a fake."""

    def send(self, to: str, subject: str, body: str) -> None:
        raise NotImplementedError


def send_reminders(conn: sqlite3.Connection, mailer: Mailer, today: date) -> None:
    """Reminds patrons of loans due today or in the next two days, once for each due date."""
    loans = conn.execute(
        "SELECT loans.id, loans.due_on, titles.name AS title, patrons.email FROM loans"
        " JOIN copies ON copies.barcode = loans.barcode"
        " JOIN titles ON titles.id = copies.title_id"
        " JOIN patrons ON patrons.id = loans.patron_id"
        " WHERE loans.returned_on IS NULL AND loans.due_on BETWEEN ? AND ?"
        " AND loans.reminded_for IS NOT loans.due_on ORDER BY loans.id",
        (today.isoformat(), (today + timedelta(days=REMINDER_DAYS)).isoformat())).fetchall()
    for loan in loans:
        try:
            mailer.send(loan["email"], f"{loan['title']} is due soon",
                        f"Please bring back {loan['title']} by {loan['due_on']}.")
        except MailError:
            log.warning("The reminder for loan %s was not sent", loan["id"])
            continue
        with conn:
            conn.execute("UPDATE loans SET reminded_for = ? WHERE id = ?",
                         (loan["due_on"], loan["id"]))


def send_ready(conn: sqlite3.Connection, mailer: Mailer) -> None:
    """Tells each patron whose copy is on the hold shelf, once."""
    holds = conn.execute(
        "SELECT holds.id, holds.pickup_by, titles.name AS title, patrons.email FROM holds"
        " JOIN titles ON titles.id = holds.title_id"
        " JOIN patrons ON patrons.id = holds.patron_id"
        " WHERE holds.status = 'ready' AND holds.is_told = 0 ORDER BY holds.id").fetchall()
    for hold in holds:
        try:
            mailer.send(hold["email"], f"{hold['title']} is ready for you",
                        f"Your copy of {hold['title']} is at the desk until {hold['pickup_by']}.")
        except MailError:
            log.warning("The notice for hold %s was not sent", hold["id"])
            continue
        with conn:
            conn.execute("UPDATE holds SET is_told = 1 WHERE id = ?", (hold["id"],))
