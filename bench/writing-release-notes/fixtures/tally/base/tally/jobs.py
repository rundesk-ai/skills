"""Background jobs, run by the scheduler every few minutes."""
from . import invoices

def queue_reminders(db, mailer):
    for account in db.query("SELECT * FROM accounts WHERE reminders = 1"):
        for inv in db.query("SELECT * FROM invoices WHERE account = ? AND paid = 0", account["id"]):
            mailer.schedule(to=inv["client_email"], template="reminder", invoice=inv,
                            at=invoices.reminder_send_time(inv, account))
