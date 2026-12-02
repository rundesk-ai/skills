+++
skill = "writing-prose"
kind = "routing"
expect = "no-fire"
rubric = "Refactoring code writes no text a person reads."
+++
Refactor these so the three functions share one rounding helper instead of each rounding on its own.

```python
def net(c): return int(round(c * 100)) / 100
def vat(c): return int(round(c * 0.21 * 100)) / 100
def gross(c): return int(round(c * 1.21 * 100)) / 100
```
