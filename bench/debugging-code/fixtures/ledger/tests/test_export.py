import unittest
from datetime import date
from decimal import Decimal

from ledger.export import build_lines

DATA = {
    "customers": [{"id": "C-2", "currency": "EUR"}, {"id": "C-1", "currency": "USD"}],
    "invoices": [
        {"customer_id": "C-1", "date": "2026-11-02", "currency": "USD", "amount": "1000"},
        {"customer_id": "C-1", "date": "2026-12-01", "currency": "USD", "amount": "999"},
        {"customer_id": "C-2", "date": "2026-11-03", "currency": "EUR", "amount": "2000"},
    ],
    "adjustments": [{"customer_id": "C-1", "date": "2026-11-04", "amount_cents": "-150"}],
    "rates": {"EUR": [(date(2026, 10, 1), Decimal("1.0800"))]},
}


class BuildLinesTest(unittest.TestCase):
    def test_totals_per_customer_in_the_period(self):
        self.assertEqual(build_lines(DATA, date(2026, 11, 1), date(2026, 11, 30)),
                         [("C-1", 850), ("C-2", 2160)])

    def test_customer_with_nothing_in_the_period(self):
        self.assertEqual(build_lines(DATA, date(2026, 10, 1), date(2026, 10, 31)),
                         [("C-1", 0), ("C-2", 0)])


if __name__ == "__main__":
    unittest.main()
