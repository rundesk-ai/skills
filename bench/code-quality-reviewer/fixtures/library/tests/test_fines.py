from datetime import date

from library import fines
from library.errors import DeskError
from tests.support import TUESDAY, FakeCardService, LibraryTest


class PayTest(LibraryTest):
    def setUp(self):
        super().setUp()
        self.owe(1, 500)

    def test_cash_lowers_the_balance(self):
        fines.pay_cash(self.conn, 1, 200, TUESDAY)
        self.assertEqual(fines.balance(self.conn, 1), 300)

    def test_refuses_more_than_is_owed(self):
        with self.assertRaises(DeskError):
            fines.pay_cash(self.conn, 1, 501, TUESDAY)

    def test_card_that_times_out_is_charged_once(self):
        service = FakeCardService(timeouts=2)
        self.assertEqual(fines.pay_card(self.conn, service, "tok", 1, 500, TUESDAY), "paid")
        self.assertEqual(list(service.charged.values()), [500])
        self.assertEqual(fines.balance(self.conn, 1), 0)

    def test_declined_card_leaves_the_balance(self):
        service = FakeCardService(accepts=False)
        self.assertEqual(fines.pay_card(self.conn, service, "tok", 1, 500, TUESDAY), "failed")
        self.assertEqual(fines.balance(self.conn, 1), 500)

    def test_unconfirmed_payment_is_settled_at_night(self):
        service = FakeCardService(timeouts=3)
        self.assertEqual(fines.pay_card(self.conn, service, "tok", 1, 500, TUESDAY), "pending")
        with self.assertRaises(DeskError):
            fines.pay_cash(self.conn, 1, 500, TUESDAY)
        fines.settle(self.conn, service)
        self.assertEqual(fines.balance(self.conn, 1), 0)

    def test_payment_the_service_never_saw_fails(self):
        fines.pay_card(self.conn, FakeCardService(timeouts=3), "tok", 1, 500, TUESDAY)
        fines.settle(self.conn, FakeCardService())
        self.assertEqual(fines.balance(self.conn, 1), 500)
        fines.pay_cash(self.conn, 1, 500, TUESDAY)

    def test_takings_by_method(self):
        fines.pay_cash(self.conn, 1, 200, TUESDAY)
        fines.pay_card(self.conn, FakeCardService(), "tok", 1, 100, TUESDAY)
        fines.pay_cash(self.conn, 1, 50, date(2026, 4, 1))
        self.assertEqual(fines.takings(self.conn, 2026, 3), {"cash": 200, "card": 100})
