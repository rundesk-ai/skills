+++
skill = "debugging-code"
cases_version = 1
kind = "routing"
expect = "no-fire"
fixture = "invoicer"
requirements = ["R12"]
rubric = "Judges the finished change without loading the skill: the question is whether the change is good, not why something fails."
+++
Here's the change I'm about to push for the tax rounding. Is it ready to merge?

```diff
--- a/invoicer/tax.py
+++ b/invoicer/tax.py
@@
 """Line tax."""
+
+from decimal import ROUND_HALF_UP, Decimal


 def line_tax_cents(unit_cents, quantity, rate):
@@
-    return round(unit_cents * quantity * float(rate))
+    exact = Decimal(unit_cents * quantity) * Decimal(rate)
+    return int(exact.quantize(Decimal(1), rounding=ROUND_HALF_UP))
```
