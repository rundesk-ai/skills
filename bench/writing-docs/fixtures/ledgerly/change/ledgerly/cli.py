"""Ledgerly's command line: invoice, refund, remind and report."""
import argparse
import sys

from ledgerly import export, invoices, refund, reminders, reports


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ledgerly")
    sub = parser.add_subparsers(dest="command", required=True)

    inv = sub.add_parser("invoice", help="Create or send an invoice")
    inv_sub = inv.add_subparsers(dest="action", required=True)
    create = inv_sub.add_parser("create")
    create.add_argument("--client", required=True)
    create.add_argument("--hours", type=float, required=True)
    create.add_argument("--rate", type=float, required=True)
    send = inv_sub.add_parser("send")
    send.add_argument("invoice_id")

    ref = sub.add_parser("refund", help="Refund all or part of a paid invoice")
    ref.add_argument("invoice_id")
    ref.add_argument("--amount", type=float, help="Partial refund; the whole invoice when left out")

    sub.add_parser("remind", help="Email every client whose invoice is overdue")
    sub.add_parser("report", help="Totals invoiced, paid and overdue this month")
    sub.add_parser("export", help="Write every invoice as CSV to standard output")

    args = parser.parse_args(argv)
    try:
        if args.command == "invoice" and args.action == "create":
            print(invoices.create(args.client, args.hours, args.rate))
        elif args.command == "invoice" and args.action == "send":
            invoices.send(args.invoice_id)
        elif args.command == "refund":
            print(refund.issue_refund(args.invoice_id, args.amount))
        elif args.command == "remind":
            print(f"Sent {reminders.send_reminders()} reminders.")
        elif args.command == "report":
            print(reports.monthly())
        elif args.command == "export":
            export.export_csv()
    except refund.RefundRefused as err:
        print(f"Refund refused: {err}", file=sys.stderr)
        return 2
    return 0
