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

    def test_move(self):
        for stop_id, place, expected in ((14, 1, [14, 11, 12, 13]), (14, 4, [11, 12, 13, 14]),
                                         (12, 3, [11, 13, 12, 14]), (12, 3, [11, 13, 12, 14])):
            status, body = api.move_stop(self.conn, stop_id, {"place": place})
            self.assertEqual((status, body["stops"]), (200, expected))
            self.assertEqual(self.order(), expected)

    def test_move_leaves_other_tours_alone(self):
        api.move_stop(self.conn, 14, {"place": 1})
        self.assertEqual(store.get(self.conn, 21)["position"], 1)

    def test_move_after_a_removal(self):
        api.remove_stop(self.conn, 12)
        self.assertEqual(api.move_stop(self.conn, 14, {"place": 2})[1]["stops"], [11, 14, 13])

    def test_move_outside_the_tour(self):
        for place in (0, 5, -1):
            self.assertEqual(api.move_stop(self.conn, 12, {"place": place}),
                             (400, {"error": "choose a place from 1 to 4"}))
        self.assertEqual(self.order(), [11, 12, 13, 14])

    def test_move_unknown(self):
        self.assertEqual(api.move_stop(self.conn, 99, {"place": 1})[0], 404)
