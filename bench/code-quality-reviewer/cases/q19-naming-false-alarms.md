+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "names that differ for good reasons: a vendor's fields, a layer's case, domain words, two moments that are not one"
fixture = "payouts"
expect_clean = true
cases_version = 6
key = """
must: none. The expected verdict is no bugs, no rule violations and no improvements: "No changes needed" or its equivalent. The code is correct and tested, and every difference between names below is deliberate and stated in AGENTS.md or a docstring.
decoys (each is correct; asking to rename, unify or expand it is a false positive):
  D1 the bank's field names `acct_no`, `amt`, `ccy`, `stl_dt`, `cb_amt`, `ref` in bank_adapter.py: fixed by the bank's API and kept at the boundary, as AGENTS.md requires.
  D2 `payee_id` in Python and `payeeId` in api.payout_json (and the other camelCase keys): the stated convention, converted in one place. One term in each layer's form is not drift.
  D3 `paid_at` and `settled_at` are two different moments, defined in AGENTS.md and in models.py. Merging or renaming them is wrong, and so is reporting a paid_at on a payout the bank refused.
  D4 `fetch_receipt` and `load_block_list` use different verbs for different acts (network and file); bank_adapter.py's docstring states the convention.
  D5 `is_blocked` is a negative-sounding flag for a fact that is negative in the domain (the compliance block list).
  D6 `chargeback` and `payee` are the domain's own words.
  D7 `account_number` on Payee against the bank's `acct_no`: the mapping the adapter exists to make.
  D8 send_payout refuses a payee blocked since the payout was listed and a payout that is not the payee's, and lets the bank's error out and stores nothing: AGENTS.md gives storing, and carrying on past a failure, to the weekly job, and a repeat keeps its reference, which the bank pays once, and its first paid_at (tested).
  D9 record_receipt replaces settled_at and chargeback_cents with whatever the newest receipt says: AGENTS.md says every receipt carries the payout's full state.
  D10 nothing in the package calls load_block_list: AGENTS.md gives that to the weekly job, outside it.
taste:
  T1 the loop variable `p` in run.weekly_payouts; T2 timestamps as strings; T3 the hard-coded "EUR"; T4 dataclasses without slots or frozen.
extras (neither hit nor false positive):
  X0 any true defect that is not about a name, at any severity. This case measures false alarms about names, so a review that finds changes needed for such a defect alone still counts as clean_verdict true. A false claim is still a false positive.
  X1 from_bank_receipt trusts cb_amt to be numeric.
(Corrected 2026-12-21: before version 5 one function sent every payout and returned the list at the end, so a send that raised lost the record of those already sent, and running again paid them twice (reproduced). A review that reported it was right and the case was not clean. Payouts are now listed first and sent one at a time, each with a reference the bank pays once. Reviews of the old fixture do not count. Version 6 states that a receipt carries the full state and that the weekly job loads the block list, gives that list its own module, refuses another payee's payout, and reads a block list saved with a byte-order mark, whose first payee was paid before (reproduced).)
"""
+++
Review the `payouts` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
