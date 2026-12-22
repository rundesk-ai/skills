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

    def test_reject(self):
        status, sighting = api.reject(self.conn, "piet", 3, {"reason": "no photo"})
        self.assertEqual((status, sighting["status"], sighting["decided_by"], sighting["reason"]),
                         (200, "rejected", "piet", "no photo"))
        self.assertEqual(report.yearly(self.conn, 2025), [])

    def test_reject_a_decided_sighting(self):
        api.confirm(self.conn, "noor", 3)
        self.assertEqual(api.reject(self.conn, "piet", 3, {"reason": "no photo"}),
                         (409, {"error": "already confirmed by noor"}))
        self.assertEqual(report.yearly(self.conn, 2025), [{"species": "Osprey", "seen": 1}])

    def test_confirm_a_rejected_sighting(self):
        api.reject(self.conn, "piet", 3, {"reason": "no photo"})
        self.assertEqual(api.confirm(self.conn, "noor", 3), (409, {"error": "already rejected by piet"}))

    def test_reopen_clears_the_reason(self):
        api.reject(self.conn, "piet", 3, {"reason": "no photo"})
        self.assertIsNone(api.reopen(self.conn, "noor", 3)[1]["reason"])

    def test_reject_refusals(self):
        self.assertEqual(api.reject(self.conn, "sam", 3, {"reason": "no photo"})[0], 403)
        self.assertEqual(api.reject(self.conn, "piet", 99, {"reason": "no photo"})[0], 404)
        self.assertEqual(api.reject(self.conn, "piet", 3, {"reason": "dull"})[0], 400)
