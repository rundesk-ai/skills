import unittest

from lostproperty import desk, store


class DeskTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.sent = []

    def file(self, name="Ana", item="umbrella"):
        return desk.file_claim(self.conn, lambda *mail: self.sent.append(mail), name, "555-0100",
                               "ana@example.com", item)[1]["id"]

    def test_file_claim(self):
        claim = store.get(self.conn, self.file())
        self.assertEqual((claim["name"], claim["status"]), ("Ana", "searching"))
        self.assertEqual(self.sent, [("ana@example.com", "We are looking for your umbrella.")])

    def test_hand_over_deletes_the_claim(self):
        claim_id = self.file()
        self.assertTrue(store.mark_found(self.conn, claim_id))
        self.assertEqual(desk.hand_over(self.conn, claim_id), (204, {}))
        self.assertIsNone(store.get(self.conn, claim_id))
        self.assertEqual(desk.hand_over(self.conn, claim_id)[0], 404)
