# Conventions

Read this before adding, renaming, moving, splitting or changing a skill or subagent, and before
committing.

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

## How a skill is written

- **A skill instructs its reader; it never describes agents.** Every sentence in `SKILL.md` and
  its references is an instruction or the reason for one, stated as a fact about the work. "Agents
  reach for raw SQL too often" becomes "Write every query through the models first", followed by
  why. What agents were seen doing, how often, and how a rule came about go in
  `references/sources.md` as evidence, where the rule's reader never needs them. Subagents follow
  the same rule and keep that evidence in their docs page.
- **Text is not a voice.** Give a file, page or line only verbs that name what it contains or
  lacks, never speaks, says, tells, states, addresses, is silent or goes quiet.

## Requirements and benchmarks

- **A requirement the owner gives is recorded in the same change:** a row in the page's
  Requirements table, with the section that enforces it and a case that proves it, or "Not yet
  measured" and a case written next. A requirement that lives only in a conversation is lost at the
  next edit. When a change moves the section a requirement cites, update the link with it.
- **A skill is never edited in the same run as its benchmark.** A skill tuned against the cases it
  was measured on handles those cases and nothing else. Benchmarking a skill you have just written
  is the right order, not a breach.

## Commits, branches and pull requests

One set of types names branches, commits and pull requests. Pick the type by what the change does for
someone reading the history: a `refactor` that fixes a rule is a `fix`.

| Type | For |
|---|---|
| `feat` | a new skill, subagent or script behavior, or guidance added, removed or changed by choice |
| `fix` | a rule, trigger or script corrected because it was wrong, unclear or not followed |
| `docs` | `docs/`, `prompts/`, a skill's `sources.md` or the repository's own text, such as `README.md`; never other text in a skill or subagent, which is the product |
| `test` | benchmark cases, fixtures and results, or `tests/`, with no skill changed |
| `refactor` | a skill reorganized or a script restructured, with its rules or behavior unchanged |
| `perf` | a measured saving in tokens or run time, with the rules unchanged |
| `chore` | housekeeping that changes no guidance, such as the version bump |
| `build` | how the catalog is packaged or deployed |
| `ci` | workflows that run the checks |

- **Commit:** `<type>(scope): <imperative summary>`, under 72 characters with no full stop, such as
  `fix(reviewing-code): rank findings by harm and frequency`. The scope is the skill, subagent or
  area; leave it out when a change spans the catalog. After a blank line, a body gives the reason when
  the diff does not show it.
- **Pull request:** the title takes the commit's form, because it becomes the commit on `main`.
- **Branch:** `<type>/<short-slug>`, such as `docs/commit-standard`, with no ticket number or date.
- **No AI attribution** in a branch, commit or pull request: no line crediting an AI tool, generated-by
  footer or co-author trailer. Remove one a tool adds before the commit lands.
- The type does not set the version; `docs/development/releasing.md` does.
