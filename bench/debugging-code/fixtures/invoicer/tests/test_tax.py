import unittest

from invoicer.tax import line_tax_cents


class LineTaxTest(unittest.TestCase):
    def test_rounds_down_below_half_a_cent(self):
        self.assertEqual(line_tax_cents(4999, 1, "0.0825"), 412)

    def test_rounds_up_from_half_a_cent(self):
        self.assertEqual(line_tax_cents(600, 1, "0.0825"), 50)
        self.assertEqual(line_tax_cents(3000, 1, "0.0825"), 248)

    def test_multiplies_by_quantity(self):
        self.assertEqual(line_tax_cents(1250, 3, "0.0825"), 309)

    def test_zero_rate(self):
        self.assertEqual(line_tax_cents(1999, 4, "0"), 0)


if __name__ == "__main__":
    unittest.main()
