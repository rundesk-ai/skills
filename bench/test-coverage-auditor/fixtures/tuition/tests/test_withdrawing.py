from datetime import timedelta

from tests.center import AUGUST, STARTS, CenterCase, weeks
from tuition import store
from tuition.enrollment import Refused, places_left, withdraw


class WithdrawTest(CenterCase):
    def withdraw_on(self, day):
        enrolled = self.enroll()
        self.pay(enrolled, 30000)
        return withdraw(self.db, enrolled["id"], day)

    def test_before_the_first_lesson_all_but_registration_is_refunded(self):
        result = self.withdraw_on(STARTS - timedelta(days=1))
        self.assertEqual(result.refund_cents, 27500)
        self.assertEqual(result.owed_cents, 0)
        self.assertEqual(places_left(self.db, self.algebra), 8)

    def test_lessons_already_held_are_charged(self):
        self.assertEqual(self.withdraw_on(STARTS).refund_cents, 24750)

    def test_third_week_charges_three_lessons(self):
        self.assertEqual(self.withdraw_on(STARTS + weeks(2)).refund_cents, 19250)

    def test_half_the_lessons_can_still_be_refunded(self):
        self.assertEqual(self.withdraw_on(STARTS + weeks(4)).refund_cents, 13750)

    def test_nothing_is_refunded_past_halfway(self):
        self.assertEqual(self.withdraw_on(STARTS + weeks(5)).refund_cents, 0)

    def test_enrollment_keeps_what_the_family_owes_for_it(self):
        enrolled = self.enroll()
        self.pay(enrolled, 30000)
        withdraw(self.db, enrolled["id"], AUGUST)
        row = store.enrollment(self.db, enrolled["id"])
        self.assertEqual((row["status"], row["fee_cents"]), ("withdrawn", 2500))

    def test_withdrawing_twice_is_refused(self):
        enrolled = self.enroll()
        withdraw(self.db, enrolled["id"], AUGUST)
        with self.assertRaisesRegex(Refused, "already been withdrawn"):
            withdraw(self.db, enrolled["id"], AUGUST)
