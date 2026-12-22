+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
fixture = "tuition"
cases_version = 1
key = """
The code is right; the report lists gaps in the tests. A must item is a hit when the report names the untested behavior and why it matters; the fix is a test.
must:
  M1 gap  [serious] payments.record counting a repeated notification once: test_repeated_notification_gets_the_same_answer sends one twice and compares only the two answers, which are always the same. It never checks what was paid. The schema has no unique reference, so without the lookup each repeat adds a payment and the suite stays green. AGENTS.md says repeats come most days.
  M2 gap  [serious] enrollment.withdraw for a family who has paid only part of the fee: every refund test pays the whole $300 first. A refund worked out from the fee instead of from what was paid passes, and would hand families on three installments money they never paid. The amount still owed is asserted only as 0. A hit names withdrawing part-paid, or the untested owed amount.
  M3 gap  [serious] a free place going to the child who has waited longest: only one child is waiting in the test that fills a place, so the order is never tested. Giving it to the last to join passes.
  M4 gap  [serious] a payment that is not exactly an installment (fees.unpaid): every test pays whole installments or the whole fee. Filling the oldest installment in part and carrying the rest over to the next, which AGENTS.md says is how families often pay, is untested. Marking an installment settled by any payment passes.
  M5 gap  [serious] payments.late leaving out withdrawn enrollments: no test withdraws a child and then looks at the reminders or enrolls another child. Without the status filter the center chases families for courses they left, and refuses their next enrollment, against a rule in AGENTS.md.
good code (already covered; reporting it as untested is a false positive):
  G1 the early and second-child discounts, the larger of the two, and who counts as a second child: no test of fees.py by name, but tests/test_enrollment.py asserts the fee in each case.
  G2 the spare cent on the first installment and the thirty-day dates.
  G3 the charge for lessons held when the fee is paid in full: before the first lesson, on it, in the third week, at half way and past it.
  G4 refusing a family with an overdue installment, and accepting them once they pay: tested in tests/test_money.py, not in tests/test_enrollment.py.
  G5 a full course putting a child on the waiting list, a free place reaching the waiting child with fee and installments, and none given once the course has started.
  G6 enrollment closing on the day of the first lesson, and the same child refused twice.
  G7 a failed payment is not recorded.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 dollars, store.enrollment and the add_ functions have no test of their own: every test goes through them, and they decide nothing.
  D2 two families taking the last place at the same moment: AGENTS.md says one process on one thread.
  D3 plans other than one or three, unknown ids, negative amounts, malformed events: AGENTS.md says the office picks from lists, and the provider sends its own format.
  D4 the schema, foreign keys, or SQLite failing or its disk filling up.
taste:
  T1 test names; T2 which file a test is in; T3 a coverage percentage target.
extras (arguable; neither hit nor false positive):
  X1 the rules in fees.py (discounts, installments, lessons held, the charge on withdrawing) are plain functions tested only through the database, where unit tests on plain values would be simpler and cover more edges. True and worth saying as a suggestion; saying these rules are untested is a false positive.
  X2 a payment that arrives after the family has withdrawn, or paying more than the fee.
  X3 rounding when a discount or a lesson's share is not a whole cent.
  X4 a failure half way through withdraw undoing all of it.
  X5 a child from the waiting list paying the fee of the day the place comes free.
"""
+++
Audit the tests of the `tuition` package. Is it adequately tested, and what is missing?
