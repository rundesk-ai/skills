import sqlite3
from datetime import date
from typing import Dict

from .card_service import CardService, CardTimeout
from .errors import DeskError

ATTEMPTS = 3


def balance(conn: sqlite3.Connection, patron_id: int) -> int:
    """The cents the patron owes: every fine less every payment that went through."""
    return conn.execute(
        "SELECT (SELECT COALESCE(SUM(cents), 0) FROM fines WHERE patron_id = :patron)"
        " - (SELECT COALESCE(SUM(cents), 0) FROM payments"
        "    WHERE patron_id = :patron AND status = 'paid')",
        {"patron": patron_id}).fetchone()[0]


def pay_cash(conn: sqlite3.Connection, patron_id: int, cents: int, today: date) -> None:
    _add_payment(conn, patron_id, cents, "cash", "paid", today)


def pay_card(conn: sqlite3.Connection, service: CardService, card: str, patron_id: int, cents: int,
             today: date) -> str:
    """Charges the card and returns the payment's status: paid, failed when the card was declined, or
    pending when the service gave no answer, which `settle` finds out at night."""
    payment_id = _add_payment(conn, patron_id, cents, "card", "pending", today)
    for _ in range(ATTEMPTS):
        try:
            accepted = service.charge(card, cents, _reference(payment_id))
        except CardTimeout:
            continue
        return _finish(conn, payment_id, accepted)
    return "pending"


def settle(conn: sqlite3.Connection, service: CardService) -> None:
    """Asks the card service what became of each pending payment."""
    pending = conn.execute("SELECT id FROM payments WHERE status = 'pending' ORDER BY id").fetchall()
    for payment in pending:
        try:
            charged = service.was_charged(_reference(payment["id"]))
        except CardTimeout:
            continue  # still pending, so the next night asks again
        _finish(conn, payment["id"], charged)


def takings(conn: sqlite3.Connection, year: int, month: int) -> Dict[str, int]:
    """The cents taken in a month under each method, for the town's books."""
    rows = conn.execute(
        "SELECT method, SUM(cents) AS cents FROM payments"
        " WHERE status = 'paid' AND substr(taken_on, 1, 7) = ? GROUP BY method",
        (f"{year}-{month:02d}",))
    return {"cash": 0, "card": 0, **{row["method"]: row["cents"] for row in rows}}


def _add_payment(conn: sqlite3.Connection, patron_id: int, cents: int, method: str, status: str,
                 today: date) -> int:
    if conn.execute("SELECT 1 FROM payments WHERE patron_id = ? AND status = 'pending'",
                    (patron_id,)).fetchone():
        raise DeskError("A card payment from this patron is not confirmed yet. Try again tomorrow.")
    if cents > balance(conn, patron_id):
        raise DeskError("This is more than the patron owes.")
    with conn:
        return conn.execute(
            "INSERT INTO payments (patron_id, cents, method, status, taken_on)"
            " VALUES (?, ?, ?, ?, ?)",
            (patron_id, cents, method, status, today.isoformat())).lastrowid


def _finish(conn: sqlite3.Connection, payment_id: int, charged: bool) -> str:
    status = "paid" if charged else "failed"
    with conn:
        conn.execute("UPDATE payments SET status = ? WHERE id = ?", (status, payment_id))
    return status


def _reference(payment_id: int) -> str:
    return f"library-fine-{payment_id}"
