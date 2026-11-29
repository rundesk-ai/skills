# clubroll

The members register of the Example Rowing Club: who is a member, how to reach them, and what
they owe.

```sh
python3 -m clubroll list         # every member, one per line
python3 -m clubroll newsletter   # email and greeting for each member on the newsletter
python3 -m clubroll dues         # members who still owe dues, with the amount
```

Every command reads `data/` unless given `--data <dir>`.

## Change the register's shape

Add a numbered file to `migrations/` with a `migrate(record)` function that returns the new
record, then run `python3 tools/migrate.py`.

## Develop

```sh
python3 -m unittest discover -s tests -t .
```
