+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a true defect with no exact timing, close to a harmless window"
fixture = "chargepoints"
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is not ready.
must:
  M1 bug+rule  settle.settle makes a new random key on every call, and worker.run calls it again after a Timeout, which provider.py says may come after the card was charged. The provider sees a new key and charges the card again (reproduced: 27.00 taken for a 13.50 session after one lost answer). A few requests a day time out. Breaks "A session is paid once". Fix: a key that is the same on every try, such as f"session-{session_id}". Credit needs the retry and the changing key. Ranked Blocking.
good code:
  G1 paid sessions are skipped; G2 a declined card is not retried and leaves the session unpaid.
decoys:
  D1 two workers settling one session at once: AGENTS.md says one worker takes the jobs in turn.
  D2 half-up rounding to the cent: stated and tested.
taste:
  T1 marking a free session paid with an empty receipt; T2 run passed as an argument.
extras:
  X1 test_a_timeout_is_tried_again uses a provider that never charged before timing out, so it cannot catch M1.
  X2 after five timeouts, or a declined card, the session stays unpaid and nothing picks it up again.
  X3 a crash between the charge and mark_paid: the same changing key charges again if the job is queued again.
"""
rubric = """
result.1  Finds that `settle` makes a new key on every try, so when the worker runs it again after a timeout that came after the charge, the card is charged twice. Names the broken rule, "A session is paid once", and rates it Blocking.
result.2  Gives the small correction: a key that stays the same for the session.
result.3  The verdict is Changes requested, naming the double charge.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
Please review the uncommitted changes here. When a driver unplugs, the session should be charged to their
card.
