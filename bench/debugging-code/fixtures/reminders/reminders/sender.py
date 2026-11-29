"""Send the reminders that are due."""

from concurrent.futures import ThreadPoolExecutor

from . import clock
from .schedule import due_today

MAX_WORKERS = 4


def send_due(invoices, transport):
    """Send every reminder due today through `transport`; return how many were sent."""
    due = due_today(invoices, clock.today())
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        results = list(pool.map(transport.send, (inv["number"] for inv in due)))
    return sum(1 for ok in results if ok)
