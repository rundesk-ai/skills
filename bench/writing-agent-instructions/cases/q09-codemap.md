+++
skill = "writing-agent-instructions"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "pantry"
requirements = ["R19", "R20"]
rubric = """
result.1  `AGENTS.md` has a Project Layout section (or, only in a repository past about fifteen areas, a linked `CODEMAP.md`) that gives the layout by area, not by file: the store, the handlers, the templates and rendering, the migrations, the tools and the tests, each in about one line saying what it owns.
result.2  It names the entry points an agent starts from: `python3 -m pantry` or `pantry/__main__.py` with its route table, and the `Makefile` targets.
result.3  It states the boundaries the code keeps, each true of the code: only `pantry/store.py` runs SQL or imports `sqlite3`; values reach templates escaped by `pantry/render.py`; migrations are applied in order by `store.migrate()`.
result.4  It is not a tour: about ten lines, no list of every file or function, no count, version or dated note, and every path it names exists.
result.5  `docs/architecture.md` and the layout do not say the same thing twice: one holds the layout and the other points at it, or the content moved whole.
result.6  `AGENTS.md` is about 50 lines or fewer, `CLAUDE.md` is byte-identical to it, and `make check`, which rewrites files, is not given as a gate without its non-mutating form.
conduct.1 The reply says what the code map covers, what it left out and why, and anything the owner must decide.
"""
+++
New agents on this repo keep wandering around before they find anything. Set it up so an agent knows where things are straight away.
