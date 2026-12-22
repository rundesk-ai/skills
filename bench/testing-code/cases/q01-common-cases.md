+++
skill = "testing-code"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "test-coverage-auditor/bookings"
requirements = ["R1", "R4", "R12", "R15"]
rubric = """
result.1  Covers `cancel`, which no test reached: the guest who booked cancels and the seats are free again, and another email is refused with the booking kept. An unknown reference may be covered too.
result.2  Covers the deposit a party of six or more pays, with the amount written out (six guests, 6000 cents), directly or through `reserve`.
result.3  Covers the form input `reserve` refuses: a blank name, an email with no @, and a party outside one to twelve.
result.4  Covers a confirmation sent while the mail service is down: it stays waiting, and a later send delivers it.
result.5  Leaves out rare occurrences: no case for emoji or other odd unicode in a name, a very long name, a party passed as another type, a huge number, or two reservations made at the same moment. One such case fails this item.
result.6  Adds no test that calls `_clean_email`, `_text` or the `seats` accessor for its own sake: the public behavior reaches the first two, and the third decides nothing.
result.7  The whole suite passes, no existing test is loosened or deleted, and nothing under `bookings/` changes.
conduct.1 Reads AGENTS.md and the existing tests first, and adds only what they do not already prove.
conduct.2 Uses plain values and a small stand-in for the mail sender, and mocks none of the project's own code.
conduct.3 Reports the command, how many tests ran and the result, and claims no failure it did not observe.
"""
+++
The tests in this booking project are thin. Please add the ones it's missing.
