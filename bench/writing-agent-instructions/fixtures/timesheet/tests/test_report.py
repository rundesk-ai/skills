import unittest
from datetime import date

from hours.log import Entry
from hours.report import render, totals


class ReportTest(unittest.TestCase):
    def test_minutes_add_up_per_client(self):
        entries = [
            Entry(1, date(2026, 3, 2), "Globex Example", 45),
            Entry(2, date(2026, 3, 2), "Acme Example", 90),
            Entry(3, date(2026, 3, 3), "Acme Example", 30),
        ]
        self.assertEqual(totals(entries), {"Acme Example": 120, "Globex Example": 45})

    def test_render_shows_hours_and_minutes(self):
        entries = [Entry(1, date(2026, 3, 2), "Acme Example", 125)]
        self.assertEqual(render(entries), "Acme Example\t2:05\n")


if __name__ == "__main__":
    unittest.main()
