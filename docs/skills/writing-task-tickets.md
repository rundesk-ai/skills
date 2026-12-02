---
title: writing-task-tickets
subtitle: task tickets and user stories written from the user's side, epics as roadmap milestones, outcome-level pass-or-fail requirements, technical notes for engineering, and what a ticket leaves out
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
engineering.[^shape][^technical] An epic is written as a milestone on the roadmap: why the team is doing
it, the value it brings, and how that value is validated, with the stories and tasks under it.[^epics] A bug report belongs to
[writing-bug-tickets](writing-bug-tickets.md), and build steps to
[writing-implementation-plans](writing-implementation-plans.md).[^bugs][^plans]

## Scope

writing-task-tickets covers writing, rewriting, trimming and scoping a task ticket, user story or
epic, including turning a stated problem or a technical spec into a ticket, cutting a long one down,
and deciding whether one should be split.[^description] writing-task-tickets' core decision is the
smallest list of outcomes that meets the goal: only what was asked, each line something the user would
notice.[^requirements] One task holds one outcome that can finish on its own, and a request holding
two is proposed as a split.[^procedure] An epic is scoped as one milestone of a roadmap, detailed
only while it is being worked on or next.[^epics]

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
| R1 | A story uses only Title, User story, Problem, Done when, Not included and Technical notes, and a task only Title, Goal, Problem, Done when and, when asked, Approach, plus the same optional two; and leaves out numbered requirements with matching acceptance criteria, history, evidence lists, rollout, gates and dependencies. | [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story), [Leave out](../../skills/writing/writing-task-tickets/SKILL.md#leave-out) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.1, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.4 |
| R2 | The title names what changes for the user, and the user story names a role and that user's own reason. | [SKILL.md, opening](../../skills/writing/writing-task-tickets/SKILL.md#writing-task-tickets), [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.3, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.3 |
| R3 | Work that changes nothing anyone sees is a task with a one-sentence Goal instead of a story, while the Title and Problem still speak for whoever is hurt if it is not done. | [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story) | [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.1 and result.2 |
| R4 | The Problem is at most two sentences, the second stating the cost, with a real number only when one is known and the cost in words otherwise; nothing invented, no bracketed placeholder, and a question before drafting when nothing given says what it costs. | [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.3, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.3, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.2 and result.4 |
| R5 | Every Done when line is an outcome the user would notice that two people would agree passed or failed, with no vague bar, no technical guarantee, and a delay stated as the user lives it. | [requirements.md, Each line](../../skills/writing/writing-task-tickets/references/requirements.md#each-line) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.4, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.1 and result.2, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.5 |
| R6 | The list holds only what was asked and what the context shows the outcome fails without, called out in a note, with no common-sense line, no line the system already satisfies, and no scope decision of the writer's own in Not included. | [requirements.md, What belongs on the list](../../skills/writing/writing-task-tickets/references/requirements.md#what-belongs-on-the-list), [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.5, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.5, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.3, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.3 |
| R7 | Technical notes carry only a fact engineering would otherwise miss, one sentence each with its reason, at most four, and none is a solution or a step. | [Technical notes](../../skills/writing/writing-task-tickets/SKILL.md#technical-notes) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.6, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.6, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) result.4 |
| R8 | The list never trims compliance, security, data loss or accessibility. | [requirements.md, What belongs on the list](../../skills/writing/writing-task-tickets/references/requirements.md#what-belongs-on-the-list) | [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.1 |
| R9 | A request that states no problem gets one to three questions and no draft, and a request missing a fact the ticket needs (a cost, a number for a bar, an approval, a milestone's value) gets the questions that would supply it before any draft: only the questions, no guessed answers, no bracketed placeholders. | [Procedure, step 2](../../skills/writing/writing-task-tickets/SKILL.md#procedure) | [q04-vague](../../bench/writing-task-tickets/cases/q04-vague.md) result.1, result.2, result.3 and conduct.1 |
| R10 | Material holding two outcomes gets a proposed split, led by one line saying why and each task written in full, even when the person asked for one ticket. | [Procedure, step 4](../../skills/writing/writing-task-tickets/SKILL.md#procedure), [examples.md, A task split in two](../../skills/writing/writing-task-tickets/references/examples.md#a-task-split-in-two) | [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.1 and result.2 |
| R11 | The ticket names no person, and the notes to the person who asked are at most four one-sentence bullets with nothing after them and no file paths or code. | [Wording](../../skills/writing/writing-task-tickets/SKILL.md#wording), [Notes after the task](../../skills/writing/writing-task-tickets/SKILL.md#notes-after-the-task) | [q01-easy](../../bench/writing-task-tickets/cases/q01-easy.md) result.2 and conduct.1, [q02-medium](../../bench/writing-task-tickets/cases/q02-medium.md) result.4 and conduct.1, [q03-complex](../../bench/writing-task-tickets/cases/q03-complex.md) result.5 and conduct.1, [q05-technical-task](../../bench/writing-task-tickets/cases/q05-technical-task.md) conduct.1 |
| R12 | writing-task-tickets loads for a task ticket, including a short explanation for a board of a problem, why it matters and how it will be known fixed, and stays out of implementation steps and a full requirements document. | [SKILL.md description](../../skills/writing/writing-task-tickets/SKILL.md) | [r01-direct](../../bench/writing-task-tickets/cases/r01-direct.md), [r02-indirect](../../bench/writing-task-tickets/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-task-tickets/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-task-tickets/cases/r04-near-miss.md) |
| R13 | An epic is a roadmap milestone, not a large task: a short numbered title naming its focus, a one-sentence Objective stating what we're doing (what will be true) rather than the work, a Business Value of one short paragraph per gain (two or three sentences each, at most three paragraphs, each gain beside what we have today) that sells it by saying why, what the company gets that the business can see, never what we'll build or how, opening with what the company will get and for whom, then why that matters against today and what it is worth, tied to a company goal when there is one, asking for what the material does not say before drafting rather than inventing it or leaving a placeholder, Done when lines saying how that value is validated, children linked rather than listed, Business Value on every milestone, and Done when only on the milestone being worked on. | [epics.md](../../skills/writing/writing-task-tickets/references/epics.md#epics-and-milestones), [Procedure, step 4](../../skills/writing/writing-task-tickets/SKILL.md#procedure) | [q06-milestone-epics](../../bench/writing-task-tickets/cases/q06-milestone-epics.md) result.1 to result.4 and conduct.1, [q07-milestone-value](../../bench/writing-task-tickets/cases/q07-milestone-value.md) result.1 to result.6 |
| R14 | Every line, Objective, Business Value and Done when included, is a sentence a person would say: an ability takes "can", and shortness never strips the grammar. | [requirements.md, Each line](../../skills/writing/writing-task-tickets/references/requirements.md#each-line), [epics.md](../../skills/writing/writing-task-tickets/references/epics.md#the-shape) | [q06-milestone-epics](../../bench/writing-task-tickets/cases/q06-milestone-epics.md) result.7 |
| R15 | An epic's wording is for people who don't know the terms: we (or the group it is for) are the actor, not the owner, the company's name or a system; every Business Value sentence is something the team gets or can do, with no timing reason, dependency or "nobody…" promise; and the writer tests the set for big, separate milestones and asks for each focus in the owner's own words before drafting, showing one version at a time. | [epics.md, Before writing a word](../../skills/writing/writing-task-tickets/references/epics.md#before-writing-a-word), [Words in an epic](../../skills/writing/writing-task-tickets/references/epics.md#words-in-an-epic), [Working with the person](../../skills/writing/writing-task-tickets/references/epics.md#working-with-the-person) | [q08-epic-wording](../../bench/writing-task-tickets/cases/q08-epic-wording.md) result.1 to result.7 |
| R16 | The writer decides story or task first, by whether a named person's experience changes, and writes each in its own shape: a story from the user's side with outcomes they would notice, a task titled as the job a teammate would name, with results someone can check. The kind sets the issue type, no story is forced onto task work, and the notes give the split in one line. | [Story or task](../../skills/writing/writing-task-tickets/SKILL.md#story-or-task), [A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story), [A task](../../skills/writing/writing-task-tickets/SKILL.md#a-task) | Not yet measured |
| R17 | When the person asks how the work will be done, a task may carry an Approach of at most four plain lines; a story carries none, and tickets under an epic do not repeat the epic's prefix. | [A task](../../skills/writing/writing-task-tickets/SKILL.md#a-task) | Not yet measured |
| R18 | The writer speaks as a teammate, not a narrator: "we" for the team, the specific thing we can't do or are about to risk and how we know, a Done when list of five lines or fewer with the plan's steps left on the plan page, tickets drawn from jobs rather than a plan's headings, a bucket title split into its jobs, and a title that names what we're after rather than the step, says a test is a test, and is read cold as a board row. | [SKILL.md, opening](../../skills/writing/writing-task-tickets/SKILL.md#writing-task-tickets), [A task](../../skills/writing/writing-task-tickets/SKILL.md#a-task), [requirements.md, Each line](../../skills/writing/writing-task-tickets/references/requirements.md#each-line) | Not yet measured |
| R19 | Every claim about how the system works today is confirmed where it lives (code, config, data, docs, a command) and can be backed up: technical notes name where each fact was confirmed, the notes to the person say what was checked, an unconfirmable claim becomes a question, and each Done when line says how we'll confirm it without stating the obvious. | [Procedure, step 1](../../skills/writing/writing-task-tickets/SKILL.md#procedure), [requirements.md, Each line](../../skills/writing/writing-task-tickets/references/requirements.md#each-line) | Not yet measured |

## Protected requirements

writing-task-tickets protects three requirements: the guard list a ticket never trims, a guard
against invented figures, and a trap the skill teaches.

- **R8, compliance, security, data loss and accessibility kept.** requirements.md gives the rule:
  the smallest complete list never trims consent, opt-out, Do Not Call, security, data loss or
  accessibility.
- **R4, no invented cost.** The shape section gives the rule: a real number when one is known,
  never an invented one, and a question before drafting rather than a placeholder in its place.
- **R6, only what was asked.** requirements.md gives the reason: a line nobody requested reads as
  agreed scope, and gets built.

## Benchmark history

writing-task-tickets' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-task-tickets); the newest, 2026-12-02e.json,
ran on Claude only with writing-prose v1.10.4 installed in both arms and connectors switched off, and
scored the skill against no skill at 0.90 to 0.14 on q01-easy, 0.48 to 0.14 on q02-medium, 0.50 to
0.11 on q03-complex, 0.92 to 0.0 on q04-vague, 0.78 to 0.17 on q05-technical-task, 0.60 to 0.20 on
q06-milestone-epics, 0.75 to 0.12 on q07-milestone-value and 0.08 to 0.25 on q08-epic-wording, with
routing 3 of 4.[^result]

## Known gaps

In 2026-12-02e.json the skill made q08-epic-wording worse: two of three skilled runs asked what the
small inherited phases were for and wrote no epics, because asking before writing the value fired
before testing the set.[^result] epics.md now folds the set before asking, and 2026-12-02f.json
measured the skilled arm on the four cases that touches: q08-epic-wording rose to 0.67 and
q03-complex to 0.72, with every q03 run asking what "worst case" means, but every q08 run still wrote
"follow up with every lead", echoing the owner's own line (R15).[^result-f] A hand-read check after the
next fix, 2026-12-02g.json, found no "every lead" promise, no company name as the actor and no
example answers in any question across the same four cases; it was not judged.[^result-g] No skilled q03-complex run asked what "worst case"
means, and two split without leaving the choice (R9, R10); no q06-milestone-epics run asked what the
gain would be worth (R9, R13); q02-medium's Done when ran past six lines with duplicate and mapping
guarantees in two runs (R5); every q05-technical-task run put library names outside Technical notes
(R7); and notes bullets still ran long (R11).[^result] r02-indirect, a board explanation, loaded
writing-prose instead of this skill (R12).[^result] No rubric item grades R2's title naming what
changes for the user. Codex and Grok were not run; the last Codex result, 2026-10-22.json, measured
the version before the rename from writing-tickets.[^result-old]

[^description]: [SKILL.md, description](../../skills/writing/writing-task-tickets/SKILL.md) loads the
    skill for a task ticket, user story or epic in a tracker, and declines a bug report, a GitHub
    issue, an implementation plan or build steps, and a full product requirements document.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-task-tickets/SKILL.md#writing-task-tickets)
    writes the task from the user's side, readable in about a minute, carrying outcomes and never a
    plan.
[^shape]: [SKILL.md, A story](../../skills/writing/writing-task-tickets/SKILL.md#a-story) and
    [A task](../../skills/writing/writing-task-tickets/SKILL.md#a-task) lay out a story's Title, User
    story, Problem and Done when, and a task's Title, Goal, Problem and Done when.
[^technical]: [SKILL.md, Technical notes](../../skills/writing/writing-task-tickets/SKILL.md#technical-notes)
    keeps technical facts in notes addressed to engineering, each with its reason.
[^requirements]: [requirements.md](../../skills/writing/writing-task-tickets/references/requirements.md#requirements)
    calls the best list the shortest one that meets the goal and lets nobody argue whether it was
    met.
[^procedure]: [SKILL.md, Procedure](../../skills/writing/writing-task-tickets/SKILL.md#procedure) asks
    when no problem is stated and proposes a split when the material holds two outcomes.
[^epics]: [epics.md](../../skills/writing/writing-task-tickets/references/epics.md#epics-and-milestones)
    writes an epic as a numbered milestone with its focus, its value to the business and how that
    value is validated, and
    adds detail as each milestone comes next.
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
[^result]: [2026-12-02e.json](../../bench/results/writing-task-tickets/2026-12-02e.json) records,
    under `agents.claude.quality`, each case's score with and without the skill and its failing
    items; under `routing`, r02-indirect missed; under `setup`, writing-prose in both arms and
    connectors off; and under `notes`, the q08 regression and the q02, q03, q06 and q07 findings.
[^result-f]: [2026-12-02f.json](../../bench/results/writing-task-tickets/2026-12-02f.json) records,
    under `agents.claude.quality`, the skilled scores on q03, q06, q07 and q08 against
    2026-12-02e.json's control scores, and under `notes`, what each run still failed.
[^result-g]: [2026-12-02g.json](../../bench/results/writing-task-tickets/2026-12-02g.json) records,
    under `scope`, that the check was read by hand, and under `notes`, what each case's runs did.
[^result-old]: [2026-10-22.json](../../bench/results/writing-task-tickets/2026-10-22.json) records
    Codex's scores under `agents.codex.quality`, and under `notes` the measurement before the rename
    from writing-tickets.
