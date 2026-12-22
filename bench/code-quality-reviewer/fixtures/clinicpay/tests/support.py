import unittest
from datetime import date

from clinicpay import invoices, store
from clinicpay.invoices import Line
from clinicpay.portal import Portal, PortalDown
from clinicpay.reminders import MailError, Mailer

MARCH_2 = date(2026, 3, 2)


class FakePortal(Portal):
    def __init__(self):
        self.is_down = False
        self.submitted = []
        self.posted = []

    def submit(self, policy_number, invoice_id, cents):
        self._answer()
        self.submitted.append((policy_number, invoice_id, cents))
        return f"C{len(self.submitted)}"

    def remittances(self, after):
        self._answer()
        return [remittance for remittance in self.posted if remittance.paid_on > after]

    def _answer(self):
        if self.is_down:
            raise PortalDown()


class FakeMailer(Mailer):
    def __init__(self):
        self.is_down = False
        self.sent = []

    def send(self, to, subject, body):
        if self.is_down:
            raise MailError()
        self.sent.append((to, subject, body))


class ClinicTest(unittest.TestCase):
    """A clinic with Ada, who has Luna, insured at 80% after 5000 cents, and Rex, uninsured."""

    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO owners VALUES (1, 'Ada', 'ada@example.org')")
            self.conn.execute("INSERT INTO pets VALUES (1, 1, 'Luna', NULL), (2, 1, 'Rex', NULL)")
            self.conn.execute("INSERT INTO policies VALUES (1, 1, 'P-77', 80, 5000)")
        self.portal = FakePortal()
        self.mailer = FakeMailer()

    def issue(self, pet_id, net_cents, day=MARCH_2):
        return invoices.issue(self.conn, pet_id, [Line("Consultation", 1, net_cents)], day)

    def due(self, invoice_id):
        return invoices.due_cents(self.conn, invoice_id)
