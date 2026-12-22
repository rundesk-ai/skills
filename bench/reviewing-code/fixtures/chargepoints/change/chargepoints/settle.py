import logging
import secrets
import sqlite3
from typing import Callable

from . import price, store, worker
from .provider import Declined, Provider

log = logging.getLogger(__name__)


def settle(conn: sqlite3.Connection, provider: Provider, session_id: int) -> None:
    """Charges a finished session to the driver's card, unless it is already paid."""
    session = store.get(conn, session_id)
    if session["paid_cents"] is not None:
        return
    cents = price.session_cents(session["watt_hours"], session["cents_per_kwh"])
    if cents == 0:
        store.mark_paid(conn, session_id, 0, "")
        return
    key = f"session-{session_id}-{secrets.token_hex(8)}"
    try:
        receipt = provider.charge(session["card"], cents, key)
    except Declined:
        log.warning("card declined for session %d", session_id)
        return
    store.mark_paid(conn, session_id, cents, receipt)


def finished(conn: sqlite3.Connection, provider: Provider, session_id: int,
             run: Callable[..., bool] = worker.run) -> bool:
    """The job a station queues when a driver unplugs."""
    return run(lambda: settle(conn, provider, session_id))
