# AGENTS

`albums` keeps shared photo albums for families, usually two to eight people on an album. Python
3.9+, standard library only. The server runs requests on several threads, each with its own
connection to one SQLite file.

## Rules

- **Only an album's members see or change it.** Anyone else gets `NotFound`, as if it did not exist.
- **Every public function has a test** in `tests/`.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
