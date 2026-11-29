"""When a reminder is due."""

from datetime import timedelta

REMINDER_BUSINESS_DAYS = 3
WEEKEND = (5, 6)  # Saturday, Sunday


def add_business_days(start, days):
    """Return the date `days` business days after `start`."""
    result = start + timedelta(days=days)
    while result.weekday() in WEEKEND:
        result += timedelta(days=1)
    return result


def reminder_date(invoice_date):
    """The date the first reminder for an invoice goes out."""
    return add_business_days(invoice_date, REMINDER_BUSINESS_DAYS)


def due_today(invoices, today):
    """The unpaid invoices whose reminder goes out today."""
    return [inv for inv in invoices if not inv["paid"] and reminder_date(inv["date"]) == today]
