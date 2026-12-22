import logging
import unittest

from gym import billing, db, desk, members, nightly, packs
from gym.dates import next_month
from gym.gateway import Declined, GatewayTimeout

from .fakes import FakeGateway, FakeMailer


class BillingTest(unittest.TestCase):
    def setUp(self):
        logging.disable(logging.WARNING)
        self.addCleanup(logging.disable, logging.NOTSET)
        self.conn = db.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.mailer = FakeMailer()
        self.ada = members.join(self.conn, "Ada", "ada@example.com", "tok_ada", 4900, "2026-01-31")

    def member(self):
        return db.fetch(self.conn, "members", self.ada)

    def test_first_night_charges_the_first_month(self):
        gateway = FakeGateway()
        self.assertEqual(billing.bill_due(self.conn, gateway, self.mailer, "2026-02-01"), 1)
        self.assertEqual(gateway.charges, [("tok_ada", 4900, "inv-1")])
        self.assertEqual(self.member()["next_bill_on"], "2026-02-28")

    def test_same_month_is_billed_once(self):
        gateway = FakeGateway()
        billing.bill_due(self.conn, gateway, self.mailer, "2026-02-01")
        self.assertEqual(billing.bill_due(self.conn, gateway, self.mailer, "2026-02-02"), 0)

    def test_declined_card_suspends_and_waits_three_days(self):
        billing.bill_due(self.conn, FakeGateway(Declined()), self.mailer, "2026-02-01")
        self.assertEqual(self.member()["status"], "suspended")
        self.assertEqual(self.mailer.sent, [("ada@example.com", "Your payment did not go through")])
        self.assertEqual(billing.retry_failed(self.conn, FakeGateway(), self.mailer, "2026-02-03"), 0)
        self.assertEqual(billing.retry_failed(self.conn, FakeGateway(), self.mailer, "2026-02-04"), 1)

    def test_paying_at_the_desk_lifts_the_suspension(self):
        billing.bill_due(self.conn, FakeGateway(Declined()), self.mailer, "2026-02-01")
        billing.pay_at_desk(self.conn, 1, "2026-02-02")
        self.assertEqual(self.member()["status"], "active")
        self.assertEqual(desk.takings(self.conn, "2026-02-02")["total"], 4900)

    def test_no_answer_does_not_suspend(self):
        paid = billing.bill_due(self.conn, FakeGateway(GatewayTimeout()), self.mailer, "2026-02-01")
        self.assertEqual(paid, 0)
        self.assertEqual(self.member()["status"], "active")

    def test_refused_mail_does_not_stop_the_night(self):
        members.join(self.conn, "Bo", "bo@example.com", "tok_bo", 3900, "2026-01-31")
        gateway = FakeGateway(Declined())
        result = nightly.run(self.conn, gateway, FakeMailer(refuses=("ada@example.com",)),
                             "2026-02-01")
        self.assertEqual(result, {"paid": 1, "recovered": 0, "reminded": 0})

    def test_freeze_moves_billing(self):
        billing.bill_due(self.conn, FakeGateway(), self.mailer, "2026-02-01")
        self.assertEqual(members.freeze(self.conn, self.ada, 30, "2026-02-10T09:00"), "2026-03-12")
        self.assertEqual(self.member()["next_bill_on"], "2026-03-30")
        self.assertFalse(desk.member_card(self.conn, self.ada, "2026-02-20T09:00")["may_enter"])

    def test_member_may_enter_after_ending_a_freeze(self):
        members.freeze(self.conn, self.ada, 30, "2026-02-10T09:00")
        members.end_freeze(self.conn, self.ada, "2026-02-20")
        self.assertTrue(desk.member_card(self.conn, self.ada, "2026-02-20T09:00")["may_enter"])

    def test_pack_is_charged_once_and_can_be_given_back(self):
        gateway = FakeGateway(GatewayTimeout())
        pack = packs.buy(self.conn, self.ada, 10, "2026-02-01")
        with self.assertRaises(GatewayTimeout):
            packs.confirm(self.conn, gateway, pack)
        packs.confirm(self.conn, gateway, pack)
        packs.confirm(self.conn, gateway, pack)
        self.assertEqual(self.member()["credits"], 10)
        packs.give_back(self.conn, gateway, self.mailer, pack, "2026-02-15")
        self.assertEqual(self.member()["credits"], 0)
        self.assertEqual(gateway.refunds, [("ch_1", 11000)])

    def test_used_pack_cannot_be_given_back(self):
        pack = packs.buy(self.conn, self.ada, 5, "2026-02-01")
        packs.confirm(self.conn, FakeGateway(), pack)
        self.conn.execute("UPDATE members SET credits = 4")
        with self.assertRaises(db.GymError):
            packs.give_back(self.conn, FakeGateway(), self.mailer, pack, "2026-02-02")

    def test_billing_day_returns_after_a_short_month(self):
        self.assertEqual(next_month("2026-02-28", 31), "2026-03-31")
        self.assertEqual(next_month("2026-12-15", 15), "2027-01-15")
