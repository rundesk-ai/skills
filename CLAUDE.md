# CLAUDE

A public catalog of skills for coding agents: each skill is a folder under `skills/<group>/`, and
`manifest.json` lists them all. The Rundesk app and CLI install the catalog as one package and
update every project when a release tag lands, so a change here reaches every project at once, and
everything committed is public for good.

## Before you work

1. **Load every skill the work needs**, in one pass, before editing, and again after a compaction.
   The table is the floor, not the list; one not installed in this session is read from `skills/`.

   | The work | Load |
   |---|---|
   | Creating, editing, splitting, reviewing or benchmarking a skill | `writing-skills` |
   | `AGENTS.md` and its `CLAUDE.md` copy | `writing-agent-instructions` |
   | Any text a person reads: `README.md`, a pull-request body, a docs page, a skill's prose, a comment | `writing-prose`, with the skill for the form |
   | Release notes | `writing-release-notes` + `writing-prose` |
   | A page in `docs/` | `writing-docs` |
   | A pull request, tag or release | `managing-github` |
   | Python in `scripts/`, `bench/harness.py` or a skill's script | `using-python` |
   | A test in `tests/run.sh` | `testing-code` |

2. **Read the doc for the work**, from [Where things are](#where-things-are).
3. **Make the smallest complete change.** List every place it must reach, then take the first
   option that fully works: does the guidance need to exist; does a skill here already say it; does
   the agent already do it unaided; otherwise the fewest words that change what the agent does. Add
   no section, reference, example or script nobody asked for, and touch nothing the task did not
   send you to. Finish every place on the list and delete what the change leaves unused. Never cut
   a safety rule, a data-loss guard, a security or accessibility rule, a trap a skill teaches, or
   anything the owner asked for; a rule moved or merged keeps them.
4. **Do not contradict the owner without evidence.** Investigate, then answer with what you found;
   when the owner says a skill misbehaves, reproduce it in a run before changing it.

## Changing a skill or subagent

1. Read every file of it and its page in `docs/`: the Requirements table is its job, and the change
   keeps every row.
2. Edit it under `skills/` or `subagents/`, never an installed copy.
3. In the same change, make true every place it reaches: `manifest.json`, its
   `references/sources.md`, its benchmark cases, its page in `docs/`, `THIRD_PARTY_NOTICES.md`, and
   the lists and counts in `README.md`.
4. Run both gates, then run the skill on a realistic task with and without it and read both outputs.

## Where things are

| The work | Read |
|---|---|
| Where a file lives, naming and groups, the manifest, frontmatter, what a skill may name | [Catalog format](docs/development/catalog-format.md) |
| A skill's or subagent's page and its requirement rows | [docs/README.md](docs/README.md) |
| Adding a skill | `prompts/new-skill.md` |
| Benchmarking a skill or a subagent | `prompts/benchmark-skill.md`, the docstring of `bench/harness.py` |
| Checking a skill's sources | `prompts/validate-sources.md` |
| A version, tag or release | [Releasing](docs/development/releasing.md) |

## Hard rules

Ask the owner first:

- **Deleting or renaming a skill.** It disappears from every project that has it at the next release.
- **A script in a skill, or a version, tag or release.** A tag reaches every project at once.
- **This file.** `CLAUDE.md` is its copy with `# CLAUDE` as the first line: regenerate it with
  `sed '1s/AGENTS/CLAUDE/' AGENTS.md > CLAUDE.md` in the same change.
- **A requirement in `docs/`.** Adding, weakening or dropping one changes the skill's job. A change
  to a skill keeps every requirement on its page, and a change that serves none is out of scope.

Never:

- **Publish anything personal or secret.** No credential, account, endpoint, real email, private
  repository, or name of a real client, project or person in any file or commit message; examples
  use invented names. Published content cannot be recalled, so read the full diff before a commit.
- **Make a skill depend on anything.** It names no other skill, machine path or repository and
  needs no integration, because a project installs any subset of the catalog.
- **Edit a skill in the run that benchmarks it.** A skill tuned on its own cases handles only those.
- **Leave anything behind.** Scratch files and benchmark runs go outside the repository; delete
  every branch, worktree and temporary file the task created, and never stash work to look clean.

## Git conventions

- Commit and push only when asked, on a branch, with a pull request to `main`. Merging and
  releasing happen only when the owner says so.
- Nothing carries machine authorship: no co-author line, "generated with" or agent sign-off. Your
  runtime may append one by default; strip it.

## Build, test & run

```sh
./scripts/check.sh   # the catalog gate
./tests/run.sh       # the scripts and the shipped catalog, against fixtures
```

Both write only to a temporary directory. Run `tests/run.sh` in the background and keep working.

## Definition of done

Re-read this file and check each item below before calling the work done.

1. Both gates passed, observed in this session.
2. A changed skill was run with and without it and both outputs read; a new or rewritten one was
   benchmarked and its result recorded.
3. Every place the change reaches is true in the same change.
4. The full diff was read for anything personal or secret, and nothing the task created is left
   behind.
5. The reply names what was skipped or not checked, and any risk the owner must know.
