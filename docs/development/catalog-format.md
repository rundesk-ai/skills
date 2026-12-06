---
title: Catalog format
subtitle: where a skill, a subagent, a benchmark case and a docs page live, how skills are named and grouped, and what the manifest and frontmatter must hold
intent: |
  The catalog format exists so that the installers accept every release, and so that an agent adding
  or moving a skill puts each file where the gate and the installers expect it.
---

The **catalog format** is the layout `scripts/check.sh` enforces and the installers read. Read it
before adding, renaming, moving or splitting a skill or subagent.

## Files

```text
skills/<group>/<name>/SKILL.md        a skill; a directory is a skill iff it holds this file
skills/<group>/<name>/references/     detail the skill links to, read only when the work reaches it
  references/sources.md               the verified evidence behind the skill's rules
skills/<group>/<name>/variants/<v>/   overlay files for a deliberate fork; never shipped as a skill
subagents/<name>.md                   a subagent, in the Rundesk subagent library's format
bench/<name>/cases/*.md               benchmark cases, rubric written before the first run
bench/results/<name>/<date>.json      one file per benchmark run
docs/skills/<name>.md                 a skill's job, and its requirements linked to what enforces them
docs/subagents/<name>.md              the same for a subagent; docs/README.md says how pages are checked
prompts/*.md                          task prompts for catalog work: new skill, benchmark, sources
scripts/check.sh                      the catalog gate
scripts/deploy.sh                     copies skills into a scratch directory for benchmarks only
scripts/bench-status.sh               which skills a benchmark is due for, and which are current
manifest.json                         schema, name, version, description, every skill and subagent by path
```

## Naming, groups and frontmatter

- The groups are `development`, `writing`, `design`, `research`, `marketing`, `stacks`, `games`
  and `media`. Every skill sits in exactly one, and a name is unique across all of them: projects get
  skills flat by name, so the group exists only here. Move a skill between groups with `git mv`,
  keeping its name.
- `manifest.json` lists exactly the skills in `skills/`, by name and path, sorted by name; adding,
  removing, renaming or moving a skill updates it in the same change, and `scripts/check.sh` refuses
  a mismatch. Its `subagents` list does the same for `subagents/`.
- A subagent is one file: frontmatter `name` (its file name), a `description` starting `Use when`,
  and optionally one block of settings per agent CLI (`claude`, `codex`, `grok`, …); the body is its
  instructions. Rundesk writes it into every agent CLI on the machine, so it stands alone as a skill
  does, and the same privacy rules apply.
- A skill's name starts with its group's prefix, listed in `skills/groups.txt`; development keeps
  one verb per activity, because there the verb is what tells two skills apart.
- A skill's frontmatter holds only `name` and `description`, and the description starts `Use when`
  and contains no `: ` and no ` #`: the installers read frontmatter as strict YAML, where an
  unquoted `: ` is a nested mapping and ` #` starts a comment. Write "It supplies a workflow for …"
  or use a comma, as the other skills do.
- Adapted material keeps its upstream licence notice in the skill's `references/sources.md` and a
  line in `THIRD_PARTY_NOTICES.md`.

## What a skill may name

- **A skill names no other skill and no integration.** It assumes no other skill is installed, and
  needs no MCP server, API key, account, sign-in or service. A tool it can use when present is
  optional, described by what it does, and the skill still works without it.
  `scripts/check.sh` refuses a skill that names another skill or an MCP tool (`mcp__…`).
- **A skill names no machine path, repository or setup.** It is copied into every project that has
  it, and a path named in it points nowhere there. Describe the work instead ("the stack's own
  guidance").
- **A skill changes only in this repository.** A skill in a project's `.agents/skills` or
  `.claude/skills`, or in an installed package, is a copy the next release overwrites.

## Requirements and benchmarks

- **A requirement the owner gives is recorded in the same change:** a row in the page's
  Requirements table, with the section that enforces it and a case that proves it, or "Not yet
  measured" and a case written next. A requirement that lives only in a conversation is lost at the
  next edit. When a change moves the section a requirement cites, update the link with it.
- **A skill is never edited in the same run as its benchmark.** A skill tuned against the cases it
  was measured on handles those cases and nothing else. Benchmarking a skill you have just written
  is the right order, not a breach.

