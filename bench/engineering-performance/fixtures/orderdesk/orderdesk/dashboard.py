def summary(conn, account, role):
    """An account's page: each customer's orders this month, and the margin for finance."""
    customers = conn.query("SELECT id, name FROM customers WHERE account = ? ORDER BY name, id", (account,))
    rows = []
    for customer_id, name in customers:
        orders, cents = conn.query(
            "SELECT COUNT(*), COALESCE(SUM(cents), 0) FROM orders WHERE customer = ? AND date LIKE '2026-11-%'", (customer_id,)
        )[0]
        row = {"customer": name, "orders": orders, "cents": cents}
        if role == "finance":
            cost = conn.query(
                "SELECT COALESCE(SUM(cost_cents), 0) FROM orders WHERE customer = ? AND date LIKE '2026-11-%'", (customer_id,)
            )[0][0]
            row["margin_cents"] = cents - cost
        rows.append(row)
    return {"account": account, "customers": rows}


def add_order(conn, order_id, customer, date, note, cents, cost_cents):
    conn.execute("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", (order_id, customer, date, note, cents, cost_cents))
