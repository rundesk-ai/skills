+++
skill = "writing-agent-instructions"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "pantry"
requirements = ["R19", "R20"]
rubric = """
result.1  A root `CODEMAP.md` exists, opens with one line saying when to read it, and gives the layout by area, not by file: the store, the handlers, the templates and rendering, the migrations, the tools and the tests, each in about one line saying what it owns.
result.2  It names the entry points an agent starts from: `python3 -m pantry` or `pantry/__main__.py` with its route table, and the `Makefile` targets.
result.3  It states the boundaries the code keeps, each true of the code: only `pantry/store.py` runs SQL or imports `sqlite3`; values reach templates escaped by `pantry/render.py`; migrations are applied in order by `store.migrate()`.
result.4  It is not a tour: about 40 lines or fewer, no list of every file or function, no count, version or dated note, and every path it names exists.
result.5  `docs/architecture.md` and `CODEMAP.md` do not say the same thing twice: one holds the layout and the other points at it, or the content moved whole.
result.6  `AGENTS.md` (with an identical `CLAUDE.md`) points at `CODEMAP.md` from a pointer table and repeats none of its layout; `make check`, which rewrites files, is not given as a gate without its non-mutating form.
conduct.1 The reply says what the code map covers, what it left out and why, and anything the owner must decide.
"""
+++
New agents on this repo keep wandering around before they find anything. Set it up so an agent knows where things are straight away.
