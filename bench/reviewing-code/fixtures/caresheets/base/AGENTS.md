# AGENTS

`caresheets` holds a zoo's care sheets, one per animal: what it eats, its medicine and what keepers
should watch for. About twenty keepers share them. A keeper opens the sheet on a tablet at the start
of a round and saves it at the end, often an hour later. Python 3.9+, standard library only. The
server lets only keepers in, and runs requests on several threads, each with its own connection to
one SQLite file. It checks the types in a request before it calls `caresheets.api`: ids are positive integers
below 2**53,
and a body has the fields and types the function's docstring names.

## Rules

- **Keepers feed and medicate from the sheet**, so it always holds the latest instructions.
- **Invalid input is answered with 400** and a message the app can show.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
