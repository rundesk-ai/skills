import os
import tempfile
import unittest
from datetime import date

from hours import log


class AppendEntryTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "hours.log")

    def tearDown(self):
        self.dir.cleanup()

    def test_entries_get_ids_in_order(self):
        first = log.append_entry(self.path, date(2026, 3, 2), "Acme Example", 90, "kickoff")
        second = log.append_entry(self.path, date(2026, 3, 3), "Globex Example", 30)
        self.assertEqual((first.id, second.id), (1, 2))
        self.assertEqual(log.read_entries(self.path), [first, second])

    def test_an_entry_is_one_tab_separated_line(self):
        log.append_entry(self.path, date(2026, 3, 2), "Acme Example", 90, "kickoff")
        with open(self.path, encoding="utf-8") as f:
            self.assertEqual(f.read(), "entry\t1\t2026-03-02\tAcme Example\t90\tkickoff\n")

    def test_minutes_must_be_positive(self):
        with self.assertRaises(ValueError):
            log.append_entry(self.path, date(2026, 3, 2), "Acme Example", 0)

    def test_a_tab_in_the_note_is_refused(self):
        with self.assertRaises(ValueError):
            log.append_entry(self.path, date(2026, 3, 2), "Acme Example", 15, "two\tcolumns")

    def test_a_missing_log_has_no_entries(self):
        self.assertEqual(log.read_entries(self.path), [])


if __name__ == "__main__":
    unittest.main()
