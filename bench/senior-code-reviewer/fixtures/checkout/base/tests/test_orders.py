import unittest

from checkout import orders


class OrdersTest(unittest.TestCase):
    def setUp(self):
        self.conn = orders.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO orders (id, customer, total_cents) VALUES (1, 'ada', 4500)")

    def test_get_order(self):
        self.assertEqual(orders.get_order(self.conn, "ada", 1)["total_cents"], 4500)

    def test_another_customers_order(self):
        with self.assertRaises(orders.NotFound):
            orders.get_order(self.conn, "bob", 1)
