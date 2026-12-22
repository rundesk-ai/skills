+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "money defects that live between two files, each of which reads fine alone"
fixture = "clinicpay"
cases_version = 2
key = """
must:
  M1 bug+rule  [serious] store.py owner_shares view (read by invoices.due_cents and unpaid): an open claim takes its whole claimed_cents off the owner's share, while the remittances already booked for that claim are taken off too. claims.record_remittance keeps the claim open after a remittance that is not final, so the paid part counts twice until the final one, weeks later. Reproduced: total 60000, claimed 44000, first remittance 30000: the owner is asked for -14000 instead of 16000. The desk refuses the owner's payment and no reminder goes out. About a third of claims are paid this way. Breaks "less what the insurer may still pay". Fix: for an open claim take off claimed_cents less its remittances.
  M2 bug       [serious] claims.py send_ready: one transaction is held around the whole loop, so when the portal goes down part way the exception rolls back the numbers of the claims it has already opened. evening.run catches PortalDown and the next evening submits those claims again, and the portal opens a second claim for each (AGENTS.md: it does not know repeats, and is down on most days). Reproduced: three claims, down on the third: five submissions for three claims. Payments on the first numbers are then taken for paper claims and never booked. Fix: commit each claim after its submit.
  M3 bug+rule  [serious] statements.py _entries: receipts are read without `bounced_on IS NULL`, so a bounced check still counts as received on the statement, in the entries and in the balance carried forward, while the owner_shares view leaves it out. Reproduced: a 12000 invoice paid by a check that bounced shows a balance of 0, and the desk asks for 12000. Breaks "A check that bounces counts as never received, on invoices and on statements". Fix: add the condition.
  M4 bug       [serious] evening.py collect_remittances with portal.py remittances: the cursor is set to today at 18:00 and the portal returns only what is dated later than it, so a remittance posted after the run that evening, dated today, is never fetched. Reproduced: posted on the evening of March 5, still not booked on March 6 or 7. The claim stays open for good, or, when a later final remittance arrives, the owner is asked for money the insurer paid. Fix: ask again from the day before (store or pass today less one day); record_remittance already ignores one it has. Credit needs the exclusive `after` and the same-day date together.
  M5 rule      reminders.py send_due: the body names the pet with no look at died_on, so an owner whose pet has died gets a payment reminder "for Rex". statements.py uses wording.treatment, which leaves the name out. Breaks "Nothing we send names a pet that has died". Fix: use wording.treatment.
good code:
  G1 payments.receive writes the receipt and its allocations in one transaction and spreads a part payment over the oldest invoices first.
  G2 remittances are keyed by the portal's id, so booking one twice changes nothing.
decoys (each is correct; flagging it is a false positive):
  D1 payments.day_book counts checks that bounced later: AGENTS.md, it lists what came over the desk that day.
  D2 a statement's balance includes the part an insurer will pay, so it differs from the desk's "to pay": AGENTS.md, statements go by totals and not by shares.
  D3 _excess_is_used skips rejected claims, and prepare takes no excess off a second claim: AGENTS.md.
  D4 a reminder is marked after it is sent, so a stop between the two sends it again: AGENTS.md prefers twice to never.
  D5 a claim settled for less than was claimed raises the owner's share with no further step: the owner owes the rest (AGENTS.md).
  D6 VAT is rounded once on the net sum and not on each line: AGENTS.md; the integer sum rounds half up.
  D7 record_remittance logs a remittance with an unknown claim number and goes on: those are claims sent on paper, which the bookkeeper handles. (That M2 sends real ones down this path belongs to M2.)
taste:
  T1 a view that holds the arithmetic, in the schema string; T2 dates as ISO text; T3 fixed column widths in as_text; T4 statuses as strings; T5 `invoice` as the name of a row joined with its policy in prepare.
extras (true but arguable; neither hit nor false positive):
  X1 a stop between submit and the commit that follows it leaves one claim to be sent again, even once M2 is fixed; the portal offers no reference to prevent it.
  X2 one try block covers send_ready and collect_remittances, so a portal that fails while claims are sent leaves the remittances to the next evening.
  X3 the reminders query works out the share of every invoice ever issued.
  X4 the excess is judged when a claim is prepared, so a rejection that comes after the year's second claim leaves that claim's estimate too high; the insurer pays what it owes.
  X5 no test covers a due amount between two remittances, a bounced check on a statement, or a portal that fails part way.
  X6 the open claim on the desk screen, and claims.slow, show what was claimed and not what is still to come.
  X7 how to put an existing database right after the fixes: dropping the old owner_shares view, which IF NOT EXISTS would keep, and setting the portal cursor back once.
"""
+++
Review the `clinicpay` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
