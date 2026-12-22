import unittest
from datetime import date

from pool.price import price_cents


class PriceTest(unittest.TestCase):
    def test_an_adult_pays_full_price(self):
        self.assertEqual(price_cents(date(1985, 6, 1), date(2026, 12, 19)), 1200)
