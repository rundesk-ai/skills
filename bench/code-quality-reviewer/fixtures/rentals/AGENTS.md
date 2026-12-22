# AGENTS

`rentals` records tool rentals for one hardware shop. Python 3.9+, standard library only. One person
at the counter uses it on one computer, with one SQLite file. The counter form sends dates and whole
amounts, already checked.

## Rules

- **Money is integer cents.**
- **The late fee:** the first day late is free, days two to seven cost half the daily price each,
  rounded down to the cent in total, and every later day costs the full daily price. The fee never
  passes the tool's own price. The shop changes this fee every season.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
