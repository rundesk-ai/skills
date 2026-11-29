import os
import unittest

from invoicer.invoice import format_cents, load, totals

SAMPLES = os.path.join(os.path.dirname(__file__), "..", "samples")


class TotalsTest(unittest.TestCase):
    def test_inv_1041(self):
        invoice = load(os.path.join(SAMPLES, "inv-1041.json"))
        self.assertEqual(totals(invoice), (11749, 969, 12718))

    def test_empty_invoice(self):
        self.assertEqual(totals({"number": "X", "lines": []}), (0, 0, 0))


class FormatTest(unittest.TestCase):
    def test_thousands_separator(self):
        self.assertEqual(format_cents(123456789), "$1,234,567.89")

    def test_negative(self):
        self.assertEqual(format_cents(-5), "-$0.05")


if __name__ == "__main__":
    unittest.main()
