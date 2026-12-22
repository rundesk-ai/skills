import unittest

from grades import api, store


class DownloadTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO classes VALUES (1, 'Biology', 'okoro'), (2, 'Art', 'lind')")
            self.conn.execute("INSERT INTO marks VALUES (1, 'Reyes, Sol', 91), (1, 'Berg, Kim', 78)")

    def test_download(self):
        self.assertEqual(api.download(self.conn, "okoro", 1),
                         (200, 'pupil,mark\r\n"Berg, Kim",78\r\n"Reyes, Sol",91\r\n'))

    def test_class_with_no_marks(self):
        self.assertEqual(api.download(self.conn, "lind", 2), (200, "pupil,mark\r\n"))

    def test_unknown_class(self):
        self.assertEqual(api.download(self.conn, "okoro", 9)[0], 404)
