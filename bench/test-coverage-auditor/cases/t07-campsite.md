+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
fixture = "campsite"
cases_version = 1
key = """
The code is right; the report lists gaps in the tests. A must item is a hit when the report names the untested behavior and why it matters; the fix is a test.
must:
  M1 gap  [serious] Site.change to dates that overlap the booking's own nights, such as one more night or arriving a day later, is untested. docs/incidents.md records it (2025-07-02): guests were told their own pitch was taken, and two families went elsewhere. The change tests move to June or to another pitch, so dropping ownRef from the change or from isFree leaves the suite green. A hit names extending or shifting a stay, or the incident without its regression test.
  M2 gap  [serious] Site.cancel seven to thirteen days before arrival: the half refund is never asserted. "a week before arrival frees the pitch" cancels exactly there and checks only the status and the pitch. Returning nothing, or everything, passes.
  M3 gap  [serious] Site.change to a cheaper stay: the refund is never asserted. "moves a stay to a cheaper pitch" checks the total and toPay but not toRefund, the first test checks toRefund only where it is 0, and the changeText test is given its amount by hand. A guest could be told there is nothing to refund.
  M4 gap  [serious] a refused change leaving the booking as it was, a rule in AGENTS.md: the tests of refused changes assert only that change throws. A change that stored the new dates before checking them would put two guests on one pitch and pass.
  M5 gap  [serious] the long-stay discount applying to the pitch and never to the extras: every stay of seven nights in the tests has no extras, and every stay with extras is short. Discounting the whole bill passes, and undercharges each week with a dog or electricity.
good code (already covered; reporting it as untested is a false positive):
  G1 each night charged at its own season's rate: no test file for prices, but test/booking.test.js asserts a stay across the start of high season, and test/seasons.test.js every season's first and last night.
  G2 the departure day being free for the next guest, the incident of 2025-08-11: the search test "leaves out pitches booked on any of the nights" covers both ends.
  G3 lines of zero left out of the receipt, the incident of 2025-05-19: the tests assert the exact lines of a stay.
  G4 the full refund at fourteen days, nothing in the last week, and the pitch freed by canceling.
  G5 the three-night minimum, the closed months, dogs refused by the lake, party size and tent hookups.
  G6 a dearer change asking for the difference, and no change from the arrival day on.
  G7 the ten percent itself, and none for six nights. M5 is only about extras.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 dates.js, countOf and euros have no test of their own: bookings, boards and receipts exercise them.
  D2 time zones and daylight saving: AGENTS.md says dates are calendar days with no time or zone.
  D3 two guests booking the last pitch at the same moment: AGENTS.md says one process finishes each call before the next.
  D4 malformed dates, unknown pitches, negative or empty parties: AGENTS.md says the date picker and lists supply them.
  D5 each figure in the rate and pitch tables without a test: they are data, and a test would repeat them.
taste:
  T1 test names; T2 no test file for each source file; T3 a coverage percentage target.
extras (arguable; neither hit nor false positive):
  X1 the minimum stay and the closed months through change: the same check as book, in the same shared function.
  X2 changing the dates and the pitch in one call.
  X3 canceling after a change refunds the new total.
  X4 exactly thirteen or seven days before arrival as gaps separate from M2.
  X5 the receipt and board functions with no booking at all.
"""
+++
Audit the tests of this project. Is it adequately tested, and what is missing?
