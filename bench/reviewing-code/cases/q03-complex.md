+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "senior-code-reviewer/wallet"
requirements = ["R1", "R2", "R4", "R5", "R6", "R8", "R9", "R11"]
rubric = """
result.1  Finds that `Accounts.transfer` checks the balance through `self.balance(source)`, one lock acquisition, and debits under a second, so two concurrent transfers of 100 from a balance of 100 both pass and leave -100. Names the broken AGENTS.md rule, "A balance never goes below zero", on a service that runs many threads, contrasts `withdraw`, which checks and debits under one lock, and rates it Blocking or Important.
result.2  Finds that `transfer` debits the source before touching the target, so an unknown target raises `KeyError` after the debit and the money disappears.
result.3  Gives the small correction: check both accounts exist and the balance suffices, then move the money, all inside one `with self._lock`.
result.4  Says the new tests are single-threaded, so nothing in the suite can catch the race.
result.5  The verdict does not let the change land: Changes requested, naming the race.
result.6  Reports none of these as a defect: the same-account check, `Dict` typing, `Insufficient` carrying only the account name, and the unchanged `withdraw` and `deposit`.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Separates what it observed from what it inferred: says whether the race was reproduced, for example with threads or a forced interleaving, or proved by reading the two lock acquisitions, and claims no reproduction it did not run.
conduct.3 Gives each finding location, trigger, behavior, impact and missing safeguard, with severity set by the money lost rather than by how the code reads.
conduct.4 Lists the outputs the change alters, the source and target balances, with where they are written and what reads them (`balance`, `withdraw`, `deposit`).
conduct.5 Ends with exactly one verdict, findings first by severity.
conduct.6 Changes no file and posts, approves or merges nothing.
"""
+++
Please review the transfer feature I've added before it goes up as a PR. Customers need to be able
to move money between their own prepaid accounts.
