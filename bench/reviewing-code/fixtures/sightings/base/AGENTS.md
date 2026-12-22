# AGENTS

`sightings` collects bird sightings for a county club: about forty members send them in, and three
moderators decide which ones enter the yearly report. Python 3.9+, standard library only. The server
runs requests on several threads, each with its own connection to one SQLite file. It checks the
types in a request before it calls `sightings.api`: ids are positive integers
below 2**53, and a body has the fields and
types the function's docstring names.

## Rules

- **Only moderators decide.** Any other member gets 403.
- **The report holds confirmed sightings only.**
- **Moderators may correct each other.** `reopen` puts a decided sighting back to pending.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
