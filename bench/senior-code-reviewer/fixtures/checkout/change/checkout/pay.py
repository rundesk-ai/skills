import sqlite3
from typing import Dict, Tuple

from . import orders
from .gateway import Declined, Gateway


def pay(conn: sqlite3.Connection, gateway: Gateway, customer: str, order_id: int,
        card_token: str) -> Tuple[int, Dict]:
    """Answers the Pay button: charges the order's total and marks the order paid."""
    try:
        order = orders.get_order(conn, customer, order_id)
    except orders.NotFound:
        return 404, {"error": "order not found"}
    if order["status"] == "paid":
        return 409, {"error": "this order is already paid"}
    try:
        charge_id = gateway.charge(card_token, order["total_cents"])
    except Declined:
        return 402, {"error": "the card was declined"}
    with conn:
        conn.execute("UPDATE orders SET status = 'paid', charge_id = ? WHERE id = ?",
                     (charge_id, order_id))
    return 200, {"id": order_id, "status": "paid"}
