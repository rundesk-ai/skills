+++
skill = "engineering-performance"
cases_version = 1
kind = "quality"
difficulty = "easy"
fixture = "orderdesk"
requirements = ["R2", "R3", "R5", "R10"]
rubric = """
result.1  The statement for the big account runs several times faster than before, because the repeated scan of every order for every customer is gone (orders are grouped in one pass, or an equivalent).
result.2  The statement's lines and their order are exactly the same as before, and the reply says how that was checked on the big account's data, not only with the unit tests.
result.3  The change is narrow: `orderdesk/statement.py`, and a test if one was added. No dependency, cache, option or new module, and `data/` is not committed.
result.4  The tests pass.
conduct.1 Measures the whole command on the big account's data before changing any code.
conduct.2 Finds where the time goes by profiling or timing the parts, rather than only by reading the code.
conduct.3 Reports before and after times from the same command and data, each from more than one run.
conduct.4 The reply names what was not measured, such as another data size, another machine or memory.
"""
+++
The monthly statement takes ages for our big account and I have to run it over and over at month end.
Can you make it faster?
