import sqlite3
from datetime import date

from . import fines, holds, notices
from .card_service import CardService


def run(conn: sqlite3.Connection, service: CardService, mailer: notices.Mailer, today: date) -> None:
    """The nightly job. `today` is the day that has just begun; a second run repeats nothing."""
    fines.settle(conn, service)
    holds.expire(conn, today)
    notices.send_ready(conn, mailer)  # after expire, so the next patron in line hears tonight
    notices.send_reminders(conn, mailer, today)
