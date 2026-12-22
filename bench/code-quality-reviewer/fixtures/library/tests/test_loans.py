from datetime import date

from library import fines, holds, loans, screens
from library.errors import DeskError
from tests.support import TUESDAY, LibraryTest


class CheckOutTest(LibraryTest):
    def test_books_and_dvds_have_their_own_loan_period(self):
        self.assertEqual(loans.check_out(self.conn, self.days, "E1", 1, TUESDAY), date(2026, 3, 24))
        self.assertEqual(loans.check_out(self.conn, self.days, "A1", 1, TUESDAY), date(2026, 3, 10))

    def test_due_date_moves_off_a_closed_day(self):
        self.days.close(date(2026, 3, 24))
        self.assertEqual(loans.check_out(self.conn, self.days, "E1", 1, TUESDAY), date(2026, 3, 25))

    def test_refuses_a_copy_still_on_loan(self):
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)
        with self.assertRaises(DeskError):
            loans.check_out(self.conn, self.days, "E1", 2, TUESDAY)

    def test_refuses_a_patron_who_owes_the_limit(self):
        self.owe(1, 1000)
        with self.assertRaises(DeskError):
            loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)

    def test_lends_to_a_patron_who_owes_less(self):
        self.owe(1, 999)
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)


class CheckInTest(LibraryTest):
    def test_fine_counts_open_days_only(self):
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)
        # Late from Wednesday March 25 to Tuesday March 31, less Sunday and Monday.
        self.assertEqual(loans.check_in(self.conn, self.days, "E1", date(2026, 3, 31)).fine_cents, 100)
        self.assertEqual(fines.balance(self.conn, 1), 100)

    def test_on_time_costs_nothing(self):
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)
        self.assertEqual(loans.check_in(self.conn, self.days, "E1", date(2026, 3, 24)).fine_cents, 0)

    def test_fine_stops_at_the_most_per_loan(self):
        loans.check_out(self.conn, self.days, "A1", 1, TUESDAY)
        self.assertEqual(loans.check_in(self.conn, self.days, "A1", date(2026, 6, 2)).fine_cents, 1000)

    def test_children_pay_no_fine(self):
        loans.check_out(self.conn, self.days, "E1", 3, TUESDAY)
        self.assertEqual(loans.check_in(self.conn, self.days, "E1", date(2026, 3, 31)).fine_cents, 0)

    def test_refuses_a_copy_that_is_not_out(self):
        with self.assertRaises(DeskError):
            loans.check_in(self.conn, self.days, "E1", TUESDAY)


class RenewTest(LibraryTest):
    def setUp(self):
        super().setUp()
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)

    def test_new_period_runs_from_the_renewal(self):
        self.assertEqual(loans.renew(self.conn, self.days, "E1", date(2026, 3, 10)), date(2026, 3, 31))

    def test_third_renewal_is_refused(self):
        loans.renew(self.conn, self.days, "E1", date(2026, 3, 10))
        loans.renew(self.conn, self.days, "E1", date(2026, 3, 11))
        with self.assertRaises(DeskError):
            loans.renew(self.conn, self.days, "E1", date(2026, 3, 12))

    def test_late_loan_is_refused(self):
        loans.renew(self.conn, self.days, "E1", date(2026, 3, 10))
        with self.assertRaises(DeskError):
            loans.renew(self.conn, self.days, "E1", date(2026, 4, 1))

    def test_refused_while_someone_waits(self):
        holds.place(self.conn, 2, 2, TUESDAY)
        with self.assertRaises(DeskError):
            loans.renew(self.conn, self.days, "E1", date(2026, 3, 10))

    def test_allowed_when_the_other_hold_has_its_copy(self):
        loans.check_out(self.conn, self.days, "D1", 1, TUESDAY)
        loans.check_out(self.conn, self.days, "D2", 3, TUESDAY)
        holds.place(self.conn, 1, 2, TUESDAY)
        loans.check_in(self.conn, self.days, "D2", TUESDAY)
        self.assertEqual(loans.renew(self.conn, self.days, "D1", TUESDAY), date(2026, 3, 24))

    def test_allowed_for_a_patron_who_may_not_borrow(self):
        self.owe(1, 1000)
        loans.renew(self.conn, self.days, "E1", date(2026, 3, 10))


class CloseTest(LibraryTest):
    def test_loans_due_on_the_day_move_to_the_next_open_day(self):
        loans.check_out(self.conn, self.days, "E1", 1, date(2026, 3, 7))
        self.days.close(date(2026, 3, 28))  # a Saturday, with Sunday and Monday closed after it
        due = self.conn.execute("SELECT due_on FROM loans").fetchone()["due_on"]
        self.assertEqual(due, "2026-03-31")


class ScreensTest(LibraryTest):
    def test_account_shows_loans_holds_and_balance(self):
        self.owe(2, 300)
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)
        holds.place(self.conn, 2, 3, TUESDAY)
        holds.place(self.conn, 2, 2, TUESDAY)
        bo = screens.account(self.conn, 2, TUESDAY)
        self.assertEqual(bo["owes_cents"], 300)
        self.assertEqual([hold["place_in_line"] for hold in bo["holds"]], [2])
        ada = screens.account(self.conn, 1, TUESDAY)
        self.assertEqual(ada["loans"][0]["renewal_refusal"],
                         "Another patron is waiting for this title.")

    def test_late_list_shows_the_fine_so_far_and_charges_nothing(self):
        loans.check_out(self.conn, self.days, "A1", 1, TUESDAY)
        rows = screens.late_list(self.conn, self.days, date(2026, 3, 12))
        self.assertEqual([(row["patron"], row["fine_cents"]) for row in rows], [("Ada", 200)])
        self.assertEqual(fines.balance(self.conn, 1), 0)
