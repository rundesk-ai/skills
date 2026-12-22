from gym.gateway import Gateway, Refund
from gym.mail import Mailer, MailRefused


class FakeGateway(Gateway):
    """Raises each of `answers` in turn, then accepts everything."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.charges = []
        self.refunds = []

    def charge(self, card_token, cents, reference):
        if self.answers:
            raise self.answers.pop(0)
        self.charges.append((card_token, cents, reference))
        return f"ch_{len(self.charges)}"

    def refund(self, charge_id, cents, reference):
        self.refunds.append((charge_id, cents))
        return Refund(f"re_{len(self.refunds)}", True)


class FakeMailer(Mailer):
    def __init__(self, refuses=()):
        self.refuses = refuses
        self.sent = []

    def send(self, to, subject, body):
        if to in self.refuses:
            raise MailRefused("no such mailbox")
        self.sent.append((to, subject))
