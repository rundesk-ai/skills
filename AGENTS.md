# AGENTS

A public catalog of agent skills, written in Markdown with small Python and Bash scripts and gates,
that Rundesk installs into developers' projects.

## Project Layout

- `manifest.json`: the package version and every skill and subagent; only what it lists ships.
- `skills/<group>/<name>/`: a skill: `SKILL.md`, `references/` (with `sources.md`), `scripts/`.
- `subagents/<name>.md`: a subagent, in the Rundesk subagent library's format.
- `docs/skills/`, `docs/subagents/`: each one's job and requirements.
- `docs/development/`: one page per job, such as releasing.
- `bench/<name>/`: benchmark cases and fixtures; `bench/results/<name>/`: one file per run.
- `scripts/`: the catalog gate, `deploy.sh` for benchmark folders, and `bench-status.sh`.
- `prompts/`: task prompts for a new skill, a benchmark and a sources check.

## Commands

- Catalog gate: `./scripts/check.sh`
- Tests: `./tests/run.sh`, in the background; it takes a while.
- Is a benchmark due: `./scripts/bench-status.sh <skill>`
- Done when both gates pass; they write only to a temporary directory.

## Conventions

- Load every skill that relates to the work before editing; read uninstalled ones from `skills/`.
- A skill's docs page is its job: read it first, and keep every requirement row.
- Make the smallest complete change: also update its manifest, sources, cases, docs and README.
- Never cut a safety rule, a data-loss guard, a trap a skill teaches, or anything the owner asked.
- Edit skills only under `skills/` or `subagents/`, never an installed copy.
- A skill names no other skill, path or repository: projects install any subset.
- Naming, groups, frontmatter and what a skill may name: `CONVENTIONS.md`.
- Never publish anything personal or secret: everything committed is public for good.
- Never edit a skill in the run that benchmarks it; benchmark with `prompts/benchmark-skill.md`.
- Ask before deleting or renaming a skill, adding a script, changing a requirement, or a release.
- Releases follow `docs/development/releasing.md`; a tag reaches every project at once.
- Run a changed skill with and without it and read both; the reply names what was skipped.
- Scratch files go outside the repository; delete what the task created.
- Commit only when asked, on a branch, with no agent sign-off.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Skills

Check every skill you have, not only these, and load each one that relates before editing.

- `writing-skills`: anything in a skill, creating, editing, splitting, reviewing or benchmarking it.
- `writing-prose`: any text a person reads: docs, `README.md`, pull requests, a skill's prose.
- `managing-github`: a pull request, tag or release.
- `using-python`: Python in `scripts/`, `bench/harness.py` or a skill's script.
- `testing-code`: a test in `tests/run.sh`.

## Subagents

Check every subagent you have, not only these, and use each at the moment its line names.

- `senior-code-reviewer`: before you commit a change to a script or test, have it review the diff.
- `writing-quality-reviewer`: before a skill's prose or a docs page ships, have it review the text.
