"""The monthly report."""
import datetime as dt

from ledgerly import store


def monthly():
    """Totals invoiced, paid and overdue for invoices created this month."""
    today = dt.date.today()
    month = [i for i in store.load().values() if i["created"][:7] == today.isoformat()[:7]]
    invoiced = sum(i["total"] for i in month)
    paid = sum(i["total"] for i in month if i["paid"])
    overdue = sum(i["total"] for i in month if not i["paid"] and i["due"] < today.isoformat())
    return f"Invoiced {invoiced:.2f}, paid {paid:.2f}, overdue {overdue:.2f}"
