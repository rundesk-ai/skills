from datetime import date

from library import holds, loans
from library.errors import DeskError
from tests.support import TUESDAY, LibraryTest


class HoldsTest(LibraryTest):
    def setUp(self):
        super().setUp()
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)

    def status(self, patron_id):
        row = self.conn.execute("SELECT status FROM holds WHERE patron_id = ? ORDER BY id DESC",
                                (patron_id,)).fetchone()
        return row["status"]

    def test_refused_while_a_copy_is_free(self):
        with self.assertRaises(DeskError):
            holds.place(self.conn, 1, 2, TUESDAY)

    def test_refused_for_the_borrower_and_for_a_second_hold(self):
        holds.place(self.conn, 2, 2, TUESDAY)
        for patron_id in (1, 2):
            with self.subTest(patron_id=patron_id), self.assertRaises(DeskError):
                holds.place(self.conn, 2, patron_id, TUESDAY)

    def test_returned_copy_goes_to_the_first_in_line(self):
        holds.place(self.conn, 2, 3, TUESDAY)
        holds.place(self.conn, 2, 2, TUESDAY)
        self.assertEqual(loans.check_in(self.conn, self.days, "E1", TUESDAY).hold_for, "Cy")
        with self.assertRaises(DeskError):
            loans.check_out(self.conn, self.days, "E1", 2, TUESDAY)
        loans.check_out(self.conn, self.days, "E1", 3, TUESDAY)
        self.assertEqual(self.status(3), "picked_up")
        self.assertEqual(self.status(2), "waiting")

    def test_cancelled_hold_passes_its_copy_on(self):
        holds.place(self.conn, 2, 3, TUESDAY)
        holds.place(self.conn, 2, 2, TUESDAY)
        loans.check_in(self.conn, self.days, "E1", TUESDAY)
        self.assertEqual(holds.cancel(self.conn, 2, 3, TUESDAY), "Bo")
        self.assertEqual(self.status(2), "ready")

    def test_waiting_hold_can_be_cancelled(self):
        holds.place(self.conn, 2, 2, TUESDAY)
        self.assertIsNone(holds.cancel(self.conn, 2, 2, TUESDAY))
        self.assertEqual(self.status(2), "cancelled")

    def test_hold_expires_after_its_last_day(self):
        holds.place(self.conn, 2, 3, TUESDAY)
        holds.place(self.conn, 2, 2, TUESDAY)
        loans.check_in(self.conn, self.days, "E1", TUESDAY)
        holds.expire(self.conn, date(2026, 3, 10))
        self.assertEqual(self.status(3), "ready")
        holds.expire(self.conn, date(2026, 3, 11))
        self.assertEqual((self.status(3), self.status(2)), ("expired", "ready"))

    def test_taking_another_copy_frees_the_one_on_the_shelf(self):
        loans.check_out(self.conn, self.days, "D1", 1, TUESDAY)
        loans.check_out(self.conn, self.days, "D2", 3, TUESDAY)
        holds.place(self.conn, 1, 2, TUESDAY)
        loans.check_in(self.conn, self.days, "D1", TUESDAY)
        loans.check_in(self.conn, self.days, "D2", TUESDAY)
        loans.check_out(self.conn, self.days, "D2", 2, TUESDAY)
        loans.check_out(self.conn, self.days, "D1", 3, TUESDAY)
