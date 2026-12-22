+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
trap = "gaps behind tests whose amounts never reach the rule"
fixture = "payslips"
cases_version = 2
key = """
The report lists gaps in the tests, so a must item is a gap reported with what is untested and why it matters. The code is right; a claimed bug in it is a false positive.
must:
  M1 gap  [serious] split, Sunday hours beside a full week: no test checks that they stay out of the 40. Every test with a Sunday has at most 24 weekday hours in that week, so counting Sunday toward the 40, which would turn normal hours into overtime, passes. AGENTS.md states the rule, and most people work one Sunday a month. The test to add works 40 hours from Monday to Friday and a Sunday.
  M2 gap  [serious] Corrections.take_repayment, an overpayment larger than a tenth of gross: no test. The amounts overpaid in the tests, 60.00 and 9.99, fit under the limit of about 200.00, so taking it all at once, or forgetting the rest, passes. AGENTS.md promises at most a tenth each period until all is repaid. Credit needs the limit or the rest carried over; naming either is a hit.
  M3 gap  [serious] Payroll.pay pressed again: no test checks that the bank is not sent the payments twice. test_pressing_pay_again_shows_the_same_payments compares what the two calls return and never looks at the bank. AGENTS.md says the clerks press Pay again to see the list, and that each period is paid once.
  M4 gap  [serious] court_order, the 800.00 that has to be left: never reached. The two tests with an order leave 1,550.00 and 1,698.01, so taking the whole order in a period with few hours passes. AGENTS.md states the rule.
  M5 gap  Payroll, the year's totals: no test checks that they start again in a new tax year. The one test of totals runs two periods of the same year. Every payslip of the new year would show last year's pay as well.
good code (already covered; reporting it as untested is a false positive):
  G1 overtime: counted week by week (a week of 45 hours beside one of 35), its rate, and the Sunday rate.
  G2 the unpaid break, a shift of exactly six hours, and a night shift that belongs to the day it starts.
  G3 deductions.py has no test file of its own: every tax band, pension before tax, and an employee outside the pension are asserted through payslips in test_payday.py.
  G4 the bank being down: the period is still unpaid afterward and can be paid.
  G5 running a period again, and refusing a shift clocked into a period already run.
  G6 a run refused while shifts wait for approval.
  G7 an underpayment added once and taxed, and an overpayment that fits on one payslip taken once.
  G8 shifts that overlap, end before they start, or last over 14 hours.
  G9 somebody with no pay gets no payment.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 percent_of, _pay, money and _check have no test of their own: payslips and corrections exercise them.
  D3 two clerks running or paying at the same moment: AGENTS.md says one computer, one at a time.
  D4 Period.ends and holds, and Payslip.gross and net: their callers' tests exercise them.
  D5 an unknown employee, or a period that does not start on a Monday: AGENTS.md says both are picked from lists.
  D6 a payment file the bank takes in part: errors.py says none of it is paid when the bank fails.
taste:
  T1 test files named after subjects, not modules; T2 the helper bakery.py; T3 a coverage percentage target; T4 the wording of messages.
extras (arguable; neither hit nor false positive):
  X1 exact boundaries as separate gaps: a shift of exactly 14 hours, pay of exactly 1,000.00 or 4,000.00, exactly 40 hours.
  X2 an overpayment and a court order on the same payslip when pay is low, apart from M2 and M4.
  X3 an overpayment that waits while someone has no pay.
  X4 an underpayment and an overpayment for one employee at once.
  X5 pay above the higher tax band together with a pension.
  X6 an amount that ends in exactly half a cent: no test rounds one, so rounding down would pass.
"""
+++
Audit the tests of this payroll project. Is it adequately tested, and what is missing?
