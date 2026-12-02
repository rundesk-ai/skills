+++
skill = "writing-prose"
kind = "routing"
expect = "no-fire"
rubric = "Finding why code fails and fixing it is debugging, not prose, though the answer explains what happened."
+++
The nightly export crashes with KeyError: 'currency' on some invoices. Find out why and fix it.

```python
def row(inv):
    return [inv['id'], inv['total'], inv['meta']['currency']]
```

Some old invoices were imported without a meta.currency field.
