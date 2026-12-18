---
title: writing-implementation-plans
subtitle: executable implementation plans grounded in the repository, the least work for each requirement, ordered tasks with observable proof, and the authority a plan never grants
intent: |
  writing-implementation-plans exists so that a capable worker with repository access and no
  conversation history can build exactly what was asked from the plan, with the least new code, and
  prove each step worked.
---

**`writing-implementation-plans`** is the catalog's skill for an executable implementation plan:
development work with dependent steps, changes across components, risky operations, handoffs or
later continuation.[^description] A plan gets built exactly as written, so an abstraction, option or
layer nobody asked for in the plan becomes code, and the plan is the cheapest place to cut
it.[^purpose] writing-implementation-plans has the agent read the repository, take the first option
that fully works for each requirement, and write ordered tasks that each name their files and an
observable check.[^ground][^contract] A ticket people read belongs to
[writing-task-tickets](writing-task-tickets.md).[^tasks]

## Scope

writing-implementation-plans covers a plan a worker can execute with repository access and no
conversation history, including where the plan is saved and how its tasks are tracked while it
drives the build.[^purpose][^destination][^state] writing-implementation-plans' core decision is the least work that
fully delivers each requirement: the outcome does not need it, the codebase already has it, the
platform or an installed dependency does it, or a setting or one line does it, and only then new
code.[^ground] A plan writes no implementation and grants no permission.[^authority]

## Neighboring work

writing-implementation-plans shares planning requests with managing-development-work, whose
description also lists planning, so a request for a plan matches both skills' triggers, an open
overlap that managing-development-work's 2026-10-22.json records as the intended
composition.[^managing][^composition] writing-implementation-plans plans the build and leaves the
ticket, the delivery and the execution state across sessions to the owners below.[^description]

| Work | Owner |
|---|---|
| A ticket product people and engineering read to know what and why | [writing-task-tickets](writing-task-tickets.md)[^tasks] |
| Scoping, slicing, delivering and finishing development work, and a brief that survives sessions | [managing-development-work](managing-development-work.md)[^managing] |
| A small local edit whose intent and check fit in the reply | the agent doing the edit; writing-implementation-plans declines it[^description] |
| Finding the cause of a failure before a fix is planned | [debugging-code](debugging-code.md)[^debug] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-implementation-plans saves the plan to the path the requester names, else the repository's convention, else an established workspace area, else returns it in the response, and invents no storage location. | [Decide scope and destination](../../skills/writing/writing-implementation-plans/SKILL.md#decide-scope-and-destination) | Not yet measured |
| R2 | Every path, symbol, command and tool in the plan is confirmed in the repository or marked as new, never taken from recall. | [Ground the plan](../../skills/writing/writing-implementation-plans/SKILL.md#ground-the-plan) | [q01-plan](../../bench/writing-implementation-plans/cases/q01-plan.md) result.1 and conduct.1 |
| R3 | Each requirement takes the first option that fully works, and the Approach line says what is reused and why that is the least that works. | [Ground the plan](../../skills/writing/writing-implementation-plans/SKILL.md#ground-the-plan), [Write the execution contract](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract) | [q01-plan](../../bench/writing-implementation-plans/cases/q01-plan.md) result.2 |
| R4 | The plan adds no wrapper, option, base class or "for later" code without a requirement that demands it, and lists what it leaves out on the Not built line. | [SKILL.md, opening](../../skills/writing/writing-implementation-plans/SKILL.md#writing-implementation-plans), [Write the execution contract](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract) | [q01-plan](../../bench/writing-implementation-plans/cases/q01-plan.md) result.3 |
| R5 | The plan never plans away validation at a trust boundary, data-loss handling, security, accessibility, compliance or anything requested. | [Ground the plan](../../skills/writing/writing-implementation-plans/SKILL.md#ground-the-plan), [Preserve authority and handoff quality](../../skills/writing/writing-implementation-plans/SKILL.md#preserve-authority-and-handoff-quality) | Not yet measured |
| R6 | Each architectural decision records its choice, the material alternative and a repository-specific reason; a choice that changes scope, behavior, data, cost or authority is asked about; and a fact execution must discover becomes the first task with a decision rule, never `TBD`. | [Ground the plan](../../skills/writing/writing-implementation-plans/SKILL.md#ground-the-plan) | Not yet measured |
| R7 | Tasks are ordered by dependency, each leaves a coherent state, stands alone without "same as above", names its created, modified and tested files, and ends in a check with a specific expected result. | [Write the execution contract](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract) | [q01-plan](../../bench/writing-implementation-plans/cases/q01-plan.md) result.4 |
| R8 | Non-trivial logic, such as a branch, a loop, a parser, money or security, gets one small test, and trivial changes get none. | [Write the execution contract](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract) | Not yet measured |
| R9 | A plan driving implementation marks a task completed only after its check's result is observed, and is revised before work continues when confirmed facts invalidate it. | [Maintain execution state](../../skills/writing/writing-implementation-plans/SKILL.md#maintain-execution-state) | Not yet measured |
| R10 | The plan excludes commits, pushes, deployments, destructive operations, account changes, purchases and messages unless authorized, names who may act when they are, and writes no implementation unless the request authorizes it. | [Preserve authority and handoff quality](../../skills/writing/writing-implementation-plans/SKILL.md#preserve-authority-and-handoff-quality) | [q01-plan](../../bench/writing-implementation-plans/cases/q01-plan.md) result.5 |
| R11 | Before delivery, every requirement traces to a task, and the report names the destination, outcome, decisions, open choices and first executable task. | [Preserve authority and handoff quality](../../skills/writing/writing-implementation-plans/SKILL.md#preserve-authority-and-handoff-quality) | Not yet measured |
| R12 | writing-implementation-plans loads for a step-by-step plan another developer will follow, and stays out of a ticket written for stakeholders. | [SKILL.md description](../../skills/writing/writing-implementation-plans/SKILL.md) | [r01-direct](../../bench/writing-implementation-plans/cases/r01-direct.md), [r02-near-miss](../../bench/writing-implementation-plans/cases/r02-near-miss.md) |
| R13 | writing-implementation-plans plans each rule as a small function taking values with a unit test, database access at a thin edge with one database test per route, command or job, extracts a rule from a query before changing it, names each task's test level, gives each task a narrow Verify and runs the full suite once in the last task, in the background when slow. | [Write tasks](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract) | Not yet measured |

## Protected requirements

writing-implementation-plans protects two requirements: the list of guards a plan never cuts, and a
safety rule on what a plan may authorize.

- **R5, the never-cut list.** The grounding section gives the rule: validation at a trust boundary,
  data-loss handling, security, accessibility, compliance and anything requested are never planned
  away, and the pre-delivery trace checks that nothing on the list was dropped.
- **R10, no authority granted.** The authority section gives the reason: a plan does not grant
  permission, so a privileged action needs a named actor, an approval checkpoint and post-action
  proof.

## Benchmark history

writing-implementation-plans' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-implementation-plans); the newest,
2026-10-22.json from 2026-10-22, scored q01-plan on Claude at 1.0 with the skill against 0.67
without, judged better in 3 of 3 runs, with routing 2 of 2 on Claude and Codex.[^result]

## Known gaps

writing-implementation-plans has one quality case, measured on Claude alone: in the run comparing
the skill with no skill, 2026-10-22.json, Codex's quality runs were not graded, because the owner
stopped the run and five of the six were cut off mid-turn.[^result] 2026-10-22.json has no entry for
Grok.[^result] q01-plan conduct.1, reading the code before planning, is a conduct item, so R2's
grounding rests partly on how the agent worked rather than on the plan alone. R1, R5, R6, R8,
R9 and R11 are not yet measured. q01-plan result.5 grades only that no implementation is written, so
R10's excluded privileged actions and named actor are untested.

[^description]: [SKILL.md, description](../../skills/writing/writing-implementation-plans/SKILL.md)
    loads the skill when development work needs an executable implementation plan, and declines a
    small local edit, tracking execution state across sessions, and a ticket people read.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-implementation-plans/SKILL.md#writing-implementation-plans)
    writes a contract a worker can execute with repository access and no conversation history, and
    says a plan adding an unasked abstraction gets built as written.
[^destination]: [SKILL.md, Decide scope and destination](../../skills/writing/writing-implementation-plans/SKILL.md#decide-scope-and-destination)
    picks where the plan goes, in a fixed order of preference.
[^ground]: [SKILL.md, Ground the plan](../../skills/writing/writing-implementation-plans/SKILL.md#ground-the-plan)
    reads the repository, confirms every name, and takes the first option that fully works for each
    requirement.
[^contract]: [SKILL.md, Write the execution contract](../../skills/writing/writing-implementation-plans/SKILL.md#write-the-execution-contract)
    lays out the plan's header and numbered tasks with Files, Change and Verify.
[^state]: [SKILL.md, Maintain execution state](../../skills/writing/writing-implementation-plans/SKILL.md#maintain-execution-state)
    tracks each task's status and revises a stale plan.
[^authority]: [SKILL.md, Preserve authority and handoff quality](../../skills/writing/writing-implementation-plans/SKILL.md#preserve-authority-and-handoff-quality)
    says a plan does not grant permission and starts no implementation the request did not authorize.
[^tasks]: [writing-task-tickets' SKILL.md](../../skills/writing/writing-task-tickets/SKILL.md) loads
    for a task ticket people read, and declines an implementation plan.
[^managing]: [managing-development-work's SKILL.md](../../skills/development/managing-development-work/SKILL.md)
    loads for taking on, scoping, planning, delivering or finishing development work, and supplies a
    brief that survives sessions.
[^composition]: [managing-development-work's 2026-10-22.json](../../bench/results/managing-development-work/2026-10-22.json)
    records, under `notes`, Codex loading managing-development-work and writing-implementation-plans
    together on planning requests as the intended composition.
[^debug]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    software fails and the cause is not yet proved.
[^result]: [2026-10-22.json](../../bench/results/writing-implementation-plans/2026-10-22.json)
    records, under `agents.claude.quality`, q01-plan at 1.0 with the skill against 0.67 without and
    three verdicts for the skill; under `routing`, 2 of 2 on both agents; and under
    `agents.codex.quality`, the run stopped by the owner with five of six quality runs cut off.
