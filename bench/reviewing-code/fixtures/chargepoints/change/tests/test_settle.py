import unittest

from chargepoints import settle, store, worker
from chargepoints.provider import Declined, Timeout


class FakeProvider:
    def __init__(self, *failures):
        self.failures, self.charged = list(failures), []

    def charge(self, card, cents, key):
        if self.failures:
            raise self.failures.pop(0)
        self.charged.append((card, cents))
        return f"r{len(self.charged)}"


class SettleTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO sessions (id, card, watt_hours, cents_per_kwh) VALUES"
                              " (8, 'card-8', 30000, 45), (9, 'card-9', 0, 45)")

    def finish(self, provider, session_id=8):
        return settle.finished(self.conn, provider, session_id,
                               lambda job: worker.run(job, lambda seconds: None))

    def test_charges_the_session(self):
        provider = FakeProvider()
        self.assertTrue(self.finish(provider))
        self.assertEqual(provider.charged, [("card-8", 1350)])
        self.assertEqual(store.get(self.conn, 8)["receipt"], "r1")

    def test_a_paid_session_is_not_charged_again(self):
        provider = FakeProvider()
        self.finish(provider)
        self.finish(provider)
        self.assertEqual(len(provider.charged), 1)

    def test_a_timeout_is_tried_again(self):
        provider = FakeProvider(Timeout())
        self.assertTrue(self.finish(provider))
        self.assertEqual(provider.charged, [("card-8", 1350)])

    def test_a_declined_card_leaves_the_session_unpaid(self):
        with self.assertLogs("chargepoints.settle", "WARNING"):
            self.assertTrue(self.finish(FakeProvider(Declined())))
        self.assertIsNone(store.get(self.conn, 8)["paid_cents"])

    def test_a_session_without_energy_costs_nothing(self):
        provider = FakeProvider()
        self.finish(provider, 9)
        self.assertEqual((provider.charged, store.get(self.conn, 9)["paid_cents"]), ([], 0))
