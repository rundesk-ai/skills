from datetime import timedelta

from tests.center import AUGUST, JUNE, STARTS, CenterCase
from tuition import payments, store
from tuition.enrollment import Refused, places_left, withdraw


class EnrollTest(CenterCase):
    def test_enrolls_at_the_full_fee(self):
        enrolled = self.enroll()
        self.assertEqual(enrolled["status"], "enrolled")
        self.assertEqual(enrolled["fee_cents"], 30000)
        self.assertEqual(places_left(self.db, self.algebra), 7)

    def test_early_enrollment_is_ten_percent_off(self):
        thirty_days_before = STARTS - timedelta(days=30)
        self.assertEqual(self.enroll(today=thirty_days_before)["fee_cents"], 27000)
        late_child = self.child("Mina")
        self.assertEqual(self.enroll(late_child, today=thirty_days_before + timedelta(days=1))["fee_cents"], 30000)

    def test_second_child_is_fifteen_percent_off(self):
        ada = store.add_child(self.db, self.okafor, "Ada")
        self.enroll()
        self.assertEqual(self.enroll(ada, self.course("Chemistry"))["fee_cents"], 25500)

    def test_second_child_enrolling_early_gets_the_larger_discount(self):
        ada = store.add_child(self.db, self.okafor, "Ada")
        self.enroll(today=JUNE)
        self.assertEqual(self.enroll(ada, today=JUNE)["fee_cents"], 25500)

    def test_sibling_discount_needs_another_child_in_the_same_term(self):
        ada = store.add_child(self.db, self.okafor, "Ada")
        self.enroll(course=self.course("Reading", term="Summer 2026"))
        self.assertEqual(self.enroll(ada)["fee_cents"], 30000)
        self.assertEqual(self.enroll(ada, self.course("Chemistry"))["fee_cents"], 30000)

    def test_sibling_who_withdrew_gives_no_discount(self):
        ada = store.add_child(self.db, self.okafor, "Ada")
        withdraw(self.db, self.enroll()["id"], AUGUST)
        self.assertEqual(self.enroll(ada)["fee_cents"], 30000)

    def test_three_installments_put_the_spare_cent_on_the_first(self):
        enrolled = self.enroll(course=self.course("Drawing", fee_cents=25000), plan=3)
        self.assertEqual(payments.to_pay(self.db, enrolled["id"]), [
            (AUGUST, 8334), (AUGUST + timedelta(days=30), 8333), (AUGUST + timedelta(days=60), 8333)])

    def test_closed_from_the_first_lesson(self):
        with self.assertRaisesRegex(Refused, "closed"):
            self.enroll(today=STARTS)
        self.assertEqual(self.enroll(today=STARTS - timedelta(days=1))["status"], "enrolled")

    def test_same_child_twice_is_refused(self):
        self.enroll()
        with self.assertRaisesRegex(Refused, "Chidi already has a place"):
            self.enroll()

    def test_child_can_come_back_after_withdrawing(self):
        withdraw(self.db, self.enroll()["id"], AUGUST)
        self.assertEqual(self.enroll()["status"], "enrolled")


class WaitingListTest(CenterCase):
    def setUp(self):
        super().setUp()
        self.pottery = self.course("Pottery", places=1)

    def test_full_course_puts_the_child_on_the_waiting_list(self):
        self.enroll(course=self.pottery)
        waiting = self.enroll(self.child("Mina"), self.pottery)
        self.assertEqual(waiting["status"], "waiting")
        self.assertEqual(payments.to_pay(self.db, waiting["id"]), [])

    def test_free_place_goes_to_the_waiting_child(self):
        enrolled = self.enroll(course=self.pottery)
        waiting = self.enroll(self.child("Mina"), self.pottery, plan=3)
        result = withdraw(self.db, enrolled["id"], AUGUST)
        self.assertEqual(result.enrolled_next, waiting["id"])
        self.assertEqual(store.enrollment(self.db, waiting["id"])["status"], "enrolled")
        self.assertEqual([cents for _, cents in payments.to_pay(self.db, waiting["id"])], [10000] * 3)
        self.assertEqual(places_left(self.db, self.pottery), 0)

    def test_place_is_not_filled_once_the_course_has_started(self):
        enrolled = self.enroll(course=self.pottery)
        self.enroll(self.child("Mina"), self.pottery)
        self.assertIsNone(withdraw(self.db, enrolled["id"], STARTS).enrolled_next)

    def test_leaving_the_waiting_list_costs_nothing(self):
        self.enroll(course=self.pottery)
        waiting = self.enroll(self.child("Mina"), self.pottery)
        self.enroll(self.child("Tomasz"), self.pottery)
        result = withdraw(self.db, waiting["id"], AUGUST)
        self.assertEqual((result.refund_cents, result.owed_cents, result.enrolled_next), (0, 0, None))
        self.assertEqual(store.enrollment(self.db, waiting["id"])["status"], "withdrawn")
