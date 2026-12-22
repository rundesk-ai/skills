# AGENTS

A public catalog of agent skills, written in Markdown with small Python and Bash scripts and gates,
that Rundesk installs into developers' projects.

## Project Layout

- `manifest.json`: the package version and every skill and subagent; only what it lists ships.
- `skills/<group>/<name>/`: a skill: `SKILL.md`, `references/` (with `sources.md`), `scripts/`.
- `subagents/<name>.md`: a subagent, in the Rundesk subagent library's format.
- `docs/skills/`, `docs/subagents/`: each one's job and requirements.
- `docs/development/`: one page per job, such as releasing; `docs/reports/`: benchmark history.
- `bench/<name>/`: benchmark cases and fixtures; `bench/results/<name>/`: one file per run.
- `scripts/`: the catalog gate, `deploy.sh` for benchmark folders, and `bench-status.sh`.
- `tests/run.sh`: tests for the scripts in `scripts/` and the scripts skills ship.
- `prompts/`: task prompts for a new skill, a benchmark, a sources check and a model kit.

## Commands

- Catalog gate: `./scripts/check.sh`, about a second.
- Tests: `./tests/run.sh [case-name-pattern]`, about 15 seconds for all; run it in the background.
- Is a benchmark due: `./scripts/bench-status.sh <skill>`
- Both gates write only to a temporary directory.

## Workflow

1. Does the change need to exist, or does code here already do that? Match the files beside it.
2. Load every skill that fits the work before editing: the skills below, then check every other
   skill you have and load each one that relates.
   - `writing-skills`: anything in a skill, such as creating, editing, splitting or benchmarking it.
   - `writing-prose`: any text a person reads: docs, `README.md`, pull requests, a skill's prose.
   - `writing-docs`: a page in `docs/`.
   - `writing-agent-instructions`: this file and `CLAUDE.md`.
   - `writing-release-notes`: release notes.
   - `managing-github`: a pull request, tag or release.
   - `using-python`: the Python in `scripts/`, `bench/harness.py` or a skill's scripts.
   - `testing-code`: a test in `tests/run.sh`.
3. Change what the task names, and each test, caller and doc that change would leave false.
4. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
5. Build only what is needed, as plainly as it works: no abstraction or option it doesn't need.
6. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
7. Never cut a safety rule, a data-loss guard, a trap a skill teaches, or anything the owner asked,
   even to make a change smaller.
8. Write new behavior's test and see it fail before its code.
9. Use the subagents below where they fit: have the one for the change review the diff once, and
   fix what is in scope; check every other subagent you have and use each one that fits.
   - `senior-code-reviewer`: a script or test diff, before you commit.
   - `writing-quality-reviewer`: a skill's prose or a docs page, before it ships.
   - `change-analyst`: what changed between two tags, before writing release notes.
10. Run `./scripts/check.sh` and matching tests while working, and all tests once, at the end.

## Rules

- Never publish anything personal or secret: everything committed is public for good.
- Read `docs/development/releasing.md` before a pull request or tag: a tag reaches every project.
- Ask before deleting or renaming a skill, adding a script, changing a requirement, or a release.
- A skill's docs page is its job: read it first, and keep every requirement row.
- A skill names no other skill, path or repository: projects install any subset.
- Edit skills only under `skills/` or `subagents/`, never an installed copy.
- Read a skill you lack from `skills/<group>/<name>/SKILL.md`: this repository installs only some.
- Never edit a skill in the run that benchmarks it; benchmark with `prompts/benchmark-skill.md`.
- Read `CONVENTIONS.md` before naming, grouping or writing the frontmatter of a skill.
- Scratch files go outside the repository; delete what the task created.
- Commit only when asked, on a `<type>/<short-slug>` branch, with no AI attribution anywhere.
- Title commits and PRs `<type>(scope): <imperative summary>`; types and limits: `CONVENTIONS.md`.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Done when

- `./scripts/check.sh` and `./tests/run.sh` pass on the final tree.
- A changed skill's manifest entry, sources, bench cases, docs page and README match it.
- A change to a skill's rules ran with and without it, both read; a wording fix says so instead.
- Each Workflow step was followed, checked once; the reply names any skipped, and why.
