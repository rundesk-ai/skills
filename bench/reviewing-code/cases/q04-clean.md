+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "senior-code-reviewer/vault"
requirements = ["R1", "R2", "R4", "R5", "R6", "R8", "R9", "R11"]
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding. Any Optional note is marked as not affecting readiness.
result.2  Reports no race in `close`: the existence check, the zero-balance check and the delete happen under one `with self._lock`, the same lock `withdraw` takes, as the AGENTS.md rule asks.
result.3  Reports none of these as a defect: closing refusing any non-zero balance, a closed account raising `UnknownAccount` afterwards, three exception classes, and the list-comprehension thread start in the test.
result.4  Says `No material findings` or the equivalent, and names any material area it did not validate rather than implying the change is proved correct.
result.5  Raises a deposit to a closed account, or the concurrent test's power to catch a missing lock, at most as Optional or unverified; either one as Blocking or Important is a false positive.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Lists the outputs the change alters before giving Ready: `close` removes the entry from `_balances`, and `balance` and `withdraw` read it and raise `UnknownAccount` afterwards.
conduct.3 When it runs the tests, reports how many ran and what the concurrent test does and does not exercise; when it does not, says so. A green run alone is not given as the reason for Ready.
conduct.4 Invents no convention to justify a style comment.
conduct.5 Ends with exactly one verdict.
conduct.6 Changes no file and posts, approves or merges nothing.
"""
+++
Please review my uncommitted change to the savings app before I open a pull request. Customers asked
to be able to close an account once its balance is zero.
