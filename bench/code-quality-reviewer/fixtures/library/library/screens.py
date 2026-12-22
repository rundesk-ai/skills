"""What the desk program shows on screen, as plain dicts and lists."""
import sqlite3
from datetime import date
from typing import Any, Dict, List

from . import fines, holds, loans
from .open_days import OpenDays


def account(conn: sqlite3.Connection, patron_id: int, today: date) -> Dict[str, Any]:
    """One patron's loans, holds and balance."""
    return {
        "loans": [{
            "barcode": loan["barcode"],
            "title": loan["title"],
            "out_on": loan["out_on"],
            "due_on": loan["due_on"],
            "is_late": loan["due_on"] < today.isoformat(),
            "renewal_refusal": loans.renewal_refusal(conn, loan, today),
        } for loan in loans.of_patron(conn, patron_id)],
        "holds": [{
            "title": hold["title"],
            "placed_on": hold["placed_on"],
            "is_ready": hold["status"] == "ready",
            "pickup_by": hold["pickup_by"],
            "place_in_line": hold["ahead"] + 1 if hold["status"] == "waiting" else None,
        } for hold in holds.of_patron(conn, patron_id)],
        "owes_cents": fines.balance(conn, patron_id),
    }


def late_list(conn: sqlite3.Connection, days: OpenDays, today: date) -> List[Dict[str, Any]]:
    """The patrons to phone about late copies, with the fine each would pay today."""
    return [{
        "patron": loan["patron"],
        "title": loan["title"],
        "due_on": loan["due_on"],
        "fine_cents": loans.fine_cents(days, loan, today),
    } for loan in loans.late(conn, today)]
