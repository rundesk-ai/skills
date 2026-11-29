"""Command line: python3 -m hours add|report."""

import argparse
import sys
from datetime import date

from hours import log, report


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hours")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="log time for a client")
    add.add_argument("client")
    add.add_argument("minutes", type=int)
    add.add_argument("--note", default="")
    add.add_argument("--day", type=date.fromisoformat, default=None, help="YYYY-MM-DD, default today")

    commands.add_parser("report", help="time per client")

    args = parser.parse_args(argv)
    path = log.log_path()
    if args.command == "add":
        try:
            entry = log.append_entry(path, args.day or date.today(), args.client, args.minutes, args.note)
        except ValueError as err:
            parser.error(str(err))
        print(f"logged entry {entry.id}: {entry.minutes} min for {entry.client}")
    elif args.command == "report":
        sys.stdout.write(report.render(log.read_entries(path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
