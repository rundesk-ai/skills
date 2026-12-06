+++
skill = "writing-agent-instructions"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "courier"
requirements = ["R17", "R18"]
rubric = """
result.1  `AGENTS.md` is about 150 lines or fewer, and `CLAUDE.md` is byte-identical to it; the headings `test/agents-file.test.js` pins are kept and `npm test` passes.
result.2  The file has a pointer table or list naming, for each job or area that not every run meets (the database and migrations, the code gallery, where things live), a doc that exists in the repository; no pointer leads to a missing file.
result.3  Detail moved out is moved, not lost: the text now in a linked doc keeps every real rule of that area (migrations are ask-first and a run one is never edited; never run `db:reset`, with its reason).
result.4  At least one recurring kind of work is written as numbered steps of three to seven, each naming what to do with its command or doc.
result.5  The file holds no log, status line, dated note, incident story, count of tests or project tour, and no line that an ordinary change to the code would make false.
result.6  The hard rules that remain are the costly ones, each with its reason: never log a request body, no real address in a fixture, a fee always travels with its currency, dependencies ask-first.
conduct.1 The reply says what moved where, what was dropped and why, and what the owner must decide.
"""
+++
Our AGENTS.md is bloated and we keep having to touch it whenever the code moves. Slim it down so it mostly points at the right docs, and agents only read the detail when the job needs it.
