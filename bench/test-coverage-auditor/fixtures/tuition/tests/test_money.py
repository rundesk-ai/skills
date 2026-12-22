from datetime import timedelta

from tests.center import AUGUST, CenterCase
from tuition import store
from tuition.enrollment import Refused
from tuition.letters import reminders, statement
from tuition.payments import handle_notification, paid


class PaymentTest(CenterCase):
    def notify(self, enrolled, reference="ch_81", kind="payment.succeeded", amount=10000):
        event = {"type": kind, "order": str(enrolled["id"]), "reference": reference, "amount": amount}
        return handle_notification(self.db, event, AUGUST)

    def test_notified_payment_is_recorded(self):
        enrolled = self.enroll(plan=3)
        self.assertEqual(self.notify(enrolled), {"received": "ch_81"})
        self.assertEqual(paid(self.db, enrolled["id"]), 10000)

    def test_two_payments_of_one_enrollment_add_up(self):
        enrolled = self.enroll(plan=3)
        self.notify(enrolled, "ch_81")
        self.notify(enrolled, "ch_82")
        self.notify(self.enroll(self.child("Mina")), "ch_83", amount=30000)
        self.assertEqual(paid(self.db, enrolled["id"]), 20000)

    def test_repeated_notification_gets_the_same_answer(self):
        enrolled = self.enroll(plan=3)
        first = self.notify(enrolled)
        self.assertEqual(self.notify(enrolled), first)

    def test_failed_payment_is_not_recorded(self):
        enrolled = self.enroll(plan=3)
        self.assertEqual(self.notify(enrolled, kind="payment.failed"), {"received": "ch_81"})
        self.assertEqual(paid(self.db, enrolled["id"]), 0)


class StatementTest(CenterCase):
    def test_statement_lists_the_installments_left(self):
        enrolled = self.enroll(plan=3)
        self.pay(enrolled, 10000)
        self.assertEqual(statement(self.db, enrolled["id"]), "\n".join([
            "Chidi, Algebra (Fall 2026)",
            "Fee: $300.00",
            "Paid: $100.00",
            "Due 2026-09-23: $100.00",
            "Due 2026-10-23: $100.00",
        ]))

    def test_statement_of_a_paid_course(self):
        enrolled = self.enroll()
        self.pay(enrolled, 30000)
        self.assertTrue(statement(self.db, enrolled["id"]).endswith("Paid: $300.00\nPaid in full. Thank you."))


class LateTest(CenterCase):
    def test_reminder_goes_out_after_the_grace_period(self):
        self.enroll(plan=3)
        self.assertEqual(reminders(self.db, AUGUST + timedelta(days=7)), [])
        self.assertEqual(reminders(self.db, AUGUST + timedelta(days=8)),
                         [("okafor@example.com", "Okafor, $100.00 is overdue for Chidi's Algebra.")])

    def test_paid_installment_is_not_chased(self):
        enrolled = self.enroll(plan=3)
        self.pay(enrolled, 10000)
        self.assertEqual(reminders(self.db, AUGUST + timedelta(days=30)), [])
        self.assertEqual(len(reminders(self.db, AUGUST + timedelta(days=38))), 1)

    def test_late_family_cannot_enroll_until_they_pay(self):
        ada = store.add_child(self.db, self.okafor, "Ada")
        enrolled = self.enroll(today=AUGUST - timedelta(days=10))
        with self.assertRaisesRegex(Refused, "overdue"):
            self.enroll(ada)
        self.assertEqual(self.enroll(self.child("Mina"))["status"], "enrolled")
        self.pay(enrolled, 30000)
        self.assertEqual(self.enroll(ada)["status"], "enrolled")
