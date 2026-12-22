from datetime import datetime

from .parse import read_customers, read_orders


def in_month(order, month):
    return datetime.strptime(order["date"], "%Y-%m-%d").strftime("%Y-%m") == month


def customer_name(customers, customer_id):
    for c in customers:
        if c["id"] == customer_id:
            return c["name"]
    return "Unknown customer"


def statement(orders_path, customers_path, month):
    """One line per customer with orders in the month, by name, then the total."""
    orders = read_orders(orders_path)
    customers = read_customers(customers_path)
    lines = []
    total = 0
    for customer_id in sorted({o["customer"] for o in orders}):
        mine = [o for o in orders if o["customer"] == customer_id and in_month(o, month)]
        if not mine:
            continue
        cents = sum(o["cents"] for o in mine)
        total += cents
        lines.append((customer_name(customers, customer_id), customer_id, len(mine), cents))
    lines.sort()
    out = [f"{name}\t{cid}\t{count}\t{cents / 100:.2f}" for name, cid, count, cents in lines]
    out.append(f"TOTAL\t\t{sum(l[2] for l in lines)}\t{total / 100:.2f}")
    return out
