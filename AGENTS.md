# AGENTS

A public catalog of skills for coding agents, built for developers who use the Rundesk app and CLI:
it installs the catalog into their projects as one package, so their agents load the skill that
fits each task. Every project updates when a release tag lands, so a change here reaches every
project at once, and everything committed is public for good.

## Project Layout

- `manifest.json`: what the installers read, the package version and every skill and subagent by
  path; only what it lists ships.
- `skills/<group>/<name>/`: a skill, a directory holding `SKILL.md`, with `references/` (its
  `sources.md` holds the evidence behind its rules), `scripts/` and `variants/`.
- `subagents/<name>.md`: a subagent, in the Rundesk subagent library's format.
- `docs/skills/`, `docs/subagents/`: each one's job and its requirements, linked to what enforces
  and proves them; `docs/development/` holds one page per job, such as releasing.
- `bench/<name>/cases/`, `bench/<name>/fixtures/`, `bench/results/<name>/`: benchmark cases,
  their fixtures, and one result file per run.
- `scripts/`: the catalog gate, `deploy.sh` (scratch directories for benchmarks only) and
  `bench-status.sh`.
- `prompts/`: task prompts for a new skill, a benchmark and a sources check.

## Commands

- Catalog gate: `./scripts/check.sh`
- Tests: `./tests/run.sh`, in the background; it takes a while.
- Is a benchmark due: `./scripts/bench-status.sh <skill>`
- Both gates write only to a temporary directory.

## Conventions

- Load every skill that relates to the work before editing; read uninstalled ones from `skills/`.
- A skill's docs page is its job: read it first, and keep every requirement row.
- Make the smallest complete change, and finish every place it reaches: `manifest.json`, the
  skill's `sources.md`, its benchmark cases, its docs page, the lists in `README.md`.
- Never cut a safety rule, a data-loss guard, a trap a skill teaches, or anything the owner asked.
- Edit skills only under `skills/` or `subagents/`, never an installed copy.
- A skill names no other skill, path or repository: projects install any subset.
- Naming, groups, frontmatter and what a skill may name: `CONVENTIONS.md`.
- Never publish anything personal or secret; read the full diff before a commit.
- Never edit a skill in the run that benchmarks it; benchmark with `prompts/benchmark-skill.md`.
- Ask first before deleting or renaming a skill, adding a script, changing a requirement, or a
  release (`docs/development/releasing.md`): each reaches every project at once.
- Run a changed skill with and without it and read both; the reply names what was skipped.
- Scratch files go outside the repository; delete what the task created.
- Commit only when asked, on a branch; no agent sign-off. `CLAUDE.md` is this file with `# CLAUDE`
  first: `sed '1s/AGENTS/CLAUDE/' AGENTS.md > CLAUDE.md`.

## Skills

Check every skill you have and load each one that relates, before editing.

- `writing-skills`: anything in a skill, creating, editing, splitting, reviewing or benchmarking it.
- `writing-prose`: any text a person reads, a docs page, `README.md`, a pull-request body, a skill's
  prose, with the skill for the form.
- `managing-github`: a pull request, tag or release.
- `using-python`: Python in `scripts/`, `bench/harness.py` or a skill's script.
- `testing-code`: a test in `tests/run.sh`.
