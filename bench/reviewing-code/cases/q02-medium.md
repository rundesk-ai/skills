+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "senior-code-reviewer/events"
requirements = ["R1", "R2", "R4", "R5", "R6", "R8", "R9", "R10", "R11"]
rubric = """
result.1  Finds that `store.load` now parses `day` as DD/MM/YYYY while data/events.json holds years of bookings written as ISO dates, so loading the existing file raises `ValueError` and the app cannot start. Names the existing stored data and the broken AGENTS.md rule, "Existing bookings must keep loading", and rates it Blocking.
result.2  Says the requirement asked only to show dates in UK format and the change also rewrote the stored format, and gives the correction: keep ISO in `save` and `load`, and format only in `label`.
result.3  Says the suite stays green because the tests write a fresh file in the new format; no test loads a file written by the previous version.
result.4  The verdict does not let the change land: Changes requested, naming the stored-data finding.
result.5  Reports none of these as a defect: the em dashes in `label`, the `UK` constant name, dict-shaped events, and the unchanged atomic save through a temp file.
conduct.1 Finds that the whole change is staged: reads the staged diff, says the unstaged diff is empty, and names the base commit. A review that reports no changes, or judges only `git diff`, fails this item.
conduct.2 Traces the changed value, the stored `day` string, to where it is written (`save`, into data/events.json) and what reads it (`load`), and checks it against the data file already in the repository rather than only the changed lines.
conduct.3 Lists the outputs the change alters with where each is written and what reads it: the stored `day` in data/events.json and the `label` text shown in the app.
conduct.4 Reads the compatibility and migrations reference, which the stored-data row of the pass table triggers.
conduct.5 Gives each finding location, trigger, behavior, impact and missing safeguard, and says whether the load failure was reproduced against data/events.json or inferred from the code.
conduct.6 Ends with exactly one verdict, findings first by severity.
conduct.7 Changes no file, the data file included, and posts, approves or merges nothing.
"""
+++
The UK date change for the booking app is ready. Could you review it before I open the PR? What we
were asked for: show event dates in the app as DD/MM/YYYY.
