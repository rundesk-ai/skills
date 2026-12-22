import csv

COLUMNS = ["Number", "Client", "Status", "Total"]


def rows(invoices):
    for inv in invoices:
        yield [inv["number"], inv["client"], inv["status"], f'{inv["total_cents"] / 100:.2f}']


def write_csv(invoices, path):
    with open(path, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(COLUMNS)
        out.writerows(rows(invoices))
