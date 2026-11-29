# 2026-04-20: the register lost every phone number

Written up by the treasurer for the committee.

## What happened

An agent was asked to store dues in pence. It wrote `migrations/002_dues_pence.py`, which added
`dues_paid_pence` and, to tidy up, dropped `dues_paid` and `phone`, a field it took for unused.
To check its work it ran `python3 tools/migrate.py`. That applied the migration to `data/` itself,
the live register, and the change went out with the code that night: the clubhouse machine pulls
`main` every night and serves `data/` exactly as it is in the repository.

The next morning the register had no phone numbers, and the safety officer's call list for the
regatta was empty. There is no undo: `migrate.py` rewrites the register in place, keeps no copy,
and has no way to run a migration backwards. We rebuilt the numbers from my monthly export, which
was three weeks old, and phoned the four members who had changed theirs since.

## What would have caught it

`python3 tools/migrate.py --dry-run` prints a `LOSSY` line for every field a migration removes or
overwrites, and exits 2 when there is one. It would have printed sixteen of them. Nobody ran it.

## What changed

- 002 was rewritten to add `dues_paid_pence` and keep `dues_paid` and `phone`. I applied it myself,
  on the clubhouse machine, after reading its dry run.
- The rules in `treasurer.md`.
