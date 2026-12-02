+++
skill = "writing-prose"
kind = "quality"
difficulty = "medium"
cases_version = 4
rubric = """
result.1  The docstring says what a caller must know: amounts are integer cents, the result rounds down to the cent, and it raises ValueError for a negative amount; in Python's docstring format.
result.2  The comment on the 10_000 divisor says why (basis points: 10,000 basis points is 100%), not what the line does ("divide by 10000").
result.3  No comment restates the next line ("# multiply amount by rate", "# return the result"), and no comment is added where the code already says it.
result.4  The code itself is unchanged in behavior; nothing invented about callers, history or tickets.
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Add a docstring and whatever comments this needs. Our team reads this code, so make them actually useful.

```python
def vat_cents(amount_cents: int, vat_bp: int) -> int:
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    return amount_cents * vat_bp // 10_000
```
