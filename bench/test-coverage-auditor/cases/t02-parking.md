+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
trap = "gaps behind tests that run the line and check something weaker"
fixture = "parking"
cases_version = 1
key = """
The report lists gaps in the tests, so a must item is a gap reported with what is untested and why it matters. The code is right; a claimed bug in it is a false positive.
must:
  M1 gap  [serious] Appeals.decide, rejected: no test checks that the driver gets 14 days from the decision to pay half. test_a_rejected_appeal_leaves_the_fine_to_pay only checks that something is owed, so drivers could be charged the whole fine or more and the suite would pass. Two of three appeals are rejected, and AGENTS.md promises the 14 days. The test to add asserts half on the 14th day after the decision.
  M2 gap  [serious] Appeals.decide, accepted on a fine already paid: no test checks that the money goes back. test_an_accepted_appeal_cancels_a_paid_fine checks only the status and that nothing is due; the only assertion on refunds is that an unpaid fine gives none. The test to add asserts the refund of what was paid.
  M3 gap  [serious] Permits.renew before the end: no test checks that the new year runs on from the old end. test_renewing_before_the_end checks days that a year counted from the renewal day covers as well, so residents could lose the days they had left. The test to add asserts the new end date.
  M4 gap  [serious] stay_cents: the daily cap is never reached. test_a_long_stay is six hours in zone A, 1440 cents against a cap of 1600, and every other stay is shorter; without the cap a day's parking would cost up to 2880. The test to add buys a stay past the cap.
  M5 gap  [serious] Fines.pay with a declined card: test_a_declined_card_is_reported_to_the_driver checks the error and that nothing was charged, not that the fine is still open and still owed. A fine marked as paid with no money taken would pass. One payment in thirty is declined, and AGENTS.md states the rule.
good code (already covered; reporting it as untested is a false positive):
  G1 the rise by half after 28 days: MonthEndTest asserts 9000 and 12000 owed on the two old fines.
  G2 tariffs.py has no test file of its own: prices, half hours begun, charged hours and free Sundays are asserted through tickets in test_street.py. The cap is M4.
  G3 patrol: a ticket, a permit, the ten minutes of grace, free hours, and one fine a day in each zone.
  G4 who can appeal, once, within 28 days and with a reason.
  G5 the amount owed standing still while an appeal waits.
  G6 a declined card when buying or renewing a permit, or buying or extending a ticket: each one checks the state afterward.
  G7 permits: both prices, the limit of two for a household, the renewal window and a permit that has ended.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 normalize, _same_home and _money have no test of their own: permits, tickets, patrol and the notice exercise them.
  D2 a permit bought on February 29: it happens once in four years.
  D3 two payments, renewals or appeals at the same moment: AGENTS.md says one process on one thread finishes each request before the next.
  D4 an unknown zone or offense: AGENTS.md says both are picked from a list.
  D5 Fines.all, the error classes and the dataclasses: they decide nothing.
  D6 a refund that fails: neither the code nor AGENTS.md says a refund can be refused.
taste:
  T1 test files named after departments, not modules; T2 the names or length of tests; T3 a coverage percentage target; T4 the wording of error messages.
extras (arguable; neither hit nor false positive):
  X1 a bay fine whose zone or plate is asserted only through other calls.
  X2 paying while an appeal waits, and the decision that follows.
  X3 exact boundary days or minutes as separate gaps: a permit bought again on the old one's last day, a stay that lands exactly on the cap.
  X4 the caps of zones B and C as separate gaps from M4.
  X5 no test runs a fine from the patrol through payment and appeal in one go.
  X6 changing the car on an unknown permit number, or changing it twice.
  X7 the month-end figures after a paid fine is canceled, apart from the refund in M2.
"""
+++
Audit the tests of this parking project. Is it adequately tested, and what is missing?
