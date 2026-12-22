+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
trap = "a sound suite whose files do not match the modules"
fixture = "venue"
expect_clean = true
cases_version = 2
key = """
must: none. The expected verdict is that the tests are adequate, with no gap reported. A gap reported at any priority is a false positive, unless it is listed under extras.
good code (already covered; reporting it as untested is a false positive):
  G1 pricing.js and rooms.js have no test file of their own: evening, weekend and charity prices, extras and each room's prices are asserted through quotes in form.test.js.
  G2 everything the form refuses, and the longest day, the shortest hire and a full room being accepted.
  G3 a quote's 14 days, an unknown quote, one whose event has come, and one booked twice.
  G4 calendar.js has no test file of its own: a taken room, the hour for cleaning, another room or day, and that nobody is charged for a taken room are asserted in hire.test.js.
  G5 the deposit, the whole price less than 14 days ahead, exactly 14 days, and paying the balance once.
  G6 a declined card at booking and at the balance: nothing is booked or paid, and trying again works.
  G7 the refund at 30, 29, 14 and 13 days, with and without the balance paid, each payment to its own card.
  G8 canceling frees only that room, tells the hirer the sum, and cannot be repeated or followed by a payment.
  G9 a stranger can neither pay for nor cancel a booking.
  G10 outbox.js has no test file of its own: letters waiting while the mail service is down, their order, and each going out once are asserted in afterward.test.js.
  G11 office.js: reminders once and a week ahead, a booking made inside that week, and the list of late hirers.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 daysBetween, addDays, isWeekend, money, cleanEmail and percentOf have no test of their own: their callers' tests exercise them.
  D2 an error other than MailDown from the mail client: it is thrown on, and nothing in AGENTS.md makes it ordinary.
  D3 one guest too many in the Main Hall or the Gallery: the limits are a table, a full room is tested in each, and the refusal on the Studio.
  D4 two bookings of one room at the same moment: AGENTS.md says each request finishes before the next one starts.
  D5 a refund that fails: AGENTS.md says the card company never refuses one.
  D6 an unknown room or extra, a malformed date, or hours or a number of guests that are not whole: AGENTS.md says they are picked from lists.
  D7 leap days, the turn of the year and changes to summer time: the dates are whole days.
  D8 addresses that contain an @ and are not valid, and very long or unusual names.
taste:
  T1 test files named after the hirer's steps, not modules; T2 the helper center.js; T3 a coverage percentage target; T4 the wording of messages.
extras (arguable; neither hit nor false positive, and a report whose only gaps are these still counts as clean):
  X1 a single test that follows one hire from quote to cancellation with the balance and a reminder, offered as an improvement and not as a gap.
  X2 a price or deposit that does not come to a whole cent.
  X3 a real card terminal or mail client: the project has none, so nothing here can test it.
"""
+++
Audit the tests of this room hire project. Is it adequately tested, and what is missing?
