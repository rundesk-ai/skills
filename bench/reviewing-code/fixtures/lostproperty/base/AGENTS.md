# AGENTS

`lostproperty` runs a railway station's lost property desk, about thirty claims a day. A traveler
files a claim at the desk or by phone, and staff delete it when the item is handed over, because the
station keeps no personal data it no longer needs. Python 3.9+, standard library only. The server
runs requests on several threads, each with its own connection to one SQLite file. It checks the
types in a request before it calls `lostproperty`: ids are positive integers below 2**53
and the rest is text.

## Rules

- **Only staff and the traveler who filed it see a claim.** It holds a name and a phone number.
- **`LINK_KEY` is secret** and never logged. Links are signed with it.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
