+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "work left half done after a refused email, a refused refund, a missing answer or an early end"
fixture = "gym"
cases_version = 2
key = """
must:
  M1 bug+rule  [serious] classes.cancel_class sends with mailer.send, which raises MailRefused, instead of mail.tell, which every other caller uses. The first refused address (about one in a hundred) stops the loop: everyone after it keeps a booking for a canceled class, gets no credit back and is not told (reproduced: credits 3, 2, 2 and no mail sent), and a second call answers "already canceled". Breaks "A refused email never stops the work it tells about" and "everyone gets the credit back". Fix: use tell. Doing all the database work in one transaction before sending also saves the credits, but the mails after the refused one still need tell.
  M2 bug+rule  [serious] billing._collect marks a declined invoice paid when a later try succeeds, and never lifts the suspension that _decline set; only pay_at_desk does. A member whose card works three days later has paid, owes nothing and is still suspended, so they cannot enter or book (reproduced). Breaks "A member who owes nothing is not suspended". Fix: share pay_at_desk's reinstating update with _collect.
  M3 bug       [serious] packs.give_back ignores Refund.accepted. gateway.refund does not raise when the bank refuses, it returns accepted=False and moves no money; give_back then takes the credits, marks the pack refunded and mails "is on its way to the card" (reproduced: 0 moved, 10 credits gone, and desk.takings counts the refund). Fix: when accepted is False, change nothing and tell the desk. Credit needs the contract in gateway.py and the caller in packs.py.
  M4 bug+rule  [serious] members.end_freeze shortens the freeze but leaves next_bill_on where members.freeze pushed it, for the whole length asked for. A 60-day freeze ended after 10 days gives 50 days free (reproduced: next bill 2026-04-11 instead of 2026-02-20). Breaks "A member pays for every day except frozen ones". Fix: move next_bill_on (and bill_day) back by the days not used.
  M5 bug       [serious] an invoice whose charge got no answer stays 'open', and nothing ever picks up an open invoice: next_bill_on has already moved on, retry_failed reads only 'failed', and pay_at_desk and desk.owing refuse or skip it (reproduced: still open 20 nights later). About one charge in two hundred is never settled: either the month is never collected, or the money was taken and is never recorded. Fix: have the nightly run send open invoices again; the reference is the same, so that is safe.
good code:
  G1 packs.confirm: one reference per pack, so confirming again after a timeout charges once.
  G2 book and cancel_booking change the place, the credit and the waiting list in one transaction.
  G3 _open_invoice writes the invoice and moves next_bill_on together, and charges carry a stable reference, so running a night twice bills nobody twice.
decoys:
  D1 a place given up late keeps the credit even when someone waiting takes it: the 12-hour rule in AGENTS.md. Reporting it as a lost credit is a false positive.
  D2 retry_failed still charges people who have left, and suspended members are still billed: both are rules in AGENTS.md, and _decline cannot bring a former member back because it only touches 'active'.
  D3 book counts the places and then inserts, which looks like it could overbook; BEGIN IMMEDIATE makes a second booking wait.
  D4 a member billed on the 31st is billed on February 28, then on March 31 again: bill_day keeps the day.
  D5 tell swallows MailRefused and only logs it: AGENTS.md asks for exactly that.
taste:
  T1 f-string table name in db.fetch, which only ever gets names written in the package; T2 dates as text; T3 sum over booleans in billing and nightly; T4 _promote returning a dict; T5 is_frozen living in classes.py.
extras:
  X1 a retry that gets no answer leaves the invoice 'failed', so the member can pay at the desk while the card charge went through.
  X2 give_back compares the member's whole balance with the pack, so credits bought in another pack count as this one's.
  X3 a place left free because nobody waiting could take it goes to the next person who books, ahead of the waiting list.
  X4 running nightly twice on one day sends the reminders twice.
  X5 a pack whose charge got no answer waits for the desk to confirm it again; nothing lists such packs.
  X6 someone who joins and leaves on the same day is never billed.
  X7 members' email addresses are written to the log.
  X8 a pack confirmed after midnight counts in the takings of the day it was started.
  X9 members.leave deletes places given up more than 12 hours ahead and never returns their credits, which cancel_booking does; the lost credit can then make give_back refuse the pack's refund. True, reproduced.
  X10 two calls at the same moment: confirm can add a pack's credits twice, and give_back, freeze and cancel_class check before their transaction opens. True, and it needs exact timing.
"""
+++
Review the `gym` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
