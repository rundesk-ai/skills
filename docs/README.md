---
title: Catalog docs
subtitle: the parts of every skill and subagent page, how a requirement cites its evidence, and the checks on each page
intent: |
  The catalog docs exist so that every change to a skill or subagent, and every benchmark of one, is
  judged against the job it was built for rather than against the last case tried.
---

The **catalog docs** give each skill and subagent a page recording why it exists, what it owns, what
it leaves to its neighbors, and the requirements it must keep meeting. Each requirement links the
section of the skill's or subagent's own files that enforces it and the benchmark items that prove
it. A change to a skill or subagent keeps every requirement on its page, and a change that serves no
requirement is out of scope.[^rules] Skill pages are listed in [Skills](skills/README.md), and
subagent pages, with the roles subagent names end in, in [Subagents](subagents/README.md). The
release steps are in [Development](development/README.md), and the catalog's layout in
[AGENTS.md, Project Layout](../AGENTS.md#project-layout).

## Pages before a change or a benchmark

- **Read a skill's page before changing the skill.** AGENTS.md has an agent read the page before
  changing the skill, and a change that adds, weakens or drops a requirement on any page waits for
  the owner's approval.[^before][^rules]
- **Read a skill's page before benchmarking the skill.** The benchmark prompt has the runner write a
  case for each requirement marked `Not yet measured` and report which requirements held.[^bench]

## Page layout

Every page in `docs/skills/` and `docs/subagents/` holds the same parts, in this order, under these
headings:

| Part | Holds |
|---|---|
| Lead | the failure the skill or subagent exists to prevent, and who it serves |
| `## Scope` | the work the skill or subagent is responsible for |
| `## Neighboring work` | nearby work, each piece with the skill or subagent that owns it, and any open overlap between two triggers |
| `## Requirements` | a table of ID, Requirement, Enforced in and Proven by, one row per requirement |
| `## Protected requirements` | the requirements a failing benchmark blocks a change on, each with its reason |
| `## Benchmark history` | one sentence linking the page's section of the benchmark report, with the newest result's date and headline |
| `## Known gaps` | what the newest results found weak or left untested |
| Footnotes | the source of each claim the requirement table does not already link |

The first sentence of every section names the skill or subagent ("writing-release-notes covers…"),
never "The skill…", so the sentence reads alone. A page in `docs/skills/` or `docs/subagents/` is
named after the skill or subagent it describes, and a section's own home page, `README.md`, is
exempt.[^docs-block] `scripts/check.sh` finds the requirement table by its heading, so
`## Requirements` is written exactly.[^docs-block]

**Benchmark report.** `docs/reports/benchmarks.md` holds the dated history of benchmark results that
each page's Benchmark history links. `desk.yml` lists `reports` under `unchecked`, because a dated
record does not describe what the catalog does, and `scripts/check.sh` still checks the report's
links.[^unchecked][^docs-block]

## Requirement rows

A requirement says what the skill or subagent does for its reader, in words a benchmark rubric can
grade: "Every line stands alone", not "Has a stand-alone section". The skill's own text says how,
and a requirement claims no more than the section it cites. A row starts with `| R<number> |` and
has four cells, because `scripts/check.sh` reads only rows of that shape.[^docs-block]

- **Enforced in** links the sections of the skill's own files that hold the rule, with link text
  naming the section: "Step 3, Keep only what customers will notice".
- **Proven by** links benchmark cases or validation records, or reads exactly `Not yet
  measured`.[^docs-block] Each item is cited as `<case-file-stem> <item>`, with the stem as the link
  text: "q01-full result.2 and result.4", "c02-branch M1". A routing case has a single rubric line,
  so its stem alone cites it. Proven by lists only items that grade that requirement.

Benchmark items carry these prefixes:

| Prefix | Item |
|---|---|
| `result.` | a rubric line in a skill's quality case, graded on the finished text[^skill-case] |
| `conduct.` | a rubric line in a skill's quality case, graded on how the agent worked, such as what it read[^skill-case] |
| `M` | a must item in a subagent case's answer key, a finding the report has to contain[^subagent-case] |
| `D` | a decoy in a subagent case's answer key, a claim the report must not make[^subagent-case] |
| case ID | a case in a validation record, `bench/<name>/validation.md`, cited by its ID[^docs-block] |

## Protected requirements and known gaps

Protected requirements are the requirements that carry a rule no change may cut: the safety rules,
data-loss guards, security and accessibility rules and traps a skill teaches that AGENTS.md
lists,[^cut] and a privacy rule. Every requirement needs the owner's approval to change; a benchmark
that shows a protected one failing also blocks the change. Each bullet names its requirement and
gives the reason in the skill's or subagent's own words.

Known gaps names each result by what its run tested and links the result's JSON by file name ("The
run comparing the stand-alone rule with v1.9.0, 2026-11-29b.json, found…"). A conduct item judged
from the reply alone that scored the same in both arms proves nothing, so a requirement that rests
on one says so here, and a requirement only partly tested names the untested part. Known gaps is
replaced, not appended, when a newer result is recorded, because the dated history lives in the
benchmark report.

## Checks scripts/check.sh runs on pages

`scripts/check.sh` checks every page in `docs/`:[^docs-block]

- A page in `docs/skills/` or `docs/subagents/` other than `README.md` carries the name of a skill or
  subagent in the catalog.[^docs-block]
- Every relative link resolves, footnote links included, and a link with an anchor reaches a heading
  in its target under GitHub's slug.[^anchors] Renaming or removing the section a requirement cites
  fails the check until the page is updated.[^docs-block]
- Every requirement row links a place inside the skill's own files, and links a benchmark case or
  validation record or reads `Not yet measured`.[^docs-block]

The script proves the pointers are real. Whether the cited section still enforces the requirement is
for the agent changing the skill to read, and whether the case still tests it is for the benchmark to
measure.[^before][^bench] Rundesk's docs check runs with its citation findings off, because it reads
a `SKILL.md` as a document while the skill's markdown is the code.[^desk] Footnotes are therefore a
convention of these pages that the docs check does not enforce, and `scripts/check.sh` checks their
links and anchors like any other link.[^desk][^anchors]

[^rules]: [AGENTS.md, Conventions](../AGENTS.md#conventions) asks for approval before a requirement in
    `docs/` is added, weakened or dropped, keeps every requirement through a change to the skill, and
    puts a change that serves none out of scope.
[^before]: [AGENTS.md, Conventions](../AGENTS.md#conventions) has an agent read the skill's
    page in `docs/`, when it has one, before changing the skill.
[^bench]: [benchmark-skill.md, Before starting](../prompts/benchmark-skill.md#before-starting) has the
    runner write a case for each requirement marked "Not yet measured" and say which requirements held.
[^cut]: [AGENTS.md, Conventions](../AGENTS.md#conventions) says never to cut a safety rule, a
    data-loss guard, a trap a skill teaches, or anything the owner asked for.
[^docs-block]: [`scripts/check.sh`](../scripts/check.sh), the docs block opening "docs/ says why",
    skips `README.md` when matching page names, fails a page in `docs/skills/` or `docs/subagents/`
    named after no skill or subagent and a link that does not resolve, reads requirement rows only
    under a heading that is exactly `## Requirements` and only from lines starting `| R<number> |`,
    and fails a row without four cells, without a link into the skill's own files, or without a link
    to `bench/<name>/cases/` or `bench/<name>/validation.md` unless its last cell is exactly
    `Not yet measured`.
[^anchors]: [`anchors()`](../scripts/check.sh) in `scripts/check.sh` builds each target's heading
    anchors with GitHub's slug, and the docs block checks every link on every line outside a code
    block against them.
[^unchecked]: [`desk.yml`](../desk.yml) lists `reports` under `docs: unchecked:`, with a comment that
    it holds dated benchmark history, which does not describe the catalog.
[^desk]: [`desk.yml`](../desk.yml) sets `citations: false` under `docs: check:`, with a comment that
    the docs describe skills and subagents whose markdown is the code.
[^skill-case]: [q01-full.md](../bench/writing-release-notes/cases/q01-full.md) holds a rubric of
    `result.` lines on the notes and `conduct.` lines on what the agent read and reported.
[^subagent-case]: [c01-release.md](../bench/change-analyst/cases/c01-release.md) holds an answer key
    of `must:` items M1 to M8 and `decoys:` D1 to D4.
