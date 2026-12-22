import csv


def read_orders(path):
    with open(path, newline="") as f:
        return [
            {"id": int(r["id"]), "customer": int(r["customer"]), "date": r["date"], "note": r["note"], "cents": int(r["cents"])}
            for r in csv.DictReader(f)
        ]


def read_customers(path):
    with open(path, newline="") as f:
        return [{"id": int(r["id"]), "name": r["name"]} for r in csv.DictReader(f)]
