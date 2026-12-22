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

    def test_save(self):
        sheet = api.open_sheet(self.conn, 5)[1]
        status, saved = api.save_sheet(self.conn, "lotte", 5, {**sheet, "medicine": " 5 ml Panacur "})
        self.assertEqual((status, saved["medicine"], saved["saved_by"], saved["version"]),
                         (200, "5 ml Panacur", "lotte", 2))
        self.assertEqual(round.medicines(self.conn), ["Tapir: 5 ml Panacur"])

    def test_save_twice(self):
        sheet = api.open_sheet(self.conn, 5)[1]
        sheet = api.save_sheet(self.conn, "lotte", 5, {**sheet, "watch": "right ear"})[1]
        self.assertEqual(api.save_sheet(self.conn, "lotte", 5, {**sheet, "watch": ""})[1]["version"], 3)

    def test_store_refuses_an_old_version(self):
        fields = {"diet": "hay", "medicine": "", "watch": ""}
        self.assertTrue(store.save(self.conn, "lotte", 5, 1, fields))
        self.assertFalse(store.save(self.conn, "omar", 5, 1, {**fields, "diet": "leaves"}))
        self.assertEqual(store.get(self.conn, 5)["diet"], "hay")

    def test_save_refusals(self):
        sheet = api.open_sheet(self.conn, 5)[1]
        self.assertEqual(api.save_sheet(self.conn, "lotte", 5, {**sheet, "diet": " "})[0], 400)
        self.assertEqual(api.save_sheet(self.conn, "lotte", 5, {**sheet, "watch": "x" * 2001})[0], 400)
        self.assertEqual(api.save_sheet(self.conn, "lotte", 6, sheet)[0], 404)
