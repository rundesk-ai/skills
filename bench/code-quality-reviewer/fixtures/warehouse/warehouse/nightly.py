import logging
import sqlite3
from datetime import datetime

from . import receiving, reorder, summary
from .clock import day_of, stamp
from .supplier import Supplier, SupplierDown

log = logging.getLogger(__name__)


def run(conn: sqlite3.Connection, supplier: Supplier, now: datetime) -> str:
    """The 23:30 job: takes in deliveries, orders what is low and returns the day's summary.

    When the supplier does not answer, the summary still goes out, and the next night catches up.
    """
    at = stamp(now)
    try:
        receiving.receive_deliveries(conn, supplier, day_of(now), at)
    except SupplierDown as exc:
        log.warning("deliveries not read to the end: %s", exc)
    reorder.place_orders(conn, at)
    try:
        reorder.send_orders(conn, supplier, at)
    except SupplierDown as exc:
        log.warning("orders not all sent: %s", exc)
    return summary.as_text(summary.daily(conn, now))
