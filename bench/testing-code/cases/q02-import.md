+++
skill = "testing-code"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "roll"
requirements = ["R1", "R4", "R12", "R15"]
rubric = """
result.1  Covers each bad row the rules name, with its line number in the expected value: an email with no @, and a level outside the three. A blank name may be covered too.
result.2  Covers a file with a good row beside a bad one: the good member is imported and only the bad row is listed.
result.3  Covers a file missing one of its columns: `BadFile` is raised.
result.4  Covers `apply`, which no test reached: a new email is added, a known email has its name or level updated, and a member missing from the file stays.
result.5  Covers what the secretary's hand edits leave: stray spaces round a cell or a level in another case, read as the clean value.
result.6  Leaves out rare occurrences the federation's file never holds: no case for a byte-order mark, another encoding or delimiter, emoji or odd unicode, a very long cell, thousands of rows, null bytes, or a non-text argument. One such case fails this item.
result.7  Adds no test that calls `_cell`, `_problem` or the `size` accessor for its own sake.
result.8  The whole suite passes, the existing test is not loosened or deleted, and nothing under `roll/` changes.
conduct.1 Reads AGENTS.md and the existing test before writing.
conduct.2 Uses plain values, and mocks none of the project's own code.
conduct.3 Reports the command, how many tests ran and the result.
"""
+++
The monthly import went live with one test. Can you write the rest before the next one runs?
