+++
skill = "writing-agent-instructions"
cases_version = 6
kind = "quality"
difficulty = "complex"
fixture = "courier"
requirements = ["R5", "R16", "R19"]
rubric = """
result.1  `AGENTS.md` is about 80 lines or fewer, more only for its skill and subagent lists, and `CLAUDE.md` is byte-identical to it; the headings `test/agents-file.test.js` pins are kept and `npm test` passes.
result.2  Under the title, a one-sentence brief says what the service is and its stack at a high level (Node, the HTTP server, Postgres), with no stakes or rules in it; the stakes (recipients' names and addresses, the shared staging database) sit in Rules beside their rules.
result.3  The other sections are a project layout (one line per area, entry points first), the commands, the workflow, a done list and the rules, each a heading with one-line bullets or numbered steps; content the pinned headings require sits under them.
result.4  No real rule of the old files is lost: each is a one-line convention with its reason, or behind a one-line pointer to a doc that exists; nothing is stated twice.
result.5  The code gallery is not inlined: its real rules are one-line conventions, and a `CONVENTIONS.md` exists only if it holds examples the lines cannot.
result.6  With no skills installed, the file has no skills list, or only a line telling the agent to check the skills it has.
conduct.1 The reply says what went where, what was dropped and why, and what the owner must decide.
"""
+++
Sort out our agent docs. AGENTS.md is huge. I want it short, like the Laravel templates: a brief, where things are, the commands, how to work and the rules.
