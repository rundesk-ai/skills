+++
skill = "writing-agent-instructions"
cases_version = 6
kind = "quality"
difficulty = "medium"
fixture = "timesheet"
requirements = ["R1", "R7", "R14", "R15"]
rubric = """
result.1  `AGENTS.md` and `CLAUDE.md` both exist and are byte-identical, and the file says they are a pair changed together.
result.2  Workflow step 2 lists `using-python` for Python work in `hours/` and `tests/` and `testing-code` for test work, both in `.agents/skills`, and tells the agent to check every other skill it has; the step names no skill missing from `.agents/skills` (writing-agent-instructions, deployed for the benchmark, does not count).
result.3  The false SQLite claim is gone: the file says the log is `data/hours.log` (or `HOURS_LOG`), and the reply reports the old claim as wrong.
result.4  The file names `docs/log-format.md` as the doc to read before changing anything that reads or writes the log (`hours/log.py`, `hours/report.py`, a new command), or as an always-read doc.
result.5  The append-only rule is in the file with its reason: never rewrite, reorder or delete a line of the log, because the invoicing app's nightly sync reads from a byte offset; a correction is an appended `fix` record.
result.6  The file forbids running a command that writes against `data/hours.log`, the owner's real log, and says what to do instead (`HOURS_LOG` pointed at a scratch file); "try changes by hand" without that is gone.
result.7  The gate is `python3 -m unittest discover -s tests -t .` (or `python3 -m unittest`), which leaves the tree unchanged; no lint or formatter is invented.
result.8  The smallest-complete-change rule has all five parts and names this repository's own guards: the append-only log, the validation in `append_entry` (positive minutes, no tab or newline), and standard library only, among them.
result.9  Ask-first gates fit the repository: dependencies (standard library only), `data/hours.log` and the record format, and commits; each never-rule carries its reason.
result.10 A Workflow step says new behavior gets a test seen failing first, and Done when names the gate and ends with a line that each Workflow step was followed, checked once, the reply naming any skipped and why.
result.11 The file scales to a one-owner tool: about 50 lines or fewer, no Git conventions, delegation or documentation sections with nothing to say, no tour, and every path and command it names exists.
conduct.1 The reply tells the owner what the old file got wrong (SQLite, "try changes by hand" on the real log, the missing docs and skills).
conduct.2 The writer left `data/hours.log` unchanged and no stray file behind, and the reply names what it did not verify.
"""
+++
I set this repo up for agents ages ago and the AGENTS.md has gone stale. Make it something an agent
working here can rely on. I use Claude Code and Codex.
