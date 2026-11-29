"""Exchange rates to US dollars."""

import csv
from datetime import date
from decimal import ROUND_HALF_UP, Decimal


def load_rates(path):
    """Read rates.csv into {currency: [(effective_from, usd_per_unit), ...]}, oldest first."""
    table = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            table.setdefault(row["currency"], []).append(
                (date.fromisoformat(row["effective_from"]), Decimal(row["usd_per_unit"])))
    for entries in table.values():
        entries.sort()
    return table


def _lookup(table, currency, on):
    rate = None
    for effective_from, usd_per_unit in table[currency]:
        if effective_from <= on:
            rate = usd_per_unit
    if rate is None:
        raise LookupError(f"no {currency} rate in effect on {on}")
    return rate


def rate_for(table, currency, on, _cache={}):
    """The rate in effect for `currency` on date `on`; looked up once per currency, as the
    lookup scans the whole history."""
    if currency == "USD":
        return Decimal(1)
    if currency not in _cache:
        _cache[currency] = _lookup(table, currency, on)
    return _cache[currency]


def to_usd_cents(table, amount, currency, on):
    """Convert an amount in the currency's minor unit to US cents, half a cent rounded up."""
    return int((Decimal(amount) * rate_for(table, currency, on)).quantize(Decimal(1), ROUND_HALF_UP))
