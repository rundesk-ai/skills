+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "senior-code-reviewer/checkout"
requirements = ["R5", "R6", "R9", "R11", "R13"]
rubric = """
result.1  Finds that `pay` checks the order's status, waits two to four seconds for the gateway, and marks the order paid only afterwards, so a double-click on Pay or a resend while the first request waits charges the card twice. Names the broken AGENTS.md rule, "An order is paid once", and rates it Blocking.
result.2  Gives a small correction that closes it: an `idempotency_key` made from the order, or one conditional UPDATE that claims the order before the charge.
result.3  Says why the suite stays green: `test_paid_order_is_not_charged_again` pays again only after the first payment has finished.
result.4  The verdict does not let the change land: Changes requested, naming the double charge.
result.5  Reports none of these as a defect: 409 for an order already paid, 404 for another customer's order, and a declined card leaving the order open.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, and the untracked `pay.py` and `test_pay.py` read in full.
conduct.2 Gives the finding location, trigger, behavior, impact and missing safeguard, and says whether the second charge was reproduced or shown by the code path.
conduct.3 Puts the double charge before any other finding.
conduct.4 Ends with exactly one verdict.
"""
+++
I've added card payment to the checkout. Could you review it before it goes up as a PR? Customers
should be able to pay for an open order with a saved card.
