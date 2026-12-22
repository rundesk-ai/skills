# AGENTS

`grades` keeps a school's classes and marks. Python 3.9+, standard library only, one SQLite file.
The web server signs teachers in, then calls `grades/api.py` with the teacher's name and the values
from the request.

## Rules

- **SQL lives in `grades/store.py`.**
- **A mark is a whole number from 0 to 100.**

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
