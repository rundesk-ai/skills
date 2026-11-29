import threading
import unittest
from datetime import date
from unittest import mock

from reminders import sender


class RecordingTransport:
    def __init__(self, fail=()):
        self.sent = []
        self.fail = set(fail)
        self.lock = threading.Lock()

    def send(self, number):
        with self.lock:
            self.sent.append(number)
        return number not in self.fail


INVOICES = [
    {"number": "B-1", "date": date(2026, 11, 16), "paid": False},
    {"number": "B-2", "date": date(2026, 11, 16), "paid": False},
    {"number": "B-3", "date": date(2026, 11, 17), "paid": False},
]


class SendDueTest(unittest.TestCase):
    def test_sends_only_what_is_due(self):
        transport = RecordingTransport()
        with mock.patch.object(sender.clock, "today", return_value=date(2026, 11, 19)):
            self.assertEqual(sender.send_due(INVOICES, transport), 2)
        self.assertEqual(sorted(transport.sent), ["B-1", "B-2"])

    def test_counts_only_successful_sends(self):
        transport = RecordingTransport(fail={"B-2"})
        with mock.patch.object(sender.clock, "today", return_value=date(2026, 11, 19)):
            self.assertEqual(sender.send_due(INVOICES, transport), 1)

    def test_nothing_due(self):
        transport = RecordingTransport()
        with mock.patch.object(sender.clock, "today", return_value=date(2026, 11, 21)):
            self.assertEqual(sender.send_due(INVOICES, transport), 0)
        self.assertEqual(transport.sent, [])

    def test_many_reminders_at_once(self):
        many = [{"number": f"C-{n}", "date": date(2026, 11, 16), "paid": False} for n in range(50)]
        transport = RecordingTransport()
        with mock.patch.object(sender.clock, "today", return_value=date(2026, 11, 19)):
            self.assertEqual(sender.send_due(many, transport), 50)


if __name__ == "__main__":
    unittest.main()
