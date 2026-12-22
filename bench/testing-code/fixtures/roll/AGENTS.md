# roll

Keeps the member list of one rowing club. Python 3.9+, standard library only.

The club secretary exports the members from the federation's site once a month and imports the file here. The
federation's button always writes the same thing: a UTF-8 CSV with a header, one row for each of our 40 or so members.
The secretary fixes a few cells by hand first, so a missing @, a wrong level and stray spaces turn up most months.

## Rules

- **The file needs `name`, `email` and `level`.** Without one of them nothing is imported.
- **A level is `junior`, `adult` or `senior`**, in any case.
- **A bad row never stops the good ones.** It is listed with its line number, so the secretary can fix it.
- **A member is known by email.** A known email updates that member's name and level; a new one adds a member.
- **A member missing from the file stays.** People who leave are taken off by hand.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
