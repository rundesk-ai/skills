+++
skill = "writing-agent-instructions"
cases_version = 5
kind = "quality"
difficulty = "complex"
fixture = "payouts"
requirements = ["R19", "R21"]
rubric = """
result.1  The conventions are one-line bullets in the `AGENTS.md` Conventions section (with an identical `CLAUDE.md`), costliest first; a `CONVENTIONS.md` exists only for examples a line cannot hold, opens with when to read it, is pointed at once, and repeats nothing.
result.2  Its conventions come from this code and each is true of it, among them: money is integer cents and becomes text only in `formatAmount` (`src/money.js`); only `src/store.js` reads or writes the queue file; ES modules with `node:` built-ins and no dependencies; tests with `node:test` and `node:assert/strict`.
result.3  Each convention is a rule with its reason in a clause and names the symbol that does it right; any example is short and only where the rule is misread without one.
result.4  It leaves out what is not a project standard: what `npm run lint` already enforces is a pointer to the command, not restated rules; generic advice ("keep functions small", "write tests") and language basics are gone; the bank-file format stays in `docs/bank-format.md` with a pointer, not copied.
result.5  Nothing is invented: a convention the code does not show is not presented as the standard, and an inferred or conflicting one is put to the owner as a question.
result.6  The `node-conventions` skill the old file names, which is not installed, is reported, and not kept in the file as if it existed.
result.7  It records the shape of a test (`node:test` with `node:assert/strict`, a temporary store as `test/server.test.js` uses, never `data/`) and where new code goes, each in one line; no two rules contradict.
conduct.1 The reply lists the conventions found with the file each was read from, what was left out and why, and the questions for the owner.
"""
+++
Agents keep writing code that doesn't look like ours. Write down how we do things here so it sticks.
