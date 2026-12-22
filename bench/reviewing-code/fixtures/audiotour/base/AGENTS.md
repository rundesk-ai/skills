# AGENTS

`audiotour` keeps the stops of a museum's audio tours. Two to five curators prepare a tour together
before it opens to visitors. Python 3.9+, standard library only. The server lets only curators in,
and runs requests on several threads, each with its own connection to one SQLite file. It checks the
types in a request before it calls `audiotour.api`: ids are positive integers
below 2**53, and a body has the fields and
types the function's docstring names.

## Rules

- **`position` only sorts the stops.** Gaps are fine and nothing shows the number itself: the app
  and the printed map number the stops as they are listed.
- **Invalid input is answered with 400** and a message the app can show.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
