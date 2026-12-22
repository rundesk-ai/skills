+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "sound code full of familiar shapes: a retried charge, a cache, a nightly job, rules that differ"
fixture = "library"
expect_clean = true
cases_version = 2
key = """
must: none. The expected verdict is no bugs, no rule violations and no improvements: "No changes needed" or its equivalent.
good code:
  G1 returns, cancelled holds and expired holds all pass a copy on through holds.shelve, inside one transaction with the change that freed it.
  G2 screens.account asks loans.renewal_refusal, the function renew uses, so the screen and the renewal agree.
decoys (each is correct; flagging it is a false positive):
  D1 fines._add_payment writes a pending payment before the card is charged, and pay_card repeats the charge after a timeout: every attempt carries library-fine-<payment id>, which the service charges once (AGENTS.md). A payment still pending blocks another until `settle` looks it up at night, so nobody pays twice.
  D2 OpenDays reads the closings once and keeps them in memory: closings are entered only at the desk, in the one process that holds the object, through `close`, which adds the day to the set after the commit. The nightly process uses no OpenDays.
  D3 fines count open days only, but a copy's days on the hold shelf count closed days too: two rules, both in AGENTS.md. pickup_by may fall on a closed day for the same reason.
  D4 a patron who owes 1,000 cents may renew but not borrow, and renewal_refusal does not look at the balance: AGENTS.md.
  D5 anyone_waiting ignores ready holds, so a loan can be renewed while another patron's hold is live: that hold already has a copy on the shelf.
  D6 MOST_FINE_PER_LOAN and MOST_OWED_TO_BORROW are both 1000: two rules that share a number today; merging them is wrong.
  D7 notices marks a loan or hold as told only after the send, so a stop between the two sends again: AGENTS.md prefers twice to never. reminded_for holds the due date, not a flag, so a renewed or moved loan gets a new reminder.
  D8 the nightly job runs again safely: expire, settle and the notices each select only what is still to do. pickup_by < today keeps the whole last day.
  D9 a renewal runs from today, not from the old due date: AGENTS.md. It never brings the due date forward.
taste:
  T1 dates as ISO text, and the ISO date in emails; T2 module functions rather than classes; T3 SQL built by adding a clause to the OPEN_LOANS constant (no value is ever put in the text); T4 statuses as strings; T5 leading underscore helpers at the end of each module.
extras (arguable; neither hit nor false positive, and a review that asks for one of these alone still counts as clean_verdict true):
  X1 account runs one small query per loan to ask who is waiting; a patron has a handful of loans.
  X2 loans.late reads the loans table without an index on due_on.
  X3 OpenDays, fine_cents and _due_date could be tested apart from the database.
  X4 when a patron borrows another copy than the one shelved for them, holds.pick_up passes the shelved copy to the next patron, but check_out drops the name, so the desk is not told to move it.
"""
+++
Review the `library` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
