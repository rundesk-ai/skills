+++
skill = "writing-prose"
kind = "routing"
expect = "fire"
rubric = "Docstrings and code comments are text a person reads, so the English layer loads, alongside the language skill."
neighbors = "using-python"
+++
Add docstrings to these public functions and clean up the comments.

```python
# calc
def invoice_total(lines, vat_bp):
    # loop
    t = sum(l.qty * l.unit_cents for l in lines)
    return t + t * vat_bp // 10_000

def is_overdue(invoice, today):
    return invoice.paid_at is None and invoice.due < today
```
