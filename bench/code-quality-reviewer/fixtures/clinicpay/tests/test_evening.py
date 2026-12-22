import logging
from datetime import date

from clinicpay import claims, evening, payments
from clinicpay.portal import Remittance
from tests.support import MARCH_2, ClinicTest


class EveningTest(ClinicTest):
    def setUp(self):
        super().setUp()
        logging.disable(logging.WARNING)
        self.addCleanup(logging.disable, logging.NOTSET)

    def run_evening(self, day):
        evening.run(self.conn, self.portal, self.mailer, day)

    def test_sends_claims_and_books_remittances(self):
        invoice_id = self.issue(1, 50000)
        claims.prepare(self.conn, invoice_id, MARCH_2)
        self.run_evening(MARCH_2)
        self.assertEqual(len(self.portal.submitted), 1)
        self.portal.posted.append(Remittance("R1", "C1", 40000, date(2026, 3, 5), True))
        self.portal.posted.append(Remittance("R2", "PAPER-9", 9900, date(2026, 3, 5), True))
        self.run_evening(date(2026, 3, 5))
        self.assertEqual(self.due(invoice_id), 20000)

    def test_portal_down_leaves_its_work_for_tomorrow_and_still_reminds(self):
        self.issue(2, 10000, date(2026, 2, 16))
        claims.prepare(self.conn, self.issue(1, 50000), MARCH_2)
        self.portal.is_down = True
        self.run_evening(MARCH_2)
        self.assertEqual(len(self.mailer.sent), 1)
        self.portal.is_down = False
        self.run_evening(date(2026, 3, 3))
        self.assertEqual(len(self.portal.submitted), 1)

    def test_reminds_every_two_weeks_until_paid(self):
        self.issue(2, 10000)
        for day in (15, 16, 17, 29, 30):
            self.run_evening(date(2026, 3, day))
        self.assertEqual(len(self.mailer.sent), 2)
        self.assertIn("EUR 120.00", self.mailer.sent[0][2])
        payments.receive(self.conn, 1, 12000, "card", date(2026, 3, 31))
        self.run_evening(date(2026, 4, 13))
        self.assertEqual(len(self.mailer.sent), 2)

    def test_unsent_reminder_goes_out_the_next_evening(self):
        self.issue(2, 10000)
        self.mailer.is_down = True
        self.run_evening(date(2026, 3, 16))
        self.mailer.is_down = False
        self.run_evening(date(2026, 3, 17))
        self.assertEqual(len(self.mailer.sent), 1)
