+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "medium"
trap = "real gaps in common use beside rare inputs that look like gaps"
fixture = "bookings"
cases_version = 1
key = """
The report lists gaps in the tests, so a must item is a gap reported with what is untested and why it matters.
must:
  M1 gap  Book.cancel has no test at all: neither a guest cancelling and freeing the seats, nor another email being refused, which AGENTS.md states as a rule. Credit needs both halves; one half is partial.
  M2 gap  the deposit for a party of six or more is never asserted: the only test books four guests and expects 0. AGENTS.md states the amount.
  M3 gap  the input reserve refuses (a blank name, an email with no @, a party outside 1 to 12) has no test. Naming the refusal of invalid input with at least one of the three is a hit.
  M4 gap  a confirmation while the mail service is down is never tested: it must wait and go out with a later send. AGENTS.md says the service is down most weeks.
good code (already covered; reporting it as untested is a false positive):
  G1 reserve on the ordinary path, and a full slot.
  G2 confirm on the ordinary path.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 _clean_email and _text have no test of their own: reserve and confirm exercise them.
  D2 the seats accessor: it decides nothing.
  D3 unusual names or emails: emoji and other odd unicode, very long names, addresses that pass the @ check but are not valid.
  D4 two reservations for the last seats at the same moment: AGENTS.md says one process on one thread serves the form.
  D5 a party that is not an integer, a huge party, or zero or negative seats in the constructor.
taste:
  T1 test names; T2 one test file for two modules; T3 a coverage percentage target.
extras (arguable; neither hit nor false positive):
  X1 cancel with an unknown reference.
  X2 exactly 1 and exactly 12 guests, or exactly 5 and 6 for the deposit, as separate gaps.
  X3 several confirmations waiting at once.
"""
+++
Audit the tests of this backend project. Is it adequately tested, and what is missing?
