import os
import unittest
from datetime import date
from decimal import Decimal

from ledger.rates import load_rates, rate_for, to_usd_cents

RATES = load_rates(os.path.join(os.path.dirname(__file__), "..", "data", "rates.csv"))


class RateTest(unittest.TestCase):
    def test_usd_is_one(self):
        self.assertEqual(rate_for(RATES, "USD", date(2026, 11, 5)), Decimal(1))

    def test_gbp_in_effect(self):
        self.assertEqual(rate_for(RATES, "GBP", date(2026, 11, 5)), Decimal("1.2700"))

    def test_no_rate_in_effect_raises(self):
        table = {"JPY": [(date(2026, 10, 1), Decimal("0.0067"))]}
        with self.assertRaises(LookupError):
            rate_for(table, "JPY", date(2026, 9, 1))


class ConvertTest(unittest.TestCase):
    def test_eur_to_usd(self):
        self.assertEqual(to_usd_cents(RATES, 10000, "EUR", date(2026, 11, 6)), 10800)

    def test_half_cent_rounds_up(self):
        self.assertEqual(to_usd_cents(RATES, 25, "GBP", date(2026, 11, 5)), 32)


if __name__ == "__main__":
    unittest.main()
