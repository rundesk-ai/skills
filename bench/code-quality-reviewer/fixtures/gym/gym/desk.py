import sqlite3
from typing import List

from .classes import is_frozen, upcoming
from .db import fetch


def member_card(conn: sqlite3.Connection, member_id: int, now: str) -> dict:
    """What the front desk sees when a member checks in."""
    member = fetch(conn, "members", member_id)
    frozen = is_frozen(conn, member_id, now[:10])
    owed = conn.execute("SELECT COALESCE(SUM(cents), 0) FROM invoices WHERE member_id = ?"
                        " AND status = 'failed'", (member_id,)).fetchone()[0]
    return {
        "name": member["name"],
        "may_enter": member["status"] == "active" and not frozen,
        "status": "frozen" if frozen and member["status"] == "active" else member["status"],
        "credits": member["credits"],
        "owed_cents": owed,
        "classes": [row["starts_at"] for row in upcoming(conn, member_id, now, "9999")
                    if row["status"] == "booked"],
    }


def owing(conn: sqlite3.Connection) -> List[sqlite3.Row]:
    """Everyone with a failed invoice, former members included, the largest debt first."""
    return conn.execute(
        "SELECT m.id, m.name, m.status, SUM(i.cents) AS owed_cents FROM invoices i"
        " JOIN members m ON m.id = i.member_id WHERE i.status = 'failed'"
        " GROUP BY m.id ORDER BY owed_cents DESC, m.id").fetchall()


def takings(conn: sqlite3.Connection, day: str) -> dict:
    """The day's money in cents: membership and packs taken, less packs given back."""
    def total(query: str) -> int:
        return conn.execute(query, (day,)).fetchone()[0]

    memberships = total("SELECT COALESCE(SUM(cents), 0) FROM invoices WHERE paid_on = ?")
    packs = total("SELECT COALESCE(SUM(cents), 0) FROM packs WHERE bought_on = ?"
                  " AND charge_id IS NOT NULL")
    refunds = total("SELECT COALESCE(SUM(cents), 0) FROM packs WHERE refunded_on = ?")
    return {"memberships": memberships, "packs": packs, "refunds": refunds,
            "total": memberships + packs - refunds}
