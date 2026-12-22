import unittest

from tally.export import rows


class RowsTest(unittest.TestCase):
    def test_writes_one_row_per_invoice(self):
        invoices = [{"number": 7, "client": "Bluefin Studio", "status": "open", "total_cents": 125000}]
        self.assertEqual(list(rows(invoices)), [[7, "Bluefin Studio", "open", "1250.00"]])
