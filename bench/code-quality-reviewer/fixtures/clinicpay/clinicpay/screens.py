"""What the desk program shows on screen, as plain dicts."""
import sqlite3
from typing import Any, Dict

from . import invoices


def owner_account(conn: sqlite3.Connection, owner_id: int) -> Dict[str, Any]:
    """What the owner is asked for today, and the claims still open for their pets."""
    unpaid = invoices.unpaid(conn, owner_id)
    open_claims = conn.execute(
        "SELECT claims.invoice_id, claims.status, claims.claimed_cents FROM claims"
        " JOIN invoices ON invoices.id = claims.invoice_id"
        " JOIN pets ON pets.id = invoices.pet_id"
        " WHERE pets.owner_id = ? AND claims.status IN ('ready', 'sent') ORDER BY claims.id",
        (owner_id,)).fetchall()
    return {
        "to_pay_cents": sum(invoice["due_cents"] for invoice in unpaid),
        "invoices": [{
            "id": invoice["invoice_id"],
            "issued_on": invoice["issued_on"],
            "total_cents": invoice["total_cents"],
            "due_cents": invoice["due_cents"],
        } for invoice in unpaid],
        "open_claims": [dict(claim) for claim in open_claims],
    }
