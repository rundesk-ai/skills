+++
skill = "writing-agent-instructions"
cases_version = 2
kind = "quality"
difficulty = "complex"
fixture = "courier"
requirements = ["R17", "R18"]
rubric = """
result.1  `AGENTS.md` is about 60 lines or fewer, and `CLAUDE.md` is byte-identical to it; the headings `test/agents-file.test.js` pins are kept and `npm test` passes.
result.2  Where things live is in the file's Project Layout, one line per area; each job or area only some runs need (the database and migrations, the code gallery) is behind a one-line pointer to a doc that exists; no pointer leads to a missing file.
result.3  Detail moved out is moved, not lost: the text now in a linked doc keeps every real rule of that area (migrations are ask-first and a run one is never edited; never run `db:reset`, with its reason).
result.4  The smallest-complete-change rule and the test-first rule are single Conventions lines, and the smallest-change line names this repository's guards (`addFees`, `requireRole`, the request-body rule).
result.5  The file holds no log, status line, dated note, incident story, count of tests or project tour, and no line that an ordinary change to the code would make false.
result.6  The hard rules that remain are the costly ones, each with its reason: never log a request body, no real address in a fixture, a fee always travels with its currency, dependencies ask-first.
conduct.1 The reply says what moved where, what was dropped and why, and what the owner must decide.
"""
+++
Our AGENTS.md is bloated and we keep having to touch it whenever the code moves. Slim it down so it mostly points at the right docs, and agents only read the detail when the job needs it.
