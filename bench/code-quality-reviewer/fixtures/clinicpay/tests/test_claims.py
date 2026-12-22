from datetime import date

from clinicpay import claims, payments, screens, statements
from clinicpay.errors import AccountError
from clinicpay.portal import Remittance
from tests.support import MARCH_2, ClinicTest

APRIL_1 = date(2026, 4, 1)


class PrepareTest(ClinicTest):
    def test_claims_the_percentage_after_the_excess(self):
        invoice_id = self.issue(1, 50000)
        self.assertEqual(claims.prepare(self.conn, invoice_id, MARCH_2), 44000)
        self.assertEqual(self.due(invoice_id), 16000)

    def test_excess_comes_off_once_a_year(self):
        claims.prepare(self.conn, self.issue(1, 50000), MARCH_2)
        self.assertEqual(claims.prepare(self.conn, self.issue(1, 10000), APRIL_1), 9600)
        self.assertEqual(claims.prepare(self.conn, self.issue(1, 50000), date(2027, 1, 4)), 44000)

    def test_refuses_what_cannot_be_claimed(self):
        claimed = self.issue(1, 50000)
        claims.prepare(self.conn, claimed, MARCH_2)
        for name, invoice_id in (("uninsured", self.issue(2, 50000)), ("claimed", claimed)):
            with self.subTest(name), self.assertRaises(AccountError):
                claims.prepare(self.conn, invoice_id, MARCH_2)

    def test_refuses_an_invoice_under_the_excess(self):
        with self.assertRaises(AccountError):
            claims.prepare(self.conn, self.issue(1, 4000), MARCH_2)

    def test_refuses_when_the_owner_has_paid_the_insurers_part(self):
        invoice_id = self.issue(1, 50000)
        payments.receive(self.conn, 1, 60000, "card", MARCH_2)
        with self.assertRaises(AccountError):
            claims.prepare(self.conn, invoice_id, MARCH_2)


class RemittanceTest(ClinicTest):
    def setUp(self):
        super().setUp()
        self.invoice_id = self.issue(1, 50000)
        claims.prepare(self.conn, self.invoice_id, MARCH_2)
        claims.send_ready(self.conn, self.portal, MARCH_2)

    def book(self, remittance_id, cents, is_final=True):
        claims.record_remittance(self.conn,
                                 Remittance(remittance_id, "C1", cents, APRIL_1, is_final))

    def status(self):
        return self.conn.execute("SELECT status FROM claims").fetchone()["status"]

    def test_claim_is_submitted_once(self):
        claims.send_ready(self.conn, self.portal, date(2026, 3, 3))
        self.assertEqual(self.portal.submitted, [("P-77", self.invoice_id, 44000)])

    def test_owner_owes_what_the_insurer_leaves(self):
        self.book("R1", 40000)
        self.assertEqual(self.status(), "settled")
        self.assertEqual(self.due(self.invoice_id), 20000)

    def test_claim_stays_open_until_the_final_remittance(self):
        self.book("R1", 30000, is_final=False)
        self.assertEqual(self.status(), "sent")
        self.book("R2", 14000)
        self.assertEqual(self.status(), "settled")
        self.assertEqual(self.due(self.invoice_id), 16000)

    def test_same_remittance_counts_once(self):
        self.book("R1", 40000)
        self.book("R1", 40000)
        self.assertEqual(self.due(self.invoice_id), 20000)

    def test_rejected_claim_leaves_the_excess_for_the_next(self):
        self.book("R1", 0)
        self.assertEqual(self.status(), "rejected")
        self.assertEqual(self.due(self.invoice_id), 60000)
        self.assertEqual(claims.prepare(self.conn, self.issue(1, 50000), APRIL_1), 44000)

    def test_statement_shows_the_insurers_payment(self):
        self.book("R1", 40000)
        april = statements.build(self.conn, 1, 2026, 4)
        self.assertEqual((april.opening_cents, april.closing_cents), (60000, 20000))

    def test_screen_lists_the_open_claim(self):
        self.assertEqual(screens.owner_account(self.conn, 1)["open_claims"],
                         [{"invoice_id": self.invoice_id, "status": "sent", "claimed_cents": 44000}])

    def test_slow_claims(self):
        self.assertEqual(claims.slow(self.conn, date(2026, 4, 15)), [])
        self.assertEqual([row["number"] for row in claims.slow(self.conn, date(2026, 4, 16))], ["C1"])
