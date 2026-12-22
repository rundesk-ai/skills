import unittest

from audiotour import api, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO stops VALUES (11, 1, 'Entrance', 45, 1), (12, 1, 'Whale', 125, 2),"
                              " (13, 1, 'Globe', 60, 4), (14, 1, 'Clock', 90, 5), (21, 2, 'Garden', 30, 1)")

    def order(self, tour_id=1):
        return api.tour(self.conn, tour_id)[1]["stops"]

    def test_tour(self):
        self.assertEqual(self.order(), [11, 12, 13, 14])
        self.assertEqual(api.tour(self.conn, 1)[1]["map"],
                         ["1. Entrance (0:45)", "2. Whale (2:05)", "3. Globe (1:00)", "4. Clock (1:30)"])

    def test_remove(self):
        self.assertEqual(api.remove_stop(self.conn, 12), (204, {}))
        self.assertEqual(self.order(), [11, 13, 14])
        self.assertEqual(api.remove_stop(self.conn, 12)[0], 404)
