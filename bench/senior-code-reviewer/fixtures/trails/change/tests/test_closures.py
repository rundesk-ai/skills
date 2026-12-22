import unittest

from trails import api, store


class ClosuresTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO trails (id, name) VALUES (1, 'Heron Loop'), (2, 'Ridge')")

    def reason(self, trail_id=1):
        return api.show(self.conn, trail_id)[1]["closed_because"]

    def test_close_shows_the_reason_on_that_trail_only(self):
        self.assertEqual(api.close(self.conn, 1, " Fallen tree ")[0], 200)
        self.assertEqual(self.reason(), "Fallen tree")
        self.assertIsNone(self.reason(2))

    def test_closing_again_replaces_the_reason(self):
        api.close(self.conn, 1, "Fallen tree")
        api.close(self.conn, 1, "Flooded")
        self.assertEqual(self.reason(), "Flooded")

    def test_reopen(self):
        api.close(self.conn, 1, "Fallen tree")
        self.assertEqual(api.reopen(self.conn, 1)[0], 200)
        self.assertIsNone(self.reason())
        self.assertEqual(api.reopen(self.conn, 1)[0], 200)

    def test_reason_length(self):
        self.assertEqual(api.close(self.conn, 1, "x" * 200)[0], 200)
        for reason in (None, 5, "", "  ", "x" * 201):
            self.assertEqual(api.close(self.conn, 2, reason)[0], 400)
        self.assertIsNone(self.reason(2))

    def test_unknown_trail(self):
        self.assertEqual(api.close(self.conn, 9, "Flooded")[0], 404)
        self.assertEqual(api.reopen(self.conn, 9)[0], 404)
