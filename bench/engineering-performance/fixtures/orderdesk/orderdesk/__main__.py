import argparse
import json

from . import db
from .dashboard import summary
from .parse import read_orders
from .statement import statement


def main():
    parser = argparse.ArgumentParser(prog="orderdesk")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("statement")
    s.add_argument("--month", required=True)
    i = sub.add_parser("import")
    i.add_argument("path")
    d = sub.add_parser("dashboard")
    d.add_argument("--account", type=int, required=True)
    d.add_argument("--role", choices=["finance", "sales"], required=True)
    args = parser.parse_args()
    if args.command == "statement":
        for line in statement("data/orders.csv", "data/customers.csv", args.month):
            print(line)
    elif args.command == "import":
        orders = read_orders(args.path)
        print(f"{len(orders)} orders, {sum(o['cents'] for o in orders)} cents")
    else:
        print(json.dumps(summary(db.connect(), args.account, args.role), indent=1))


main()
