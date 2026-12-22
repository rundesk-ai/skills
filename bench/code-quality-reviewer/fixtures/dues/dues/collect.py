import sqlite3
import uuid

from . import store
from .gateway import Declined, Gateway, GatewayTimeout

ATTEMPTS = 3


def collect(conn: sqlite3.Connection, gateway: Gateway, today: str) -> int:
    """Charges every member whose dues are due and returns how many paid."""
    paid = 0
    for member in store.due_members(conn, today):
        try:
            charge_id = _charge(gateway, member)
        except Declined:
            store.mark_declined(conn, member)
            continue
        except GatewayTimeout:
            continue  # still due, so tomorrow night's run tries again
        store.record_payment(conn, member, charge_id)
        paid += 1
    return paid


def _charge(gateway: Gateway, member: sqlite3.Row) -> str:
    """Charges one member's dues, trying again when the gateway times out."""
    for attempt in range(1, ATTEMPTS + 1):
        reference = f"dues-{member['id']}-{uuid.uuid4()}"
        try:
            return gateway.charge(member["card_token"], member["dues_cents"], reference)
        except GatewayTimeout:
            if attempt == ATTEMPTS:
                raise
