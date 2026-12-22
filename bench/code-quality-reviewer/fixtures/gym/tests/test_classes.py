import unittest

from gym import classes, db, desk, members, nightly

from .fakes import FakeMailer

NOW = "2026-03-02T09:00"


class ClassesTest(unittest.TestCase):
    def setUp(self):
        self.conn = db.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.mailer = FakeMailer()
        self.ada, self.bo, self.cy = (
            members.join(self.conn, name, f"{name.lower()}@example.com", "tok", 4900, "2026-01-05")
            for name in ("Ada", "Bo", "Cy"))
        with self.conn:
            self.conn.execute("UPDATE members SET credits = 3")
        self.spin = classes.add_class(self.conn, "Spin", "2026-03-03T18:00", 1)

    def credits(self, member_id):
        return db.fetch(self.conn, "members", member_id)["credits"]

    def test_full_class_puts_the_next_person_on_the_waiting_list(self):
        self.assertEqual(classes.book(self.conn, self.ada, self.spin, NOW), "booked")
        self.assertEqual(classes.book(self.conn, self.bo, self.spin, NOW), "waiting")
        self.assertEqual((self.credits(self.ada), self.credits(self.bo)), (2, 3))
        self.assertEqual(classes.timetable(self.conn, "2026-03-03")[0]["free"], 0)

    def test_same_class_cannot_be_booked_twice(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        with self.assertRaises(db.GymError):
            classes.book(self.conn, self.ada, self.spin, NOW)
        self.assertEqual(self.credits(self.ada), 2)

    def test_canceling_in_time_returns_the_credit_and_promotes(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        classes.book(self.conn, self.bo, self.spin, NOW)
        self.assertTrue(classes.cancel_booking(self.conn, self.mailer, 1, NOW))
        self.assertEqual((self.credits(self.ada), self.credits(self.bo)), (3, 2))
        self.assertEqual(self.mailer.sent, [("bo@example.com", "You have a place in Spin")])

    def test_canceling_late_costs_the_credit(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        self.assertFalse(classes.cancel_booking(self.conn, self.mailer, 1, "2026-03-03T07:00"))
        self.assertEqual(self.credits(self.ada), 2)

    def test_canceled_class_returns_credits_and_tells_everyone(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        classes.book(self.conn, self.bo, self.spin, NOW)
        self.assertEqual(classes.cancel_class(self.conn, self.mailer, self.spin, NOW), 2)
        self.assertEqual((self.credits(self.ada), self.credits(self.bo)), (3, 3))
        self.assertEqual([to for to, _ in self.mailer.sent], ["ada@example.com", "bo@example.com"])

    def test_leaving_passes_the_place_on(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        classes.book(self.conn, self.bo, self.spin, NOW)
        members.leave(self.conn, self.mailer, self.ada, NOW)
        self.assertEqual(desk.member_card(self.conn, self.bo, NOW)["classes"], ["2026-03-03T18:00"])

    def test_frozen_member_cannot_book_a_class_during_the_freeze(self):
        members.freeze(self.conn, self.cy, 7, "2026-03-02T09:00")
        with self.assertRaises(db.GymError):
            classes.book(self.conn, self.cy, self.spin, NOW)

    def test_reminders_go_to_people_with_a_place(self):
        classes.book(self.conn, self.ada, self.spin, NOW)
        classes.book(self.conn, self.bo, self.spin, NOW)
        self.assertEqual(nightly.remind(self.conn, self.mailer, "2026-03-03"), 1)
