# AGENTS

`boards` keeps shared task lists for small teams, usually three to ten people on a board. Python
3.9+, standard library only. The server runs requests on several threads, each with its own
connection to one SQLite file, and refuses a body that is not a JSON object before it reaches
`boards`.

## Rules

- **Only a board's members see or change its tasks.** Anyone else gets 404, as if the task did not
  exist.
- **Invalid input is answered with 400** and a message the app can show.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
