import unittest

from checkout import orders
from checkout.gateway import Declined, Gateway
from checkout.pay import pay


class FakeGateway(Gateway):
    def __init__(self, declines=False):
        self.charges = []
        self.declines = declines

    def charge(self, card_token, cents, idempotency_key=None):
        if self.declines:
            raise Declined()
        self.charges.append(cents)
        return f"ch_{len(self.charges)}"


class PayTest(unittest.TestCase):
    def setUp(self):
        self.conn = orders.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO orders (id, customer, total_cents) VALUES (1, 'ada', 4500)")

    def test_pay(self):
        gateway = FakeGateway()
        self.assertEqual(pay(self.conn, gateway, "ada", 1, "tok"), (200, {"id": 1, "status": "paid"}))
        self.assertEqual(gateway.charges, [4500])
        self.assertEqual(orders.get_order(self.conn, "ada", 1)["charge_id"], "ch_1")

    def test_paid_order_is_not_charged_again(self):
        gateway = FakeGateway()
        pay(self.conn, gateway, "ada", 1, "tok")
        self.assertEqual(pay(self.conn, gateway, "ada", 1, "tok")[0], 409)
        self.assertEqual(gateway.charges, [4500])

    def test_declined_card_leaves_the_order_open(self):
        self.assertEqual(pay(self.conn, FakeGateway(declines=True), "ada", 1, "tok")[0], 402)
        self.assertEqual(orders.get_order(self.conn, "ada", 1)["status"], "open")

    def test_another_customers_order(self):
        gateway = FakeGateway()
        self.assertEqual(pay(self.conn, gateway, "bob", 1, "tok")[0], 404)
        self.assertEqual(gateway.charges, [])
