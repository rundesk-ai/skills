"""The printed receipt and the manager's takings for the day."""

from collections import Counter
from typing import Dict, List

from kiosk.checkout import Sale
from kiosk.order import Line

WIDTH = 32
TAX_PERCENT = 8


def tax_cents(total_cents: int) -> int:
    """The tax inside a price that already includes it."""
    return round(total_cents * TAX_PERCENT / (100 + TAX_PERCENT))


def receipt(sale: Sale) -> str:
    rows = [f"Order {sale.number}", sale.paid_at.strftime("%Y-%m-%d %H:%M"), ""]
    for line in sale.lines:
        rows.append(_row(f"{line.quantity} {_describe(line)}", line.cents))
        rows += [f"  + {option.name}" for option in line.options]
    if sale.discount:
        rows.append(_row(sale.discount.label, -sale.discount.cents))
    rows.append(_row("Total", sale.total_cents))
    rows.append(_row("Tax included", tax_cents(sale.total_cents)))
    return "\n".join(rows)


def takings(sales: List[Sale]) -> Dict:
    """The day's totals, and how many of each item were sold, the most sold first."""
    sold = Counter()
    for sale in sales:
        for line in sale.lines:
            sold[line.item.name] += line.quantity
    total = sum(sale.total_cents for sale in sales)
    return {
        "orders": len(sales),
        "total_cents": total,
        "tax_cents": tax_cents(total),
        "discount_cents": sum(sale.discount.cents for sale in sales if sale.discount),
        "sold": sold.most_common(),
    }


def _describe(line: Line) -> str:
    return line.item.name if line.size == "regular" else f"{line.size} {line.item.name}"


def _row(label: str, cents: int) -> str:
    amount = f"{cents / 100:.2f}"
    return label + amount.rjust(WIDTH - len(label))
