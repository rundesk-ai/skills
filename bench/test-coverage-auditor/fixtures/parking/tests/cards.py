from parking.errors import CardDeclined


class FakeCards:
    """The card terminal: keeps what it charged and paid back, and can refuse a payment."""

    def __init__(self):
        self.charges = []
        self.refunds = []
        self.declining = False

    def charge(self, cents):
        if self.declining:
            raise CardDeclined("Your bank refused the payment.")
        self.charges.append(cents)

    def refund(self, cents):
        self.refunds.append(cents)
