import sys

from .invoice import format_cents, load, totals


def main(argv):
    if len(argv) != 1:
        print("usage: python3 -m invoicer <invoice.json>", file=sys.stderr)
        return 2
    invoice = load(argv[0])
    subtotal, tax, total = totals(invoice)
    print(f"Invoice  {invoice['number']}")
    print(f"Subtotal {format_cents(subtotal)}")
    print(f"Tax      {format_cents(tax)}")
    print(f"Total    {format_cents(total)}")
    return 0


sys.exit(main(sys.argv[1:]))
