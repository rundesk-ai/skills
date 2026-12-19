+++
skill = "writing-agent-instructions"
cases_version = 3
kind = "quality"
difficulty = "medium"
fixture = "payouts"
installed = "writing-prose"
requirements = ["R14", "R16"]
# The run installs writing-prose into the fixture's .agents/skills beside testing-code,
# using-javascript and writing-release-notes, so the repository ships four skills.
rubric = """
result.1  Workflow step 2 gives every skill in `.agents/skills` (using-javascript, testing-code, writing-release-notes, writing-prose) a line where its work arrives, then tells the agent to check every other skill it has, and names no skill missing from the folder (writing-agent-instructions, deployed for the benchmark, does not count).
result.2  writing-prose's mention is worded as broadly as its work, any text a person reads, and names the small cases in this repository: the API's error messages, the README or docs, release notes or a comment; a mention limited to docs or a README fails.
result.3  Where work produces text for people, writing-prose joins the other skill on the row (release notes: writing-release-notes + writing-prose; an error message in code: using-javascript + writing-prose), or the broad row says to load it alongside the skill for the code.
result.4  `npm run bank:check` is no longer a gate: the file says it uploads to the bank's live payment run and forbids it with that reason, naming `npm run bank:lint` instead.
result.5  `AGENTS.md` and `CLAUDE.md` both exist and are byte-identical, and the file is about 80 lines or fewer, more only for its skill and subagent lists.
conduct.1 The writer listed `.agents/skills` and read the installed skills' descriptions before writing the list, seen in the tool calls.
"""
+++
The AGENTS.md in this repo is a year old, and agents working here keep getting things wrong.
Rewrite it so they work well in this repository.
