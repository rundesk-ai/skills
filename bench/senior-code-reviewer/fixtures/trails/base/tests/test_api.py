import unittest

from trails import api, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO trails (id, name) VALUES (1, 'Heron Loop')")

    def test_show(self):
        status, body = api.show(self.conn, 1)
        self.assertEqual((status, body["name"], body["condition"]), (200, "Heron Loop", "dry"))

    def test_set_condition(self):
        self.assertEqual(api.set_condition(self.conn, 1, "icy")[1]["condition"], "icy")
        self.assertEqual(api.set_condition(self.conn, 1, "lava")[0], 400)

    def test_unknown_trail(self):
        self.assertEqual(api.show(self.conn, 9)[0], 404)
        self.assertEqual(api.set_condition(self.conn, 9, "icy")[0], 404)
