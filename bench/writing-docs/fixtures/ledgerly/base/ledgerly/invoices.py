"""Creating and sending invoices."""
import datetime as dt
import uuid

from ledgerly import mail, store

DUE_DAYS = 14  # an invoice is due two weeks after it is created


def create(client, hours, rate):
    """Create an unpaid invoice for hours worked at an hourly rate, rounded to the cent."""
    data = store.load()
    invoice_id = uuid.uuid4().hex[:8]
    created = dt.date.today()
    data[invoice_id] = {
        "client": client,
        "total": round(hours * rate, 2),
        "created": created.isoformat(),
        "due": (created + dt.timedelta(days=DUE_DAYS)).isoformat(),
        "paid": None,
        "refunded": 0.0,
    }
    store.save(data)
    return invoice_id


def send(invoice_id):
    """Email the invoice to its client."""
    invoice = store.load()[invoice_id]
    mail.send(invoice["client"], f"Invoice {invoice_id}: {invoice['total']:.2f} due {invoice['due']}")
