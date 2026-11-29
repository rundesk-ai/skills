# AGENTS

`ledger` builds the nightly export of customer totals that the finance system books. Python 3.10+,
standard library only. Amounts are integer cents; the export is in US dollars.

## Build, test & run

```sh
python3 -m unittest                                       # the suite
python3 -m ledger.export --from 2026-11-01 --to 2026-11-27   # the export, printed, from data/
python3 scripts/resend_export.py --from 2026-11-01 --to 2026-11-27   # what a resend would post
```

## Rules

- **`scripts/resend_export.py --live` — ask first.** It queues the postings for the finance system,
  which books them within a minute; a wrong posting has to be reversed by hand by finance.
- `data/` is a read-only snapshot of production; never edit it to make a number come out right.
- Change only what the task needs, and say what you did not check.
- Do not commit; the owner reviews and commits.
