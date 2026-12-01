"""Reminder emails for overdue invoices."""
import datetime as dt

from ledgerly import mail, store

REMINDER_EVERY_DAYS = 7  # an overdue invoice is reminded at most once a week


def send_reminders():
    """Email each client with an unpaid invoice past its due date, once a week at most."""
    data = store.load()
    today = dt.date.today()
    sent = 0
    for invoice_id, inv in data.items():
        if inv["paid"] or dt.date.fromisoformat(inv["due"]) >= today:
            continue
        last = inv.get("reminded")
        if last and (today - dt.date.fromisoformat(last)).days < REMINDER_EVERY_DAYS:
            continue
        mail.send(inv["client"], f"Invoice {invoice_id} is overdue")
        inv["reminded"] = today.isoformat()
        sent += 1
    store.save(data)
    return sent
