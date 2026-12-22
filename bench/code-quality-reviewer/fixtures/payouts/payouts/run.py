"""The steps of one weekly run: list the payouts, send each one, copy each receipt."""
from payouts import bank_adapter
from payouts.models import Payout


def weekly_payouts(payees, owed_cents, week):
    """A payout for every payee who is owed something and is not blocked. Sends nothing.

    `week` is the week paid for, such as "2026-W10".
    """
    return [
        Payout(payee_id=p.payee_id, amount_cents=owed_cents[p.payee_id], reference=f"{week}-{p.payee_id}")
        for p in payees
        if owed_cents.get(p.payee_id, 0) > 0 and not p.is_blocked
    ]


def send_payout(payee, payout, send, now):
    """Asks the bank to pay one payout. `send` posts a bank request and raises when it fails.

    Raises ValueError for a payee blocked since the payout was listed, or a payout that is not theirs.
    """
    if payout.payee_id != payee.payee_id:
        raise ValueError(f"payout {payout.reference} is not for payee {payee.payee_id}")
    if payee.is_blocked:
        raise ValueError(f"payee {payee.payee_id} is blocked")
    if payout.paid_at is None:
        payout.paid_at = now
    send(bank_adapter.to_bank_request(payee, payout))


def record_receipt(payout, receipt):
    """Copy what the bank said onto the payout."""
    payout.settled_at, payout.chargeback_cents = bank_adapter.from_bank_receipt(receipt)
    return payout
