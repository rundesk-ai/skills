import sqlite3

from .billing import bill_due, retry_failed
from .classes import NOTICE
from .dates import add_days
from .gateway import Gateway
from .mail import Mailer, tell


def run(conn: sqlite3.Connection, gateway: Gateway, mailer: Mailer, today: str) -> dict:
    """The 02:00 job: this month's billing, second tries, then reminders for tomorrow's classes."""
    return {
        "paid": bill_due(conn, gateway, mailer, today),
        "recovered": retry_failed(conn, gateway, mailer, today),
        "reminded": remind(conn, mailer, add_days(today, 1)),
    }


def remind(conn: sqlite3.Connection, mailer: Mailer, day: str) -> int:
    """Reminds everyone with a place in one of the day's classes; returns how many were reached."""
    places = conn.execute(
        "SELECT m.email, c.title, c.starts_at FROM bookings b"
        " JOIN members m ON m.id = b.member_id JOIN classes c ON c.id = b.class_id"
        " WHERE b.status = 'booked' AND substr(c.starts_at, 1, 10) = ? AND c.canceled = 0"
        " ORDER BY c.starts_at, b.id", (day,)).fetchall()
    hours = NOTICE.seconds // 3600
    return sum(tell(mailer, place["email"], f"{place['title']} tomorrow",
                    f"Your class starts at {place['starts_at'][11:]}. Cancel at least {hours} hours"
                    " before to keep your credit.")
               for place in places)
