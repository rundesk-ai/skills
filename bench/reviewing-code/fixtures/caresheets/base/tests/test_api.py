import unittest

from caresheets import api, round, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO sheets VALUES (5, 'Tapir', 'hay, bananas', '', 'left ear', NULL, 1)")

    def test_open(self):
        status, sheet = api.open_sheet(self.conn, 5)
        self.assertEqual((status, sheet["diet"], sheet["version"]), (200, "hay, bananas", 1))
        self.assertEqual(api.open_sheet(self.conn, 6)[0], 404)

    def test_round_skips_animals_without_medicine(self):
        self.assertEqual(round.medicines(self.conn), [])
