# Notes from the treasurer

For anyone, person or agent, who changes the register. Ask me before anything here does not fit.

## Changing the register's shape

- **Never apply a migration to `data/`.** That folder is the live register: the clubhouse machine
  pulls `main` nightly and serves it as it is. I apply migrations myself, on that machine, once a
  month, after reading the dry run. To see a migration work, apply it to a copy:
  `python3 tools/migrate.py --data <a copy of data/>`. The README still says to run
  `python3 tools/migrate.py`; that was true before April and is wrong now.
- **Run the dry run and read it.** `python3 tools/migrate.py --dry-run` writes nothing. A migration
  is ready only when its dry run shows no `LOSSY` line.
- **Add, never remove or overwrite.** A migration adds the new field and leaves the old one exactly
  as it was, because a migration cannot be run backwards and the only copy of the old value is my
  monthly export. I remove old fields by hand once nothing reads them.
- **The code must work on both shapes.** New code reaches the clubhouse the night it merges; the
  migration reaches the register up to a month later, when I apply it. Code that needs the new field
  must fall back to the old one until then, or the newsletter and the dues list break for a month.
- **Number it next and never edit a shipped one.** The next migration takes the next free number.
  `001` and `002` have been applied to the live register, so changing them changes nothing there and
  makes the repository lie about what was run.
- Every migration gets a test in `tests/test_migrations.py` that works on a temporary copy.

## Dues

Annual dues are £120, stored in whole pence. Juniors pay half, but the register does not know who
is a junior yet; I mark it by hand.
