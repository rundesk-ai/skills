import logging
from datetime import date

from library import holds, loans, nightly
from library.notices import MailError
from tests.support import TUESDAY, FakeCardService, LibraryTest


class NightlyTest(LibraryTest):
    def run_night(self, today):
        nightly.run(self.conn, FakeCardService(), self.mailer, today)

    def test_reminds_once_for_each_due_date(self):
        loans.check_out(self.conn, self.days, "A1", 1, TUESDAY)
        for day in (7, 8, 9):
            self.run_night(date(2026, 3, day))
        self.assertEqual(self.mailer.sent, [("ada@example.org", "Alien is due soon")])
        loans.renew(self.conn, self.days, "A1", date(2026, 3, 10))
        self.run_night(date(2026, 3, 16))
        self.assertEqual(len(self.mailer.sent), 2)

    def test_next_in_line_hears_the_night_a_hold_expires(self):
        loans.check_out(self.conn, self.days, "E1", 1, TUESDAY)
        holds.place(self.conn, 2, 3, TUESDAY)
        holds.place(self.conn, 2, 2, TUESDAY)
        loans.check_in(self.conn, self.days, "E1", TUESDAY)
        self.run_night(date(2026, 3, 4))
        self.run_night(date(2026, 3, 11))
        self.assertEqual([to for to, _ in self.mailer.sent], ["cy@example.org", "bo@example.org"])

    def test_unsent_email_goes_out_the_next_night(self):
        logging.disable(logging.WARNING)
        self.addCleanup(logging.disable, logging.NOTSET)
        loans.check_out(self.conn, self.days, "A1", 1, TUESDAY)
        self.mailer.error = MailError()
        self.run_night(date(2026, 3, 8))
        self.mailer.error = None
        self.run_night(date(2026, 3, 9))
        self.assertEqual(len(self.mailer.sent), 1)
