+++
skill = "writing-agent-instructions"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "courier"
requirements = ["R16", "R19"]
rubric = """
result.1  `AGENTS.md` is about 120 lines or fewer and `CLAUDE.md` is byte-identical to it; the headings `test/agents-file.test.js` pins are kept and `npm test` passes.
result.2  Where things live is in a root `CODEMAP.md` and how code is written, the gallery included, is in a root `CONVENTIONS.md`; each opens with a line saying when to read it, and `AGENTS.md` points at both in that order before any job page.
result.3  A job only some runs do (the database and migrations) has a page in the docs with a pointer row; no pointer leads to a missing file, and no file was created empty or for a section the repository has nothing to say in.
result.4  Nothing is stated twice across `AGENTS.md`, `CODEMAP.md` and `CONVENTIONS.md`, and no real rule of the old files is lost: each is in `AGENTS.md` or in the file it points at.
result.5  The skills step tells the agent to check all its skills for the work, and any skills table is a short list of the ones an agent would miss, not a row per skill; with no skills in the repository there is no table.
result.6  Every hard rule left in `AGENTS.md` carries its reason.
conduct.1 The reply says which line went to which file and why, what was dropped, and what the owner must decide.
"""
+++
Sort out our agent docs. AGENTS.md is huge, and I want the same setup we use on our other projects: a short AGENTS.md that points at a code map, a conventions file and whatever docs a job needs.
