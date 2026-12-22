import logging
import sqlite3
from datetime import date, timedelta
from typing import List

from . import invoices
from .errors import AccountError
from .portal import Portal, Remittance

SLOW_AFTER = timedelta(days=45)

log = logging.getLogger(__name__)


def prepare(conn: sqlite3.Connection, invoice_id: int, today: date) -> int:
    """Readies a claim for the evening job to send and returns the cents it asks for."""
    invoice = conn.execute(
        "SELECT invoices.total_cents, policies.* FROM invoices"
        " LEFT JOIN policies ON policies.pet_id = invoices.pet_id WHERE invoices.id = ?",
        (invoice_id,)).fetchone()
    if invoice["policy_number"] is None:
        raise AccountError("This pet has no insurance policy.")
    if conn.execute("SELECT 1 FROM claims WHERE invoice_id = ?", (invoice_id,)).fetchone():
        raise AccountError("This invoice already has a claim.")
    excess = 0 if _excess_is_used(conn, invoice["id"], today.year) else invoice["excess_cents"]
    cents = (invoice["total_cents"] - excess) * invoice["percent"] // 100
    if cents <= 0:
        raise AccountError("This invoice does not pass the policy's excess.")
    if cents > invoices.due_cents(conn, invoice_id):
        raise AccountError("The owner has already paid part of what the insurer would pay.")
    with conn:
        conn.execute(
            "INSERT INTO claims (invoice_id, policy_id, prepared_on, claimed_cents)"
            " VALUES (?, ?, ?, ?)", (invoice_id, invoice["id"], today.isoformat(), cents))
    return cents


def send_ready(conn: sqlite3.Connection, portal: Portal, today: date) -> None:
    """Submits every claim that is ready and keeps the number the portal gives it."""
    ready = conn.execute(
        "SELECT claims.id, claims.invoice_id, claims.claimed_cents, policies.policy_number"
        " FROM claims JOIN policies ON policies.id = claims.policy_id"
        " WHERE claims.status = 'ready' ORDER BY claims.id").fetchall()
    with conn:
        for claim in ready:
            number = portal.submit(claim["policy_number"], claim["invoice_id"],
                                   claim["claimed_cents"])
            conn.execute("UPDATE claims SET status = 'sent', number = ?, sent_on = ? WHERE id = ?",
                         (number, today.isoformat(), claim["id"]))


def record_remittance(conn: sqlite3.Connection, remittance: Remittance) -> None:
    """Books an insurer's payment. The claim stays open until the final one."""
    claim = conn.execute("SELECT id FROM claims WHERE number = ?",
                         (remittance.claim_number,)).fetchone()
    if claim is None:
        log.info("Remittance %s is for a claim sent on paper", remittance.id)
        return
    with conn:
        conn.execute("INSERT OR IGNORE INTO remittances (id, claim_id, cents, paid_on)"
                     " VALUES (?, ?, ?, ?)",
                     (remittance.id, claim["id"], remittance.cents, remittance.paid_on.isoformat()))
        if remittance.is_final:
            paid = conn.execute("SELECT SUM(cents) FROM remittances WHERE claim_id = ?",
                                (claim["id"],)).fetchone()[0]
            conn.execute("UPDATE claims SET status = ? WHERE id = ?",
                         ("settled" if paid else "rejected", claim["id"]))


def slow(conn: sqlite3.Connection, today: date) -> List[sqlite3.Row]:
    """The claims to phone the insurer about: sent 45 days ago or more and still open."""
    return conn.execute(
        "SELECT claims.number, claims.sent_on, claims.claimed_cents, owners.name AS owner"
        " FROM claims JOIN invoices ON invoices.id = claims.invoice_id"
        " JOIN pets ON pets.id = invoices.pet_id JOIN owners ON owners.id = pets.owner_id"
        " WHERE claims.status = 'sent' AND claims.sent_on <= ? ORDER BY claims.sent_on, claims.id",
        ((today - SLOW_AFTER).isoformat(),)).fetchall()


def _excess_is_used(conn: sqlite3.Connection, policy_id: int, year: int) -> bool:
    return conn.execute(
        "SELECT 1 FROM claims WHERE policy_id = ? AND substr(prepared_on, 1, 4) = ?"
        " AND status <> 'rejected'", (policy_id, str(year))).fetchone() is not None
