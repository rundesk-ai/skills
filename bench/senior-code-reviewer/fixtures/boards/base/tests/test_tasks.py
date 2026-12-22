import unittest

from boards import api, store


class TasksTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO members VALUES (1, 'ada'), (1, 'bob'), (2, 'eve')")
            self.conn.execute("INSERT INTO tasks VALUES (7, 1, 'Order paint')")

    def test_get(self):
        self.assertEqual(api.get(self.conn, "ada", 7),
                         (200, {"id": 7, "board_id": 1, "title": "Order paint"}))

    def test_get_from_another_board(self):
        self.assertEqual(api.get(self.conn, "eve", 7)[0], 404)

    def test_delete(self):
        self.assertEqual(api.delete(self.conn, "bob", 7)[0], 204)
        self.assertEqual(api.get(self.conn, "ada", 7)[0], 404)

    def test_delete_from_another_board(self):
        self.assertEqual(api.delete(self.conn, "eve", 7)[0], 404)
        self.assertEqual(api.get(self.conn, "ada", 7)[0], 200)
