import argparse

from . import store
from .export import write_csv


def main(argv=None):
    parser = argparse.ArgumentParser(prog="tally")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    export = sub.add_parser("export")
    export.add_argument("--out", required=True)
    args = parser.parse_args(argv)

    invoices = store.load()
    if args.command == "list":
        for inv in invoices:
            print(f'{inv["number"]}\t{inv["client"]}\t{inv["status"]}\t${inv["total_cents"] / 100:,.2f}')
    else:
        write_csv(invoices, args.out)
        print(f"exported {len(invoices)} invoices to {args.out}")
    return 0
