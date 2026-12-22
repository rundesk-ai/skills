import unittest

from sightings import api, report, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO members VALUES ('noor', 1), ('piet', 1), ('sam', 0)")
            self.conn.execute("INSERT INTO sightings (id, species, seen_on, seen_by) VALUES"
                              " (3, 'Osprey', '2025-04-02', 'sam'), (4, 'Osprey', '2025-04-09', 'noor')")

    def test_confirm(self):
        status, sighting = api.confirm(self.conn, "noor", 3)
        self.assertEqual((status, sighting["status"], sighting["decided_by"]), (200, "confirmed", "noor"))
        self.assertEqual(report.yearly(self.conn, 2025), [{"species": "Osprey", "seen": 1}])

    def test_confirm_twice(self):
        api.confirm(self.conn, "noor", 3)
        self.assertEqual(api.confirm(self.conn, "piet", 3), (409, {"error": "already confirmed by noor"}))

    def test_confirm_is_for_moderators(self):
        self.assertEqual(api.confirm(self.conn, "sam", 3)[0], 403)
        self.assertEqual(api.confirm(self.conn, "ghost", 3)[0], 403)

    def test_confirm_unknown(self):
        self.assertEqual(api.confirm(self.conn, "noor", 99)[0], 404)

    def test_reopen(self):
        api.confirm(self.conn, "noor", 3)
        status, sighting = api.reopen(self.conn, "piet", 3)
        self.assertEqual((status, sighting["status"], sighting["decided_by"]), (200, "pending", None))
        self.assertEqual(report.yearly(self.conn, 2025), [])

    def test_reopen_refusals(self):
        self.assertEqual(api.reopen(self.conn, "sam", 3)[0], 403)
        self.assertEqual(api.reopen(self.conn, "noor", 99)[0], 404)
