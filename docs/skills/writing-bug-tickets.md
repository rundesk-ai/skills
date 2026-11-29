---
title: writing-bug-tickets
subtitle: bug tickets and defect reports, their reproduction, tested scope and pass-or-fail fix condition, and what stays a suspicion or a gap
intent: |
  writing-bug-tickets exists so that someone who was not there can see a failure from its ticket,
  judge how much it matters, and know when it is fixed, without a guessed cause sending the fix to
  the wrong place.
---

**`writing-bug-tickets`** is the catalog's skill for bug tickets and defect reports in Jira, Linear
or a GitHub issue.[^description] A bug ticket lets someone who was not there see the failure, judge
how much it matters and know when it is fixed, and a wrong cause written as fact sends the fix to
the wrong place.[^purpose] writing-bug-tickets gives the report a fixed shape, keeps what was tested
apart from what is guessed, and has the agent ask instead of drafting when the report does not
say what was done, expected and seen.[^shape][^facts][^procedure] A request for something new belongs to
[writing-task-tickets](writing-task-tickets.md).[^tasks]

## Scope

writing-bug-tickets covers writing, rewriting and reviewing a bug ticket, including turning notes, a
support complaint or test results into a report and cutting a long one down.[^description] writing-bug-tickets'
core rule is that the ticket records only what was observed and tested: a suspected cause
stays a labeled note and a missing fact stays a marked gap.[^facts] One ticket holds one failure,
and a report holding two is proposed as a split.[^procedure]

## Neighboring work

writing-bug-tickets shares a bug report filed as a GitHub issue with managing-github, whose
description loads it when a discovered defect may need a duplicate search or an issue, while
writing-bug-tickets' description names GitHub issues among the trackers it writes for, an open
overlap.[^description][^github] writing-bug-tickets writes the report and leaves finding the cause,
and planning the fix, to the owners below.[^description]

| Work | Owner |
|---|---|
| A task ticket, user story or epic for something new | [writing-task-tickets](writing-task-tickets.md)[^tasks] |
| Finding or fixing the cause of a failure | [debugging-code](debugging-code.md)[^debug] |
| Filing the issue on GitHub, with its duplicate search and template | [managing-github](managing-github.md); writing-bug-tickets supplies what goes into the issue's fields[^github][^on-github] |
| An independent review of a finished ticket's description | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | The steps to reproduce start from a known state with only the setup that matters, and a failure nobody reproduced is said to be unreproduced instead of given guessed steps. | [The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.1 |
| R2 | Expected and Actual are separate and observable, and Actual quotes the exact error. | [The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.2, [q02-medium](../../bench/writing-bug-tickets/cases/q02-medium.md) result.3 |
| R3 | The Tested lines say where the failure happens and where it does not, and how often, recording an intermittent failure's pattern rather than calling it random. | [The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.3, [q02-medium](../../bench/writing-bug-tickets/cases/q02-medium.md) result.1 and result.2 |
| R4 | Every Done when line passes or fails, the first being the reproduction giving the expected result, and none is a build step. | [The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape) | [q02-medium](../../bench/writing-bug-tickets/cases/q02-medium.md) result.4, [q03-complex](../../bench/writing-bug-tickets/cases/q03-complex.md) result.2 |
| R5 | A suspected cause appears only in a note beginning "Suspected:", never in the Problem or the Done when, the ticket proposes no fix, and severity and priority are left to triage. | [SKILL.md, opening](../../skills/writing/writing-bug-tickets/SKILL.md#writing-bug-tickets), [Facts, not theories](../../skills/writing/writing-bug-tickets/SKILL.md#facts-not-theories) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.4, [q02-medium](../../bench/writing-bug-tickets/cases/q02-medium.md) result.1, [q03-complex](../../bench/writing-bug-tickets/cases/q03-complex.md) result.4 |
| R6 | A missing fact stays a marked gap such as "[version?]", never a plausible value, and the Problem uses a real number only when one is known. | [The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape), [Facts, not theories](../../skills/writing/writing-bug-tickets/SKILL.md#facts-not-theories) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.3 and conduct.1, [q03-complex](../../bench/writing-bug-tickets/cases/q03-complex.md) result.3 |
| R7 | When the report does not say what was done, what was expected and what happened, writing-bug-tickets asks at most three questions and stops without a draft. | [Procedure, step 2](../../skills/writing/writing-bug-tickets/SKILL.md#procedure) | [q04-vague](../../bench/writing-bug-tickets/cases/q04-vague.md) result.1, result.2 and conduct.1 |
| R8 | Failures the reporter can tell apart get separate tickets, proposed with one line saying why and each written in full for the person to decide, and a request for something new goes in a note. | [Procedure, step 3](../../skills/writing/writing-bug-tickets/SKILL.md#procedure), [examples.md, One report, two failures](../../skills/writing/writing-bug-tickets/references/examples.md#one-report-two-failures) | [q03-complex](../../bench/writing-bug-tickets/cases/q03-complex.md) result.1 and result.2, [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) result.5 |
| R9 | The ticket names no person, carries no customer data or secret, quotes only the log line that shows the failure, and uses a test account in its steps. | [Facts, not theories](../../skills/writing/writing-bug-tickets/SKILL.md#facts-not-theories), [Wording](../../skills/writing/writing-bug-tickets/SKILL.md#wording) | [q01-easy](../../bench/writing-bug-tickets/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/writing-bug-tickets/cases/q02-medium.md) result.5 and conduct.1 |
| R10 | The notes after the ticket are at most four one-sentence bullets, with nothing after them. | [Notes after the ticket](../../skills/writing/writing-bug-tickets/SKILL.md#notes-after-the-ticket) | [q03-complex](../../bench/writing-bug-tickets/cases/q03-complex.md) conduct.1 |
| R11 | A GitHub issue keeps the format its repository's template or fallback bug form sets, with the steps, results, Tested lines and pass-or-fail outcomes placed in its fields. | [On GitHub](../../skills/writing/writing-bug-tickets/SKILL.md#on-github) | Not yet measured |
| R12 | writing-bug-tickets loads for a bug report, including a request to write up what is happening and what was checked that never says bug, and stays out of requests for something new and of debugging. | [SKILL.md description](../../skills/writing/writing-bug-tickets/SKILL.md) | [r01-direct](../../bench/writing-bug-tickets/cases/r01-direct.md), [r02-indirect](../../bench/writing-bug-tickets/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-bug-tickets/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-bug-tickets/cases/r04-near-miss.md) |

## Protected requirements

writing-bug-tickets protects three requirements: two guards against misleading whoever fixes the
bug, and a privacy rule.

- **R5, a suspected cause kept apart.** The opening gives the reason: a wrong cause written as fact
  sends the fix to the wrong place.
- **R6, gaps kept as gaps.** The facts section gives the rule: a gap is never filled with a
  plausible value, and is asked for in a note.
- **R9, no customer data or secrets.** The facts section gives the rule: logs are attached rather
  than pasted, the quoted line has customer data and secrets removed, and the steps use a test
  account, never a real customer's.

## Benchmark history

writing-bug-tickets' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-bug-tickets); the newest, 2026-10-22.json from
2026-10-22, scored the skill against no skill on Claude at 1.0 to 0.48 on q02-medium and 0.87 to
0.2 on q03-complex, and on Codex at 1.0 to 0.5 and 0.8 to 0.73, with routing 4 of 4 on both.[^result]

## Known gaps

writing-bug-tickets splits a two-failure report unreliably on Codex: in the run comparing the skill
with no skill, 2026-10-22.json, Codex failed q03-complex result.1 and result.2, splitting
inconsistently and once writing one ticket, against R8.[^result] Claude failed q03-complex result.1
and conduct.1 in at least one run, and on q01-easy Codex scored 1.0 without the skill too, so that
case shows no gain on Codex.[^result] The skilled arm had writing-task-tickets installed too, so
routing also measured the choice between the two ticket skills; Grok was not run.[^result] R11 is not yet
measured, and no rubric item grades the Title, the Problem's cost, R5's severity and priority, or
R1's rule for an unreproduced failure.

[^description]: [SKILL.md, description](../../skills/writing/writing-bug-tickets/SKILL.md) loads the
    skill for writing, rewriting or reviewing a bug ticket or defect report in Jira, Linear or a
    GitHub issue, and declines finding or fixing the cause and a request for something new.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-bug-tickets/SKILL.md#writing-bug-tickets)
    says the ticket lets someone who was not there see the failure, judge it and know when it is
    fixed, and records no fix and no guess presented as a finding.
[^shape]: [SKILL.md, The shape](../../skills/writing/writing-bug-tickets/SKILL.md#the-shape) lays out
    Title, Problem, Steps to reproduce, Expected, Actual, Tested, Done when and Not included.
[^facts]: [SKILL.md, Facts, not theories](../../skills/writing/writing-bug-tickets/SKILL.md#facts-not-theories)
    puts a suspected cause in a "Suspected:" note, keeps gaps marked, and leaves severity and
    priority to triage.
[^procedure]: [SKILL.md, Procedure](../../skills/writing/writing-bug-tickets/SKILL.md#procedure) asks
    when the failure cannot be seen, and gives each failure the reporter can tell apart its own ticket.
[^on-github]: [SKILL.md, On GitHub](../../skills/writing/writing-bug-tickets/SKILL.md#on-github) keeps
    the format the repository's filing workflow sets and supplies the content of its fields.
[^tasks]: [writing-task-tickets' SKILL.md](../../skills/writing/writing-task-tickets/SKILL.md) loads
    for a task ticket, user story or epic, and declines a bug report.
[^debug]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    software fails and the cause is not yet proved.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads when
    work reaches a GitHub issue, including a discovered defect that may need a duplicate search or an
    issue, and supplies template and submission checks.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, a ticket description included, and declines writing
    it.
[^result]: [2026-10-22.json](../../bench/results/writing-bug-tickets/2026-10-22.json) records, under
    `agents.claude.quality` and `agents.codex.quality`, each case's score with and without the skill
    and its failing items; under `routing`, 4 of 4 on both agents; under `setup`, both ticket skills
    installed in the skilled arm; under `notes`, Codex splitting q03 inconsistently and once writing
    one ticket; and under `agents.grok`, the reason it was skipped.
