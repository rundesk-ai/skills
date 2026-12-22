class PayrollError(Exception):
    """Something the clerk or manager has to put right; the message is shown to them."""


class BankDown(Exception):
    """Raised by the bank's client when a file could not be handed over. None of it was paid."""
