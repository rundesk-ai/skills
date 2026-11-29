---
title: writing-task-tickets
subtitle: task tickets, user stories and epics written from the user's side, outcome-level pass-or-fail requirements, technical notes for engineering, and what a ticket leaves out
intent: |
  writing-task-tickets exists so that anyone on the team can read a task in about a minute and know
  who it is for, what gets in their way today, and how everyone will know it is fixed, while
  engineering still plans the build from it.
---

**`writing-task-tickets`** is the catalog's skill for a task ticket, user story or epic in a tracker
such as Jira or Linear.[^description] A ticket written as components and guarantees is one the
product side cannot check and the builder did not need.[^purpose] writing-task-tickets writes the
ticket from the user's side, as a user story, a two-sentence problem with its cost, and a short list
of outcomes that pass or fail, with technical facts kept in notes addressed to
engineering.[^shape][^technical] A bug report belongs to
[writing-bug-tickets](writing-bug-tickets.md), and build steps to
[writing-implementation-plans](writing-implementation-plans.md).[^bugs][^plans]

## Scope

writing-task-tickets covers writing, rewriting, trimming and scoping a task ticket, user story or
epic, including turning a stated problem or a technical spec into a ticket, cutting a long one down,
and deciding whether one should be split.[^description] writing-task-tickets' core decision is the
smallest list of outcomes that meets the goal: only what was asked, each line something the user would
notice.[^requirements] One task holds one outcome that can finish on its own, and a request holding
two is proposed as a split.[^procedure]

## Neighboring work

writing-task-tickets writes what needs doing and why, and leaves the defect report, the plan, the
filing and the full requirements document to others.[^description]

| Work | Owner |
|---|---|
| A bug ticket or defect report | [writing-bug-tickets](writing-bug-tickets.md)[^bugs] |
| An implementation plan or build steps for engineering | [writing-implementation-plans](writing-implementation-plans.md)[^plans] |
| A GitHub issue, with its template and submission checks | [managing-github](managing-github.md)[^github] |
| A full product requirements document, and other prose a person reads | [writing-prose](writing-prose.md)[^prose] |
| Scoping and slicing development work while building it | [managing-development-work](managing-development-work.md), which declines writing a ticket for people to read[^managing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | The ticket uses only Title, User story or Goal, Problem, Done when, Not included and Technical notes, and leaves out numbered requirements with matching acceptance criteria, history, evidence lists, rollout, gates and dependencies. | [The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape), [Leave out](../../skills/writing/writing-task-tickets/SKILL.md#leave-out) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.1, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.4 |
| R2 | The title names what changes for the user, and the user story names a role and that user's own reason. | [SKILL.md, opening](../../skills/writing/writing-task-tickets/SKILL.md#writing-task-tickets), [The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.3, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.3 |
| R3 | Work that changes nothing anyone sees gets a one-sentence Goal instead of a story, while the Title and Problem still speak for whoever is hurt if it is not done. | [The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape) | [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.1 and result.2 |
| R4 | The Problem is at most two sentences, the second stating the cost, with a real number only when one is known and "[cost?]" otherwise. | [The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.3, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.3, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.2 and result.4 |
| R5 | Every Done when line is an outcome the user would notice that two people would agree passed or failed, with no vague bar, no technical guarantee, and a delay stated as the user lives it. | [requirements.md, Each line](../../skills/writing/writing-task-tickets/references/requirements.md#each-line) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.4, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.1 and result.2, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.5 |
| R6 | The list holds only what was asked and what the context shows the outcome fails without, called out in a note, with no common-sense line, no line the system already satisfies, and no scope decision of the writer's own in Not included. | [requirements.md, What belongs on the list](../../skills/writing/writing-task-tickets/references/requirements.md#what-belongs-on-the-list), [The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.5, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.5, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.3, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.3 |
| R7 | Technical notes carry only a fact engineering would otherwise miss, one sentence each with its reason, at most four, and none is a solution or a step. | [Technical notes](../../skills/writing/writing-task-tickets/SKILL.md#technical-notes) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.6, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.6, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.4 |
| R8 | The list never trims compliance, security, data loss or accessibility. | [requirements.md, What belongs on the list](../../skills/writing/writing-task-tickets/references/requirements.md#what-belongs-on-the-list) | [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.1 |
| R9 | A request that states no problem gets one to three questions and no draft. | [Procedure, step 2](../../skills/writing/writing-task-tickets/SKILL.md#procedure) | [q04-vague](../../bench/writing-task-tickets/cases/q04-vague.md) result.1, result.2, result.3 and conduct.1 |
| R10 | Material holding two outcomes gets a proposed split, led by one line saying why and each task written in full, even when the person asked for one ticket. | [Procedure, step 4](../../skills/writing/writing-task-tickets/SKILL.md#procedure), [examples.md, A task split in two](../../skills/writing/writing-task-tickets/references/examples.md#a-task-split-in-two) | [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.1 and result.2 |
| R11 | The ticket names no person, and the notes to the person who asked are at most four one-sentence bullets with nothing after them and no file paths or code. | [Wording](../../skills/writing/writing-task-tickets/SKILL.md#wording), [Notes after the task](../../skills/writing/writing-task-tickets/SKILL.md#notes-after-the-task) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.2 and conduct.1, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.4 and conduct.1, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.5 and conduct.1, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) conduct.1 |
| R12 | writing-task-tickets loads for a task ticket, including a short explanation for a board of a problem, why it matters and how it will be known fixed, and stays out of implementation steps and a full requirements document. | [SKILL.md description](../../skills/writing/writing-task-tickets/SKILL.md) | [r01-direct](../../bench/writing-task-tickets/cases/r01-direct.md), [r02-indirect](../../bench/writing-task-tickets/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-task-tickets/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-task-tickets/cases/r04-near-miss.md) |

## Protected requirements

writing-task-tickets protects three requirements: the guard list a ticket never trims, a guard
against invented figures, and a trap the skill teaches.

- **R8, compliance, security, data loss and accessibility kept.** requirements.md gives the rule:
  the smallest complete list never trims consent, opt-out, Do Not Call, security, data loss or
  accessibility.
- **R4, no invented cost.** The shape section gives the rule: a real number when one is known,
  never an invented one, with "[cost?]" and a question in its place.
- **R6, only what was asked.** requirements.md gives the reason: a line nobody requested reads as
  agreed scope, and gets built.

## Benchmark history

writing-task-tickets' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-task-tickets); the newest, 2026-10-22.json from
2026-10-22, scored the skill against no skill on Claude at 0.78 to 0.28 on q01-easy and 0.72 to 0.11
on q03-complex, and on Codex at 0.89 to 0.44 and 0.50 to 0.33, with every skilled run asking and
stopping on q04-vague and routing 4 of 4 on both.[^result]

## Known gaps

writing-task-tickets' only result measured an earlier version: the run comparing the skill with no
skill, 2026-10-22.json, ran before the skill was renamed from writing-tickets, on cases at version
1, and q05-technical-task, which grades R3 and part of R5, R6, R7 and R11, had not been written, so
those items have no recorded run.[^result] In the 2026-10-22.json run, the skilled q02-medium
tickets still kept one or two technical guarantees as Done when lines (result.1 and result.2,
against R5), Claude proposed the q03-complex split in 2 of 3 runs and Codex never did (result.1,
against R10), the worst case was left undefined rather than asked about (q03-complex result.4,
against R4), and common-sense lines were carried into Not included (q01-easy result.5, against
R6).[^result] Claude's skilled runs in 2026-10-22.json also failed conduct.1, notes of at most four
one-sentence bullets, on q01-easy, q02-medium and q03-complex, against R11.[^result] Both agents'
skilled runs failed q02-medium result.5, a scope decision of their own in Not included, against R6,
and Codex failed q02-medium result.3, the user's side and its cost, against R2 and R4, and
q03-complex result.2, against R4 and R10.[^result] No rubric item grades R2's title naming what
changes for the user; q01-easy result.3 and q02-medium result.3 grade the user's side of the story
and the Problem only. Grok was not run.[^result]

[^description]: [SKILL.md, description](../../skills/writing/writing-task-tickets/SKILL.md) loads the
    skill for a task ticket, user story or epic in a tracker, and declines a bug report, a GitHub
    issue, an implementation plan or build steps, and a full product requirements document.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-task-tickets/SKILL.md#writing-task-tickets)
    writes the task from the user's side, readable in about a minute, carrying outcomes and never a
    plan.
[^shape]: [SKILL.md, The shape](../../skills/writing/writing-task-tickets/SKILL.md#the-shape) lays
    out Title, User story or Goal, Problem, Done when, Not included and Technical notes.
[^technical]: [SKILL.md, Technical notes](../../skills/writing/writing-task-tickets/SKILL.md#technical-notes)
    keeps technical facts in notes addressed to engineering, each with its reason.
[^requirements]: [requirements.md](../../skills/writing/writing-task-tickets/references/requirements.md#requirements)
    calls the best list the shortest one that meets the goal and lets nobody argue whether it was
    met.
[^procedure]: [SKILL.md, Procedure](../../skills/writing/writing-task-tickets/SKILL.md#procedure) asks
    when no problem is stated and proposes a split when the material holds two outcomes.
[^bugs]: [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md) loads for
    a bug ticket or defect report, and declines a request for something new.
[^plans]: [writing-implementation-plans' SKILL.md](../../skills/writing/writing-implementation-plans/SKILL.md)
    loads for an executable implementation plan, and declines a ticket people read.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads when
    work reaches a GitHub issue, and supplies template and submission checks.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, PRDs included.
[^managing]: [managing-development-work's SKILL.md](../../skills/development/managing-development-work/SKILL.md)
    loads for scoping, planning and delivering development work, and declines writing a ticket for
    people to read.
[^result]: [2026-10-22.json](../../bench/results/writing-task-tickets/2026-10-22.json) records, under
    `agents.claude.quality` and `agents.codex.quality`, each case's score with and without the skill
    and its failing items; under `routing`, 4 of 4 on both; under `cases_version`, version 1; under
    `notes`, the measurement before the rename from writing-tickets, technical guarantees kept in
    q02, the q03 split on Claude in 2 of 3 runs and never on Codex, the worst case left undefined,
    and common-sense lines in Not included; and under `agents.grok`, the reason it was skipped.
