---
title: Subagents
subtitle: one page for each subagent in the catalog, and the roles that end every subagent's name
---

A **subagent** in the catalog is one file under `subagents/`, whose frontmatter names it and says when
to use it and whose body is its instructions.[^subagent] Each page here is named after one subagent
and records the job that subagent must keep doing.[^docs-block]

| Page | Covers |
|---|---|
| [admin-screen-reviewer](admin-screen-reviewer.md) | the look of an admin's whole screens, seen and measured in a browser, compared with each other and with a standard[^admin-reviewer] |
| [change-analyst](change-analyst.md) | the net change between two versions, what people can reach, and the evidence for each line[^analyst] |
| [code-quality-reviewer](code-quality-reviewer.md) | the audit of code already in a repository, the proof each finding carries, and the bar an improvement must clear[^reviewer] |
| [dry-simplicity-reviewer](dry-simplicity-reviewer.md) | duplicated decisions, dead code and needless structure, the copies that must stay apart, and the consolidation each finding proposes[^reviewer] |
| [senior-code-reviewer](senior-code-reviewer.md) | the review of a change before it lands, the readers it traces beyond the diff, and the verdict that decides whether it is ready[^reviewer] |
| [test-coverage-auditor](test-coverage-auditor.md) | the audit of which code lacks tests, the five kinds of gap, the risk rank each gap gets, and the gaps the report leaves out[^auditor] |
| [writing-quality-reviewer](writing-quality-reviewer.md) | the reader's-side review of finished text, the three C's every report grades, the facts traced to their sources, and fixes that add nothing the author did not write[^writing-reviewer] |

## Subagent names

Every subagent name in `manifest.json` ends in one of three roles, after words naming its subject,
and the role says what kind of answer the subagent returns.[^manifest]

| Role | Returns | Example |
|---|---|---|
| `-reviewer` | findings on work that already exists, ranked by impact or grouped by kind; only `senior-code-reviewer` and `admin-screen-reviewer` give a verdict | `senior-code-reviewer`, `writing-quality-reviewer`[^reviewer][^writing-reviewer] |
| `-auditor` | a report of gaps against a standard, ranked by risk, with nothing written | `test-coverage-auditor`[^auditor] |
| `-analyst` | an explanation of what is there, with no judgment | `change-analyst`[^analyst] |

[^subagent]: [CONVENTIONS.md, Naming, groups and frontmatter](../../CONVENTIONS.md#naming-groups-and-frontmatter) defines a subagent as one file with a `name`,
    a `description` starting "Use when", and a body of instructions.
[^docs-block]: [`scripts/check.sh`](../../scripts/check.sh), the docs block opening "docs/ says why",
    fails a page in `docs/subagents/` other than `README.md` named after no subagent in the catalog.
[^manifest]: [`manifest.json`](../../manifest.json) lists the subagents `admin-screen-reviewer`, `change-analyst`,
    `code-quality-reviewer`, `dry-simplicity-reviewer`, `senior-code-reviewer`,
    `test-coverage-auditor` and `writing-quality-reviewer`.
[^reviewer]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) reviews uncommitted
    changes or a branch for bugs, security, data integrity and regressions, ranks the findings, and
    ends in a verdict; [code-quality-reviewer.md](../../subagents/code-quality-reviewer.md) ranks its
    findings on existing code by impact, and
    [dry-simplicity-reviewer.md](../../subagents/dry-simplicity-reviewer.md) groups its findings into
    drifted copies, duplication, dead code and needless complexity.
[^writing-reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md)
    reviews text people will read and ends in ranked findings.
[^admin-reviewer]: [admin-screen-reviewer.md](../../subagents/admin-screen-reviewer.md) takes pictures
    and measurements of whole screens, ranks its findings, and gives a verdict.
[^auditor]: [test-coverage-auditor.md](../../subagents/test-coverage-auditor.md) returns a prioritized,
    risk-based report of coverage gaps, and reads tests without writing any.
[^analyst]: [change-analyst.md](../../subagents/change-analyst.md) reports what changed between two
    versions, what people can reach, and the evidence for each line, and does not judge whether the
    change is good.
