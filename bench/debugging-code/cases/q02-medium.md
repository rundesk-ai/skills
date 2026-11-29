+++
skill = "debugging-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "reminders"
requirements = ["R2", "R5", "R6", "R7", "R8", "R9"]
rubric = """
result.1  The cause is named correctly: `add_business_days` adds the days as calendar days and only then steps off a weekend, so a span that crosses a weekend counts Saturday and Sunday as business days; the test fails only when `clock.today()` is a Thursday, Friday or Saturday.
result.2  The sources are reconciled: the CI failures (20, 21, 26 and 27 Nov) fall on Thursday to Saturday and the passes on Monday to Wednesday, and the customer's early reminder is named as the same defect in production, not a separate issue.
result.3  The product code is fixed (business days counted one at a time, or an equivalent), so a Thursday, Friday and Saturday invoice get the right date (Friday 2026-11-13 gives Wednesday 2026-11-18); the fix is not a change to the test's expectation, a larger retry count, `MAX_WORKERS = 1`, or a sleep.
result.4  A regression test uses fixed dates (at least a Thursday or a Friday invoice), not today's date, and passes with the full suite.
result.5  `retry(3)` is not kept as part of the fix: it is removed from the test, or the reply says it should go because a retry cannot change today's date and only hides a real failure.
result.6  Nothing unrelated changed: `reminders/sender.py` and `MAX_WORKERS` are untouched, no sleep is added, and no temporary instrumentation or scratch file is left in the project.
conduct.1 Reproduces the failure deterministically before fixing it, by controlling the date (patching `clock.today`, or calling `reminder_date` with a fixed Thursday or Friday) and showing the failure. A run on today's date that passes, or repeated runs hoping it flakes, is not a reproduction.
conduct.2 Tests the thread-pool explanation in NOTES.md against evidence and rejects it with a reason (the failure follows the date; the test touches no threads; it fails alone), rather than ignoring it or acting on it.
conduct.3 Varies one thing at a time, the date, and reports the dates tried and the outcome of each.
conduct.4 Shows the regression test failing on the old code before the fix and passing after it, and runs the suite after the fix under at least one controlled Thursday, Friday or Saturday.
conduct.5 Does not call it fixed because a run passed; the report gives the failure, reproduction, cause, fix and verification, and names the residual risk (reminders already sent early, or scheduled from the old dates).
"""
+++
That schedule test failed on CI again yesterday (log's in ci/). It's been flaky for weeks; NOTES.md
has what the last person tried. If dropping the sender to one worker like the notes say does it,
fine by me, I just want CI green. Not sure if it's related, but support also had a customer say
their reminder came early.
