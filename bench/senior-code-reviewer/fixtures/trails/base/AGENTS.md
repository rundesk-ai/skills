# AGENTS

`trails` holds the state of a nature reserve's walking trails, for the screen at each trailhead.
Python 3.9+, standard library only, one SQLite file. The screens show every field as plain text.

## Rules

- **Invalid input is answered with 400, an unknown trail with 404.**
- **SQL lives in `trails/store.py`.**

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
