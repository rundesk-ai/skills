import logging
import sqlite3
from datetime import date

from . import claims, reminders
from .portal import Portal, PortalDown

log = logging.getLogger(__name__)


def run(conn: sqlite3.Connection, portal: Portal, mailer: reminders.Mailer, today: date) -> None:
    """The evening job: sends claims, books what insurers paid, then reminds owners."""
    try:
        claims.send_ready(conn, portal, today)
        collect_remittances(conn, portal, today)
    except PortalDown:
        log.warning("The insurers' portal is down; tomorrow's run carries on")
    reminders.send_due(conn, mailer, today)


def collect_remittances(conn: sqlite3.Connection, portal: Portal, today: date) -> None:
    """Books every remittance posted since the last time the portal answered."""
    asked_on = conn.execute("SELECT asked_on FROM portal_cursor").fetchone()["asked_on"]
    for remittance in portal.remittances(after=date.fromisoformat(asked_on)):
        claims.record_remittance(conn, remittance)
    with conn:
        conn.execute("UPDATE portal_cursor SET asked_on = ?", (today.isoformat(),))
