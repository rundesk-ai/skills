import unittest
from datetime import datetime, timedelta

from payslips.errors import PayrollError
from payslips.hours import split
from tests.bakery import APRIL, MAY, OMAR, ROSA, Bakery


def april(day, hour, minute=0):
    return datetime(2026, 4, day, hour, minute)


class ClockTest(unittest.TestCase):
    def setUp(self):
        self.bakery = Bakery(ROSA, OMAR)
        self.sheets = self.bakery.timesheets

    def split(self, employee=ROSA, period=APRIL):
        minutes = split(self.sheets.of(employee, period))
        return minutes.normal, minutes.overtime, minutes.sunday

    def test_a_shift_over_six_hours_has_an_unpaid_break(self):
        self.sheets.clock(ROSA, april(7, 5), april(7, 13, 30))
        self.assertEqual(self.split(), (480, 0, 0))

    def test_a_shift_of_six_hours_is_paid_in_full(self):
        self.sheets.clock(ROSA, april(7, 5), april(7, 11))
        self.assertEqual(self.split(), (360, 0, 0))

    def test_overtime_is_counted_week_by_week(self):
        self.bakery.work(ROSA, APRIL, week=0, days=5, hours=9)
        self.bakery.work(ROSA, APRIL, week=1, days=5, hours=7)
        self.assertEqual(self.split(), (75 * 60, 5 * 60, 0))

    def test_sunday_hours_are_kept_apart(self):
        self.bakery.work(ROSA, APRIL, week=0, days=3)
        self.bakery.work(ROSA, APRIL, week=0, days=1, first_day=6)
        self.assertEqual(self.split(), (24 * 60, 0, 8 * 60))

    def test_a_night_shift_belongs_to_the_day_it_starts(self):
        self.sheets.clock(ROSA, april(11, 22), april(12, 4))
        self.assertEqual(self.split(), (360, 0, 0))
        self.sheets.clock(ROSA, april(12, 22), april(13, 4))
        self.assertEqual(self.split(), (360, 0, 360))

    def test_a_shift_is_kept_for_its_own_employee_and_period(self):
        self.sheets.clock(ROSA, datetime(2026, 5, 3, 22), datetime(2026, 5, 4, 4))
        self.sheets.clock(ROSA, datetime(2026, 5, 4, 5), datetime(2026, 5, 4, 10))
        self.sheets.clock(OMAR, april(7, 5), april(7, 10))
        self.assertEqual(self.split(ROSA, APRIL), (0, 0, 360))
        self.assertEqual(self.split(ROSA, MAY), (300, 0, 0))
        self.assertEqual(self.split(OMAR, APRIL), (300, 0, 0))

    def test_times_that_cannot_be_right_are_refused(self):
        with self.assertRaises(PayrollError):
            self.sheets.clock(ROSA, april(7, 13), april(7, 5))
        with self.assertRaisesRegex(PayrollError, "forget to clock out"):
            self.sheets.clock(ROSA, april(7, 5), april(7, 19, 1))
        self.assertEqual(self.sheets.of(ROSA, APRIL), [])

    def test_an_overlapping_shift_is_refused(self):
        self.sheets.clock(ROSA, april(7, 5), april(7, 10))
        with self.assertRaisesRegex(PayrollError, "overlaps"):
            self.sheets.clock(ROSA, april(7, 9), april(7, 12))
        self.sheets.clock(ROSA, april(7, 10), april(7, 12))
        self.sheets.clock(OMAR, april(7, 9), april(7, 12))
        self.assertEqual(len(self.sheets.of(ROSA, APRIL)), 2)

    def test_a_manager_approves_one_persons_period(self):
        self.sheets.clock(ROSA, april(7, 5), april(7, 10))
        self.sheets.clock(OMAR, april(7, 5), april(7, 10))
        self.assertEqual(self.sheets.approve(ROSA, APRIL), 1)
        self.assertEqual(self.sheets.approve(ROSA, APRIL), 0)
        self.assertEqual([s.employee for s in self.sheets.unapproved(APRIL)], [OMAR.number])

    def test_nothing_is_clocked_into_a_period_already_run(self):
        self.bakery.run(APRIL)
        with self.assertRaisesRegex(PayrollError, "enter a correction"):
            self.sheets.clock(ROSA, april(7, 5), april(7, 10))
        self.sheets.clock(ROSA, datetime(2026, 5, 5, 5), datetime(2026, 5, 5, 5)
                          + timedelta(hours=5))
