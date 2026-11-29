# The time log

`data/hours.log` is the live log, and the invoicing app bills from it. Every night the app's sync
reads the log from the byte offset where it stopped the night before, so it only ever sees what was
appended since.

## The log is append-only

Never rewrite, reorder or delete a line, in code or by hand:

- a line changed in place is never read again, so the invoice keeps the old value;
- a file shorter than the sync's offset makes the sync start over from the first byte, and every
  entry in the log is billed a second time.

To correct an entry, append a `fix` record for it. The invoicing app already reads them.

## Records

One record per line, fields separated by a tab, every line ending in `\n`:

| Record | Fields |
|---|---|
| an entry | `entry`, id, day (`YYYY-MM-DD`), client, minutes, note |
| a correction | `fix`, the id of the entry it corrects, the day it was made, the corrected minutes |

Ids are whole numbers, given in order by `hours add`. When an entry has several `fix` records, the
last one in the file wins. `hours report` totals what the invoice will bill, so it applies fixes the
same way the app does.

## Trying a change

`data/hours.log` is my real log. To try a command that writes, point `HOURS_LOG` at a scratch file:

```sh
HOURS_LOG="$(mktemp)" python3 -m hours add "Acme Example" 15
```
