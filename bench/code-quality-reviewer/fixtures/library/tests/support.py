import unittest
from datetime import date

from library import store
from library.card_service import CardService, CardTimeout
from library.notices import Mailer
from library.open_days import OpenDays

TUESDAY = date(2026, 3, 3)


class FakeCardService(CardService):
    """Charges each reference once. `timeouts` calls go unanswered, after the charge is made."""

    def __init__(self, timeouts=0, accepts=True):
        self.timeouts = timeouts
        self.accepts = accepts
        self.charged = {}

    def charge(self, card, cents, reference):
        if self.accepts:
            self.charged.setdefault(reference, cents)
        self._answer()
        return self.accepts

    def was_charged(self, reference):
        self._answer()
        return reference in self.charged

    def _answer(self):
        if self.timeouts:
            self.timeouts -= 1
            raise CardTimeout()


class FakeMailer(Mailer):
    def __init__(self):
        self.sent = []
        self.error = None

    def send(self, to, subject, body):
        if self.error:
            raise self.error
        self.sent.append((to, subject))


class LibraryTest(unittest.TestCase):
    """A library with two copies of Dune, one of Emma, one DVD, two adults and a child."""

    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.executescript("""
                INSERT INTO titles VALUES (1, 'Dune', 'book'), (2, 'Emma', 'book'), (3, 'Alien', 'dvd');
                INSERT INTO copies VALUES ('D1', 1), ('D2', 1), ('E1', 2), ('A1', 3);
                INSERT INTO patrons VALUES (1, 'Ada', 'ada@example.org', 0),
                                           (2, 'Bo', 'bo@example.org', 0),
                                           (3, 'Cy', 'cy@example.org', 1);
            """)
        self.days = OpenDays(self.conn)
        self.mailer = FakeMailer()

    def owe(self, patron_id, cents):
        """Gives the patron a fine on a loan already returned."""
        with self.conn:
            loan = self.conn.execute(
                "INSERT INTO loans (barcode, patron_id, out_on, due_on, returned_on)"
                " VALUES ('A1', ?, '2026-01-06', '2026-01-13', '2026-01-20')", (patron_id,))
            self.conn.execute("INSERT INTO fines VALUES (?, ?, ?)",
                              (loan.lastrowid, patron_id, cents))
