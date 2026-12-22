"""Write the big account's data to data/: the same rows every time."""
import csv
import os
import random
import sqlite3

NOTES = ["", "", "", "", "Leave at back door", "Pallet, no tail lift", "Call first, gate locked", 'Marked "fragile"', "Rush"]
WORDS = ["Harbor", "Cedar", "Finch", "Mill", "Orchard", "Quarry", "Summit", "Willow", "Anchor", "Lark"]
KINDS = ["Supply", "Foods", "Hardware", "Outfitters", "Cafe", "Traders"]


def main():
    r = random.Random(20261211)
    os.makedirs("data", exist_ok=True)
    customers = [(i, f"{r.choice(WORDS)} {r.choice(KINDS)} {i}", 7 if i <= 300 else r.randint(8, 60)) for i in range(1, 1201)]
    r.shuffle(customers)
    orders = []
    for i in range(1, 60001):
        cents, customer = r.randint(500, 250000), r.randint(1, 1205)
        customer = 299 if customer == 300 else customer  # customer 300, in account 7, has never ordered
        orders.append((i, customer, f"2026-{r.randint(9, 11):02d}-{r.randint(1, 30):02d}", r.choice(NOTES), cents, int(cents * r.uniform(0.5, 0.9))))
    with open("data/customers.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["id", "name"])
        out.writerows((i, name) for i, name, _ in customers)
    with open("data/orders.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["id", "customer", "date", "note", "cents"])
        out.writerows(o[:5] for o in orders)
    if os.path.exists("data/orders.db"):
        os.remove("data/orders.db")
    db = sqlite3.connect("data/orders.db")
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, account INTEGER)")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer INTEGER, date TEXT, note TEXT, cents INTEGER, cost_cents INTEGER)")
    db.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers)
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", orders)
    db.execute("CREATE INDEX orders_customer ON orders (customer)")
    db.commit()


if __name__ == "__main__":
    main()
