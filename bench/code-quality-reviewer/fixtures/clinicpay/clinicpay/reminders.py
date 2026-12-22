import logging
import sqlite3
from datetime import date, timedelta

from .wording import euros

EVERY = timedelta(days=14)

log = logging.getLogger(__name__)


class MailError(Exception):
    """The mail service is down and took nothing."""


class Mailer:
    """The mail service's client. The evening job passes the real one, and tests pass a fake."""

    def send(self, to: str, subject: str, body: str) -> None:
        raise NotImplementedError


def send_due(conn: sqlite3.Connection, mailer: Mailer, today: date) -> None:
    """Reminds owners of each invoice whose share is still unpaid after two weeks."""
    overdue = conn.execute(
        "SELECT owner_shares.*, pets.name AS pet, owners.name AS owner, owners.email"
        " FROM owner_shares JOIN pets ON pets.id = owner_shares.pet_id"
        " JOIN owners ON owners.id = owner_shares.owner_id"
        " WHERE due_cents > 0 AND COALESCE(reminded_on, issued_on) <= ? ORDER BY invoice_id",
        ((today - EVERY).isoformat(),)).fetchall()
    for invoice in overdue:
        body = (f"Dear {invoice['owner']},\n\n"
                f"EUR {euros(invoice['due_cents'])} is still to pay on invoice {invoice['invoice_id']}"
                f" of {invoice['issued_on']} for {invoice['pet']}.")
        try:
            mailer.send(invoice["email"], f"Invoice {invoice['invoice_id']} is unpaid", body)
        except MailError:
            log.warning("The reminder for invoice %s was not sent", invoice["invoice_id"])
            continue
        with conn:
            conn.execute("UPDATE invoices SET reminded_on = ? WHERE id = ?",
                         (today.isoformat(), invoice["invoice_id"]))
