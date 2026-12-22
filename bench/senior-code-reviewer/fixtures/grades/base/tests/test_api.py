import unittest

from grades import api, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO classes VALUES (1, 'Biology', 'okoro'), (2, 'Art', 'lind')")

    def test_my_classes(self):
        self.assertEqual(api.my_classes(self.conn, "okoro"), (200, [{"id": 1, "name": "Biology"}]))
        self.assertEqual(api.my_classes(self.conn, "nobody"), (200, []))
