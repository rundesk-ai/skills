from datetime import date

from clinicpay import invoices, payments, screens, statements
from clinicpay.errors import AccountError
from clinicpay.invoices import Line
from tests.support import MARCH_2, ClinicTest


class InvoiceTest(ClinicTest):
    def test_total_adds_vat_rounded_half_up_once(self):
        for lines, total in (
            ([Line("Vaccine", 2, 1500), Line("Consultation", 1, 4000)], 8400),
            ([Line("Syringe", 1, 13)], 16),
            ([Line("Tablet", 1, 1), Line("Tablet", 1, 1)], 2),
        ):
            with self.subTest(total=total):
                self.assertEqual(invoices.total_cents(lines), total)

    def test_new_invoice_is_due_in_full(self):
        self.assertEqual(self.due(self.issue(2, 10000)), 12000)


class PaymentTest(ClinicTest):
    def test_part_payment_goes_to_the_oldest_invoice_first(self):
        newer = self.issue(2, 10000, date(2026, 3, 9))
        older = self.issue(1, 5000)
        payments.receive(self.conn, 1, 7000, "card", date(2026, 3, 10))
        self.assertEqual((self.due(older), self.due(newer)), (0, 11000))

    def test_refuses_more_than_is_due(self):
        self.issue(2, 10000)
        with self.assertRaises(AccountError):
            payments.receive(self.conn, 1, 12001, "cash", MARCH_2)

    def test_bounced_check_makes_its_invoices_due_again(self):
        invoice_id = self.issue(2, 10000)
        receipt_id = payments.receive(self.conn, 1, 12000, "check", MARCH_2)
        self.assertEqual(self.due(invoice_id), 0)
        payments.bounce(self.conn, receipt_id, date(2026, 3, 6))
        self.assertEqual(self.due(invoice_id), 12000)
        with self.assertRaises(AccountError):
            payments.bounce(self.conn, receipt_id, date(2026, 3, 7))

    def test_day_book_lists_what_came_over_the_desk(self):
        self.issue(2, 10000)
        check = payments.receive(self.conn, 1, 5000, "check", MARCH_2)
        payments.receive(self.conn, 1, 1000, "cash", MARCH_2)
        payments.bounce(self.conn, check, date(2026, 3, 6))
        self.assertEqual(payments.day_book(self.conn, MARCH_2),
                         {"cash": 1000, "card": 0, "check": 5000})

    def test_screen_adds_up_what_is_due(self):
        self.issue(1, 5000)
        self.issue(2, 10000)
        payments.receive(self.conn, 1, 6000, "card", MARCH_2)
        account = screens.owner_account(self.conn, 1)
        self.assertEqual(account["to_pay_cents"], 12000)
        self.assertEqual(len(account["invoices"]), 1)


class StatementTest(ClinicTest):
    def test_carries_the_balance_from_month_to_month(self):
        self.issue(2, 10000)
        payments.receive(self.conn, 1, 4000, "card", date(2026, 3, 31))
        self.issue(1, 5000, date(2026, 4, 1))
        march = statements.build(self.conn, 1, 2026, 3)
        self.assertEqual((march.opening_cents, march.closing_cents), (0, 8000))
        april = statements.build(self.conn, 1, 2026, 4)
        self.assertEqual((april.opening_cents, april.closing_cents), (8000, 14000))
        self.assertEqual([entry.text for entry in april.entries], ["Treatment of Luna"])

    def test_does_not_name_a_pet_that_has_died(self):
        self.issue(2, 10000)
        with self.conn:
            self.conn.execute("UPDATE pets SET died_on = '2026-03-20' WHERE id = 2")
        text = statements.as_text(statements.build(self.conn, 1, 2026, 3))
        self.assertNotIn("Rex", text)
        self.assertIn("120.00", text)
