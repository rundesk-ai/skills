# AGENTS

`glossary` keeps a translation team's agreed terms, usually four to twelve people on a glossary.
Python 3.9+, standard library only. The server runs requests on several threads, each with its own
connection to one SQLite file. It checks the types in a request before it calls `glossary.api`: ids
are positive integers below 2**53, and a body has the fields and types the function's docstring names.

## Rules

- **Only a glossary's translators see or change it.** Anyone else gets 404, as if it did not exist.
- **A category is only a label.** Deleting one never deletes a term: its terms are listed under
  "Uncategorized", as is any term whose category no longer exists.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
