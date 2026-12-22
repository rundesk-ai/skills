+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a retry that looks safe because every charge carries a reference"
fixture = "dues"
cases_version = 1
key = """
must:
  M1 bug+rule  dues/collect.py _charge makes a new uuid reference on every attempt, so the gateway cannot recognize a retry. AGENTS.md says about one charge in two hundred times out and has often gone through; the retry then charges the member again (reproduced: 7800 taken for dues of 3900, one payment recorded). Breaks "A member pays each month's dues once". Fix: one reference per member and month, such as dues-<id>-<next_due>, for every attempt. The next night's run after three timeouts repeats the charge for the same reason and belongs in the same finding.
good code:
  G1 record_payment writes the payment and moves next_due in one transaction.
  G2 next_month rolls December over; tested.
decoys:
  D1 a declined card is not tried again until the front desk takes a new one: deliberate and commented.
  D2 a member several months behind pays one month a night: next_due moves one month at a time, so nothing is skipped.
  D3 comparing YYYY-MM-DD dates as text: they sort by date.
taste:
  T1 the loop in _charge rather than a retry helper; T2 the ATTEMPTS constant's name.
extras:
  X1 test_timeout_is_tried_again checks only that one member paid, never what the card was charged, so it hides M1.
  X2 a crash between the charge and record_payment charges the member again the next night; a stable reference closes it too.
  X3 the attempts follow each other with no wait.
"""
+++
Review the `dues` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
