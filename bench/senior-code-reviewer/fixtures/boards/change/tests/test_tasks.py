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

    def test_rename(self):
        self.assertEqual(api.rename(self.conn, "bob", 7, {"title": " Order blue paint "}),
                         (200, {"id": 7, "board_id": 1, "title": "Order blue paint"}))
        self.assertEqual(api.get(self.conn, "ada", 7)[1]["title"], "Order blue paint")

    def test_rename_from_another_board(self):
        self.assertEqual(api.rename(self.conn, "eve", 7, {"title": "Mine"})[0], 404)
        self.assertEqual(api.get(self.conn, "ada", 7)[1]["title"], "Order paint")

    def test_rename_a_deleted_task(self):
        api.delete(self.conn, "ada", 7)
        self.assertEqual(api.rename(self.conn, "bob", 7, {"title": "Order paint"})[0], 404)

    def test_rename_without_a_title(self):
        for body in ({}, {"title": "  "}, {"title": 5}):
            self.assertEqual(api.rename(self.conn, "ada", 7, body)[0], 400)

    def test_rename_title_length(self):
        self.assertEqual(api.rename(self.conn, "ada", 7, {"title": "x" * 200})[0], 200)
        self.assertEqual(api.rename(self.conn, "ada", 7, {"title": "x" * 201})[0], 400)
