import logging
import sqlite3

from .dates import add_days, dollars, next_month
from .db import GymError, fetch
from .gateway import Declined, Gateway, GatewayTimeout
from .mail import Mailer, tell

RETRY_AFTER_DAYS = 3
MOST_DECLINES = 4

log = logging.getLogger(__name__)


def bill_due(conn: sqlite3.Connection, gateway: Gateway, mailer: Mailer, today: str) -> int:
    """Invoices and charges every member whose month starts by today; returns how many paid."""
    due = conn.execute("SELECT * FROM members WHERE status != 'left' AND next_bill_on <= ?"
                       " ORDER BY id", (today,)).fetchall()
    return sum(_collect(conn, gateway, mailer, _open_invoice(conn, member), today) for member in due)


def retry_failed(conn: sqlite3.Connection, gateway: Gateway, mailer: Mailer, today: str) -> int:
    """Charges the declined invoices whose next try is due; returns how many paid this time."""
    failed = conn.execute(
        "SELECT * FROM invoices WHERE status = 'failed' AND declines < ? AND retry_on <= ?"
        " ORDER BY id", (MOST_DECLINES, today)).fetchall()
    return sum(_collect(conn, gateway, mailer, invoice, today) for invoice in failed)


def pay_at_desk(conn: sqlite3.Connection, invoice_id: int, today: str) -> None:
    """Records a failed invoice as paid at the front desk, in cash or on the desk's own terminal."""
    invoice = fetch(conn, "invoices", invoice_id)
    if invoice["status"] != "failed":
        raise GymError(f"Invoice {invoice_id} is {invoice['status']}, not failed.")
    with conn:
        conn.execute("UPDATE invoices SET status = 'paid', paid_on = ? WHERE id = ?",
                     (today, invoice_id))
        conn.execute(
            "UPDATE members SET status = 'active' WHERE id = ? AND status = 'suspended'"
            " AND NOT EXISTS (SELECT 1 FROM invoices WHERE member_id = members.id"
            " AND status = 'failed')", (invoice["member_id"],))


def _open_invoice(conn: sqlite3.Connection, member: sqlite3.Row) -> sqlite3.Row:
    """Writes the invoice for the member's coming month and moves billing on to the next."""
    with conn:
        invoice_id = conn.execute(
            "INSERT INTO invoices (member_id, period_start, cents) VALUES (?, ?, ?)",
            (member["id"], member["next_bill_on"], member["monthly_cents"])).lastrowid
        conn.execute("UPDATE members SET next_bill_on = ? WHERE id = ?",
                     (next_month(member["next_bill_on"], member["bill_day"]), member["id"]))
    return fetch(conn, "invoices", invoice_id)


def _collect(conn: sqlite3.Connection, gateway: Gateway, mailer: Mailer, invoice: sqlite3.Row,
             today: str) -> bool:
    """Charges one invoice to the member's card and returns whether it is paid."""
    member = fetch(conn, "members", invoice["member_id"])
    try:
        charge_id = gateway.charge(member["card_token"], invoice["cents"], f"inv-{invoice['id']}")
    except Declined:
        _decline(conn, mailer, member, invoice, today)
        return False
    except GatewayTimeout:
        # The money may have moved, so the member is neither suspended nor marked as paid.
        log.warning("invoice %s: no answer from the gateway", invoice["id"])
        return False
    with conn:
        conn.execute("UPDATE invoices SET status = 'paid', paid_on = ?, charge_id = ? WHERE id = ?",
                     (today, charge_id, invoice["id"]))
    return True


def _decline(conn: sqlite3.Connection, mailer: Mailer, member: sqlite3.Row, invoice: sqlite3.Row,
             today: str) -> None:
    declines = invoice["declines"] + 1
    with conn:
        conn.execute("UPDATE invoices SET status = 'failed', declines = ?, retry_on = ? WHERE id = ?",
                     (declines, add_days(today, RETRY_AFTER_DAYS), invoice["id"]))
        conn.execute("UPDATE members SET status = 'suspended' WHERE id = ? AND status = 'active'",
                     (member["id"],))
    if declines < MOST_DECLINES:
        plan = f"We will try your card again in {RETRY_AFTER_DAYS} days."
    else:
        plan = "Please pay at the front desk."
    tell(mailer, member["email"], "Your payment did not go through",
         f"Your bank declined {dollars(invoice['cents'])}. {plan}")
