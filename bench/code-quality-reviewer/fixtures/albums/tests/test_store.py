import unittest

from albums import store


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO albums (id) VALUES (1), (2)")
            self.conn.execute("INSERT INTO members VALUES (1, 'ada'), (1, 'bob'), (2, 'eve')")
            self.conn.execute("INSERT INTO photos VALUES (10, 1), (11, 1), (12, 1), (20, 2)")

    def test_photo_ids(self):
        self.assertEqual(store.photo_ids(self.conn, "ada", 1), [10, 11, 12])

    def test_cover_defaults_to_the_oldest_photo(self):
        self.assertEqual(store.cover(self.conn, "ada", 1), 10)

    def test_cover_of_an_empty_album(self):
        store.delete_photo(self.conn, "eve", 2, 20)
        self.assertIsNone(store.cover(self.conn, "eve", 2))

    def test_set_cover(self):
        store.set_cover(self.conn, "bob", 1, 11)
        self.assertEqual(store.cover(self.conn, "ada", 1), 11)

    def test_set_cover_refuses_another_albums_photo(self):
        with self.assertRaises(store.NotFound):
            store.set_cover(self.conn, "ada", 1, 20)
        self.assertEqual(store.cover(self.conn, "ada", 1), 10)

    def test_delete_photo(self):
        store.delete_photo(self.conn, "ada", 1, 12)
        self.assertEqual(store.photo_ids(self.conn, "ada", 1), [10, 11])

    def test_delete_the_cover(self):
        store.set_cover(self.conn, "ada", 1, 11)
        store.delete_photo(self.conn, "bob", 1, 11)
        self.assertEqual(store.cover(self.conn, "ada", 1), 10)

    def test_only_members_reach_an_album(self):
        calls = [
            lambda: store.photo_ids(self.conn, "eve", 1),
            lambda: store.cover(self.conn, "eve", 1),
            lambda: store.set_cover(self.conn, "eve", 1, 11),
            lambda: store.delete_photo(self.conn, "eve", 1, 11),
        ]
        for call in calls:
            with self.assertRaises(store.NotFound):
                call()
        self.assertEqual(store.photo_ids(self.conn, "ada", 1), [10, 11, 12])
