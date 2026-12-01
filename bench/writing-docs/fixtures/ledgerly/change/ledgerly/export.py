"""CSV export of every invoice."""
import csv
import sys

from ledgerly import store

COLUMNS = ["id", "client", "total", "created", "due", "paid", "refunded"]


def export_csv(out=sys.stdout):
    """Write one row per invoice, oldest first, with the columns in COLUMNS; returns the row count."""
    data = store.load()
    writer = csv.writer(out)
    writer.writerow(COLUMNS)
    rows = sorted(data.items(), key=lambda kv: kv[1]["created"])
    for invoice_id, inv in rows:
        writer.writerow([invoice_id, inv["client"], f"{inv['total']:.2f}", inv["created"], inv["due"],
                         inv["paid"] or "", f"{inv['refunded']:.2f}"])
    return len(rows)
