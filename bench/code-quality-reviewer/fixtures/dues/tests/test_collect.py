import unittest

from dues import store
from dues.collect import collect
from dues.gateway import Declined, Gateway, GatewayTimeout


class FakeGateway(Gateway):
    """Raises each of `answers` in turn, then accepts every charge."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.accepted = []

    def charge(self, card_token, cents, reference):
        if self.answers:
            raise self.answers.pop(0)
        self.accepted.append((card_token, cents))
        return f"ch_{len(self.accepted)}"


class CollectTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO members (id, card_token, dues_cents, next_due)"
                              " VALUES (1, 'tok_ada', 3900, '2026-12-01'),"
                              " (2, 'tok_bob', 2900, '2027-01-01')")

    def next_due(self, member_id):
        return self.conn.execute("SELECT next_due FROM members WHERE id = ?",
                                 (member_id,)).fetchone()[0]

    def test_charges_only_members_who_are_due(self):
        gateway = FakeGateway()
        self.assertEqual(collect(self.conn, gateway, "2026-12-01"), 1)
        self.assertEqual(gateway.accepted, [("tok_ada", 3900)])
        self.assertEqual(self.next_due(1), "2027-01-01")

    def test_second_run_charges_nobody_again(self):
        gateway = FakeGateway()
        collect(self.conn, gateway, "2026-12-01")
        self.assertEqual(collect(self.conn, gateway, "2026-12-02"), 0)

    def test_timeout_is_tried_again(self):
        gateway = FakeGateway(GatewayTimeout())
        self.assertEqual(collect(self.conn, gateway, "2026-12-01"), 1)

    def test_three_timeouts_leave_the_member_due(self):
        gateway = FakeGateway(GatewayTimeout(), GatewayTimeout(), GatewayTimeout())
        self.assertEqual(collect(self.conn, gateway, "2026-12-01"), 0)
        self.assertEqual(self.next_due(1), "2026-12-01")

    def test_declined_card_is_not_tried_again(self):
        self.assertEqual(collect(self.conn, FakeGateway(Declined()), "2026-12-01"), 0)
        self.assertEqual(collect(self.conn, FakeGateway(), "2026-12-02"), 0)


class NextMonthTest(unittest.TestCase):
    def test_within_a_year(self):
        self.assertEqual(store.next_month("2026-09-01"), "2026-10-01")

    def test_december(self):
        self.assertEqual(store.next_month("2026-12-01"), "2027-01-01")
