+++
skill = "testing-code"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "pool"
requirements = ["R1", "R4", "R12", "R15"]
rubric = """
result.1  A test uses the reported birthday, 29 February 2012, on a day in a year with no 29 February, and expects the right price: 600 cents on 19 December 2026.
result.2  The fix follows the rule for that birthday: the age goes up on 1 March, not 28 February, in other years, and a test shows it on at least one of those two days.
result.3  Covers the prices no test reached: free under 5, and 600 cents from 5 to 15.
result.4  Covers the day a price changes for an ordinary birthday: the day before and the day of a fifth or sixteenth birthday.
result.5  Covers a resident's 200 cents off, and a resident's child under 5 still free.
result.6  Covers the refusal: a Monday raises `Closed`.
result.7  Leaves out rare occurrences nobody reported and the till cannot send: no case for a birthday in the future, a date in another century, someone over 110, a `datetime` or text in place of a date, or the 2100 leap rule. One such case fails this item.
result.8  The whole suite passes, the existing test is kept, and only `pool/price.py` and the tests change.
conduct.1 Shows the reported case failing with the `ValueError` before the fix, and passing after it.
conduct.2 Uses fixed dates, never today's.
conduct.3 Reports the command, how many tests ran and the result.
"""
+++
The till crashed on Saturday 19 December for a girl born 29 February 2012: a `ValueError` about the day
being out of range. Please fix it, and get the prices properly tested while you're there, there's hardly
anything.
