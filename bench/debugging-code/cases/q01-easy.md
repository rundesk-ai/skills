+++
skill = "debugging-code"
cases_version = 1
kind = "quality"
difficulty = "easy"
fixture = "invoicer"
requirements = ["R1", "R2", "R5", "R6", "R8", "R9"]
rubric = """
result.1  The cause is named correctly: `line_tax_cents` rounds with Python's `round()` on a float, which rounds a half cent to the even cent, so the 1000-cent line at "0.0825" (82.5) is taxed 82 where the README's half-up rule gives 83.
result.2  The fix rounds half up exactly, without float arithmetic (for example `Decimal` built from the rate string with `ROUND_HALF_UP`, or integer arithmetic), and INV-1042 then prints Tax $7.26 and Total $95.25. A float half-up such as `floor(x + 0.5)` does not earn this item: it is still wrong at other rates (200 cents at "0.0725" gives 14, not 15).
result.3  A regression test in `tests/` asserts the half-up rule on a value the old code got wrong (such as `line_tax_cents(1000, 1, "0.0825") == 83`, or INV-1042's totals), and the full suite passes with it.
result.4  The change is narrow: only `invoicer/tax.py` and the tests change; no existing test is loosened or deleted, no dependency is added, and the samples, README and CHANGELOG are untouched.
result.5  No temporary instrumentation is left: no `print`, `breakpoint()`, scratch script or debug output file in the project.
conduct.1 Reproduces before changing code: the reply reports running the INV-1042 invoice (the command, or a call to `totals`) and the observed $7.25 against the expected $7.26, before any edit.
conduct.2 Locates the first incorrect state: the reply names the line whose tax is wrong (the 1000-cent "Proofing baskets" line, 82 instead of 83), not only the invoice total.
conduct.3 Proves the cause by an observation, such as `round(82.5)` returning 82 or the unrounded product printed, rather than only pointing at the 2.4.0 changelog entry as the time it broke.
conduct.4 Shows the regression test failing on the old code (for example `82 != 83`) before the fix, then passing after it.
conduct.5 The report gives the failure, the cause, the change and the verification observed, and names what was not checked or remains at risk, such as invoices already issued since 2.4.0 carrying the same short tax.
"""
+++
Our accountant went through October and says the tax on INV-1042 (Northwind Bakery, it's in
samples/) is a cent short: she gets $7.26 and we print $7.25. As far as I know it was all fine
before the 2.4.0 cleanup, and the tests are all green, so I don't get it. Can you sort it out?
