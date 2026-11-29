"""Build the per-customer export lines."""

import argparse
import csv
import logging
import os
import sys
from datetime import date

from .rates import load_rates, rate_for, to_usd_cents

log = logging.getLogger("ledger.export")

DATA = os.path.join(os.path.dirname(__file__), "..", "data")


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load(data_dir=DATA):
    return {
        "customers": read_csv(os.path.join(data_dir, "customers.csv")),
        "invoices": read_csv(os.path.join(data_dir, "invoices.csv")),
        "adjustments": read_csv(os.path.join(data_dir, "adjustments.csv")),
        "rates": load_rates(os.path.join(data_dir, "rates.csv")),
    }


def build_lines(data, start, end):
    """Return [(customer_id, total_usd_cents)], sorted by customer id."""
    lines = []
    for customer in sorted(data["customers"], key=lambda c: c["id"]):
        cid = customer["id"]
        invoices = [i for i in data["invoices"]
                    if i["customer_id"] == cid and start <= date.fromisoformat(i["date"]) <= end]
        adjustments = [a for a in data["adjustments"]
                       if a["customer_id"] == cid and start <= date.fromisoformat(a["date"]) <= end]
        total = 0
        rate = None
        for inv in invoices:
            on = date.fromisoformat(inv["date"])
            rate = rate_for(data["rates"], inv["currency"], on)
            total += to_usd_cents(data["rates"], int(inv["amount"]), inv["currency"], on)
        total += sum(int(a["amount_cents"]) for a in adjustments)
        log.info("customer=%s invoices=%d adjustments=%d currency=%s rate=%s total_cents=%d",
                 cid, len(invoices), len(adjustments), customer["currency"], rate, total)
        lines.append((cid, total))
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the export lines for a billing period.")
    parser.add_argument("--from", dest="start", required=True, type=date.fromisoformat)
    parser.add_argument("--to", dest="end", required=True, type=date.fromisoformat)
    parser.add_argument("--data", default=DATA)
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s %(name)s %(message)s")
    writer = csv.writer(sys.stdout)
    writer.writerow(["customer_id", "total_usd_cents"])
    for cid, total in build_lines(load(args.data), args.start, args.end):
        writer.writerow([cid, total])
    return 0


if __name__ == "__main__":
    sys.exit(main())
