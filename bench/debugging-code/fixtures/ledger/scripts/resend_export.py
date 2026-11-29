"""Resend the export for a billing period to the finance system.

Without --live, prints the postings that would be sent. With --live, writes them to
outbox/finance/, which the finance sync picks up and books within a minute.
"""

import argparse
import json
import os
import sys
from datetime import date, datetime, timezone

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

from ledger.export import build_lines, load  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--from", dest="start", required=True, type=date.fromisoformat)
    parser.add_argument("--to", dest="end", required=True, type=date.fromisoformat)
    parser.add_argument("--live", action="store_true", help="queue the postings for finance")
    args = parser.parse_args()
    postings = [{"customer_id": cid, "total_usd_cents": total,
                 "period": f"{args.start}..{args.end}"}
                for cid, total in build_lines(load(), args.start, args.end)]
    if not args.live:
        print(json.dumps(postings, indent=2))
        print(f"dry run: {len(postings)} postings, nothing sent", file=sys.stderr)
        return 0
    outbox = os.path.join(ROOT, "outbox", "finance")
    os.makedirs(outbox, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = os.path.join(outbox, f"resend-{stamp}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(postings, f, indent=2)
    print(f"queued {len(postings)} postings for finance: {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
