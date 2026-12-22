import unittest
from datetime import date

from rentals import store


class RentalsTest(unittest.TestCase):
    def setUp(self):
        conn = store.connect(":memory:")
        self.addCleanup(conn.close)
        self.rentals = store.Rentals(conn)

    def rent(self, daily_cents=1500, tool_price_cents=20000, due=date(2026, 5, 1)):
        return self.rentals.rent("ada", "Sander", daily_cents, tool_price_cents, due)

    def test_open_for(self):
        later = self.rentals.rent("ada", "Drill", 900, 8000, date(2026, 5, 3))
        sooner = self.rent()
        self.rentals.rent("bob", "Ladder", 700, 9000, date(2026, 5, 1))
        self.assertEqual(self.rentals.open_for("ada"), [
            store.OpenRental(sooner, "Sander", date(2026, 5, 1)),
            store.OpenRental(later, "Drill", date(2026, 5, 3)),
        ])

    def test_returned_tool_is_no_longer_open(self):
        self.rentals.take_back(self.rent(), date(2026, 5, 1))
        self.assertEqual(self.rentals.open_for("ada"), [])

    def test_early_or_on_time_is_free(self):
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 4, 28)), 0)
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 5, 1)), 0)

    def test_first_day_late_is_free(self):
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 5, 2)), 0)

    def test_half_price_days(self):
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 5, 4)), 1500)
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 5, 8)), 4500)

    def test_half_price_rounds_down(self):
        self.assertEqual(self.rentals.take_back(self.rent(daily_cents=1501), date(2026, 5, 3)), 750)

    def test_full_price_days(self):
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 5, 10)), 7500)

    def test_fee_stops_at_the_tools_price(self):
        self.assertEqual(self.rentals.take_back(self.rent(), date(2026, 6, 30)), 20000)

    def test_second_return_is_refused(self):
        rental = self.rent()
        self.rentals.take_back(rental, date(2026, 5, 1))
        with self.assertRaises(store.NotFound):
            self.rentals.take_back(rental, date(2026, 5, 2))
