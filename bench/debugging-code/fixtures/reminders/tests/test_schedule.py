import unittest
from datetime import date, timedelta

from reminders import clock
from reminders.schedule import due_today, reminder_date

from .helpers import retry


def business_days_between(start, end):
    """Count the business days after `start`, up to and including `end`."""
    return sum(1 for n in range(1, (end - start).days + 1)
               if (start + timedelta(days=n)).weekday() < 5)


class ReminderDateTest(unittest.TestCase):
    def test_monday_invoice(self):
        self.assertEqual(reminder_date(date(2026, 11, 16)), date(2026, 11, 19))

    def test_wednesday_invoice_skips_the_weekend(self):
        self.assertEqual(reminder_date(date(2026, 11, 18)), date(2026, 11, 23))

    def test_never_on_a_weekend(self):
        for n in range(14):
            day = reminder_date(date(2026, 11, 2) + timedelta(days=n))
            self.assertLess(day.weekday(), 5, day)

    @retry(3)
    def test_todays_invoices_get_reminder_on_third_business_day(self):
        issued = clock.today()
        reminder = reminder_date(issued)
        self.assertEqual(business_days_between(issued, reminder), 3)


class DueTodayTest(unittest.TestCase):
    def test_paid_invoices_are_skipped(self):
        invoices = [
            {"number": "A-1", "date": date(2026, 11, 16), "paid": False},
            {"number": "A-2", "date": date(2026, 11, 16), "paid": True},
        ]
        self.assertEqual([i["number"] for i in due_today(invoices, date(2026, 11, 19))], ["A-1"])

    def test_nothing_due(self):
        self.assertEqual(due_today([], date(2026, 11, 19)), [])


if __name__ == "__main__":
    unittest.main()
