"""Invoice list, PDF and reminders for Tally."""
from datetime import datetime, timezone

def list_invoices(db, account):
    rows = db.query("SELECT * FROM invoices WHERE account = ?", account["id"])
    for r in rows:
        r["client"] = db.query_one("SELECT * FROM clients WHERE id = ?", r["client_id"])
    return rows

def render_pdf(invoice, account):
    return {"title": f"Invoice {invoice['number']}", "lines": invoice["lines"],
            "total": str(invoice["total"])}

def reminder_send_time(invoice, account):
    # Reminders go out at midnight on the due date.
    due = invoice["due_date"]
    return datetime(due.year, due.month, due.day, tzinfo=timezone.utc)
