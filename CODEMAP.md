# Code map

Read this to find where something lives. Update it in the change that adds, moves or removes an
area. `scripts/check.sh` enforces this layout, and the installers read it.

## Entry points

- `manifest.json`: what the installers read: the package's version and every skill and subagent by
  path.
- `scripts/check.sh`: the catalog gate.
- `tests/run.sh`: the scripts and the shipped catalog, against fixtures.
- `prompts/*.md`: task prompts for catalog work: a new skill, a benchmark, a sources check.

## Areas

```text
skills/<group>/<name>/SKILL.md        a skill; a directory is a skill iff it holds this file
skills/<group>/<name>/references/     detail the skill links to, read only when the work reaches it
  references/sources.md               the verified evidence behind the skill's rules
skills/<group>/<name>/scripts/        deterministic commands the skill runs
skills/<group>/<name>/variants/<v>/   overlay files for a deliberate fork; never shipped as a skill
subagents/<name>.md                   a subagent, in the Rundesk subagent library's format
bench/<name>/cases/*.md               benchmark cases, rubric written before the first run
bench/<name>/fixtures/                the repositories a case copies into its run folder
bench/results/<name>/<date>.json      one file per benchmark run
docs/skills/<name>.md                 a skill's job, and its requirements linked to what enforces them
docs/subagents/<name>.md              the same for a subagent; docs/README.md says how pages are checked
docs/development/                     one page per job, such as releasing
scripts/deploy.sh                     copies skills into a scratch directory for benchmarks only
scripts/bench-status.sh               which skills a benchmark is due for, and which are current
```

## Boundaries

- Only what `manifest.json` lists ships: the installers read nothing else in the tree.
- `scripts/deploy.sh` and every gate write only to a temporary or scratch directory, never the tree.
