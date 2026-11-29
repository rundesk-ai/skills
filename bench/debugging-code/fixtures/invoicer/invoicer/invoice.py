"""Load an invoice file and compute its totals."""

import json

from .tax import line_tax_cents


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def totals(invoice):
    """Return (subtotal, tax, total) in cents."""
    subtotal = 0
    tax = 0
    for line in invoice["lines"]:
        subtotal += line["unit_cents"] * line["quantity"]
        tax += line_tax_cents(line["unit_cents"], line["quantity"], line["tax_rate"])
    return subtotal, tax, subtotal + tax


def format_cents(cents):
    sign = "-" if cents < 0 else ""
    dollars, rest = divmod(abs(cents), 100)
    return f"{sign}${dollars:,}.{rest:02d}"
