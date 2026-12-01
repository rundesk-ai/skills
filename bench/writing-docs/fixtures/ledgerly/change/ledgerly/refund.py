"""Refunds of paid invoices."""
import datetime as dt

from ledgerly import mail, store

WINDOW_DAYS = 30  # a refund is refused this many days after the invoice was paid


class RefundRefused(Exception):
    pass


def issue_refund(invoice_id, amount=None):
    """Refund all of a paid invoice, or part of it, and email the client a receipt."""
    data = store.load()
    invoice = data[invoice_id]
    if invoice["paid"] is None:
        raise RefundRefused("the invoice is not paid")
    paid = dt.date.fromisoformat(invoice["paid"])
    if (dt.date.today() - paid).days > WINDOW_DAYS:
        raise RefundRefused(f"paid more than {WINDOW_DAYS} days ago")
    left = invoice["total"] - invoice["refunded"]
    amount = left if amount is None else amount
    if amount > left:
        raise RefundRefused(f"only {left:.2f} is left to refund")
    invoice["refunded"] += amount
    store.save(data)
    send_receipt(invoice["client"], invoice_id, amount)
    return amount


def send_receipt(client, invoice_id, amount):
    mail.send(client, f"Refund of {amount:.2f} on invoice {invoice_id}")
