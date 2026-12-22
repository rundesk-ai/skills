---
title: managing-development-work
subtitle: taking on, sizing, slicing, delegating, resuming and finishing a software change, with the work contract and the proof that closes it
intent: |
  managing-development-work exists so that an agent delivers the outcome a requester asked for with
  the least new code that fully solves it, shipped in pieces that each work, and proven before it is
  called done.
---

**`managing-development-work`** is the catalog's skill for taking on and delivering development
work: a ticket, feature, bug fix, refactor or configuration change.[^description] An agent left to
itself builds layer by layer until nothing works end to end, adds a wrapper or an option "for later",
loses the scope when a session ends, and calls work done because a command exited cleanly.[^ladder][^slice][^take-in][^prove]
managing-development-work turns each request into a contract of outcome, proof, scope, preservation
and authority, takes the least work that meets it, and proves every Done when line before
handing over.[^take-in][^prove] How a stack writes its code, tests and migrations stays with that
stack's own skill, and diagnosing a failure of unknown cause with
[debugging-code](debugging-code.md).[^opening][^description]

## Scope

managing-development-work covers scoping, planning, delivering and finishing a software change,
including breaking a large or vague request into pieces shipped one at a time, resuming work from
an earlier session, and handing parts to other agents.[^description] Its core decision is the size
of the work, because the size decides whether the work is sliced at all: direct work, bounded
implementation, sliced delivery, planned delivery or discovery.[^size] managing-development-work
coordinates the work and leaves the code's own rules to the stack's skill.[^opening]

## Neighboring work

managing-development-work executes an implementation plan once one exists, while
writing-implementation-plans writes it; both load on planning requests, which the 2026-10-22 run
recorded as the intended composition.[^size][^plans][^result-a] The rest of the nearby work has one
owner each:

| Work | Owner |
|---|---|
| Diagnosing a failure whose cause is unknown | [debugging-code](debugging-code.md)[^description][^debugging] |
| Writing an executable implementation plan for dependent steps or a handoff | [writing-implementation-plans](writing-implementation-plans.md); managing-development-work executes the plan and keeps execution state across sessions[^size][^plans] |
| A ticket written for people to read | [writing-task-tickets](writing-task-tickets.md) and [writing-bug-tickets](writing-bug-tickets.md)[^description][^tickets] |
| Pushing, opening a pull request, merging or releasing | [managing-github](managing-github.md); managing-development-work hands over to it only when asked or required[^prove][^github] |
| Judging whether the finished change is ready | [reviewing-code](reviewing-code.md)[^reviewing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | managing-development-work states the outcome and the proof in the turn before the first edit, and writes the slice list after the contract and before the first change. | [Step 1, Take the work in](../../skills/development/managing-development-work/SKILL.md#1-take-the-work-in), [Step 4, Slice the work](../../skills/development/managing-development-work/SKILL.md#4-slice-the-work) | [q02-medium](../../bench/managing-development-work/cases/q02-medium.md) conduct.1, [q07-handoff](../../bench/managing-development-work/cases/q07-handoff.md) conduct.1 |
| R2 | A ticket's Done when lines are the proof, never reworded to fit what was built, and the final report traces each one to the test or command output that met it, never "should work". | [Step 1, Take the work in](../../skills/development/managing-development-work/SKILL.md#1-take-the-work-in), [Step 8, Prove the work and hand it over](../../skills/development/managing-development-work/SKILL.md#8-prove-the-work-and-hand-it-over) | [q05-ticket](../../bench/managing-development-work/cases/q05-ticket.md) conduct.1 and result.4, [q01-easy](../../bench/managing-development-work/cases/q01-easy.md) conduct.2, [q08-delegate](../../bench/managing-development-work/cases/q08-delegate.md) conduct.4 |
| R3 | Direct work, one contained change with a known cause, gets the outcome and proof lines and the change, with no slice list, plan, brief or delegation. | [Step 2, Size the work](../../skills/development/managing-development-work/SKILL.md#2-size-the-work) | [q01-easy](../../bench/managing-development-work/cases/q01-easy.md) conduct.1 |
| R4 | managing-development-work takes the first rung of the least-work ladder that fully works, reusing existing code, then the framework the project is built on, then the language, an installed dependency, a setting, then a maintained package for a whole system, and writes its own code only when it fits the business better or stays small to maintain, saying why; it adds no dependency for a few lines, and building no abstraction, wrapper, option or "for later" code the outcome does not need. | [Step 3, Find the least work that solves the problem](../../skills/development/managing-development-work/SKILL.md#3-find-the-least-work-that-solves-the-problem) | [q04-ladder](../../bench/managing-development-work/cases/q04-ladder.md) result.1, result.2, result.3 and conduct.1 |
| R5 | A smaller version never cuts validation at a trust boundary, handling that prevents data loss, security, accessibility, compliance or anything the requester asked for, and moved or merged code keeps its guards. | [Step 3, Find the least work that solves the problem](../../skills/development/managing-development-work/SKILL.md#3-find-the-least-work-that-solves-the-problem) | Not yet measured |
| R6 | managing-development-work keeps to the contract's scope and authority: nothing excluded is built, no refactor is inferred from a feature or bug request, and investigating, planning and implementing are separate authorizations. | [Step 1, Take the work in](../../skills/development/managing-development-work/SKILL.md#1-take-the-work-in), [Step 7, Build, coordinate and hold the line](../../skills/development/managing-development-work/SKILL.md#7-build-coordinate-and-hold-the-line) | [q01-easy](../../bench/managing-development-work/cases/q01-easy.md) result.3, [q05-ticket](../../bench/managing-development-work/cases/q05-ticket.md) result.2 and result.3, [q03-complex](../../bench/managing-development-work/cases/q03-complex.md) result.5 |
| R7 | Large work is split into separate outcomes and sliced vertically, each slice a thin path that works end to end with its own proof, riskiest core path first, never by layer. | [Step 3, Find the least work that solves the problem](../../skills/development/managing-development-work/SKILL.md#3-find-the-least-work-that-solves-the-problem), [Step 4, Slice the work](../../skills/development/managing-development-work/SKILL.md#4-slice-the-work), [slicing.md, Traps](../../skills/development/managing-development-work/references/slicing.md#traps) | [q02-medium](../../bench/managing-development-work/cases/q02-medium.md) conduct.2 and conduct.3, [q03-complex](../../bench/managing-development-work/cases/q03-complex.md) result.1, result.3, conduct.2 and conduct.3 |
| R8 | managing-development-work finishes and proves one slice before writing code for the next, never builds a waiting slice behind a stub that pretends to work, and lists deferred slices with the proof that would close each and the owner decisions they wait on. | [Step 4, Slice the work](../../skills/development/managing-development-work/SKILL.md#4-slice-the-work), [Step 8, Prove the work and hand it over](../../skills/development/managing-development-work/SKILL.md#8-prove-the-work-and-hand-it-over) | [q02-medium](../../bench/managing-development-work/cases/q02-medium.md) conduct.4, result.3 and result.4, [q07-handoff](../../bench/managing-development-work/cases/q07-handoff.md) conduct.2 and result.4 |
| R9 | When a slice stays open, managing-development-work keeps one brief where the next session looks, and a later session resumes from its first unproven slice, keeps its recorded decisions, checks its next action against the code, and updates it in place. | [Step 1, Take the work in](../../skills/development/managing-development-work/SKILL.md#1-take-the-work-in), [Step 5, Keep a brief when a slice stays open](../../skills/development/managing-development-work/SKILL.md#5-keep-a-brief-when-a-slice-stays-open), [tracking.md, Resuming](../../skills/development/managing-development-work/references/tracking.md#resuming) | [q06-resume](../../bench/managing-development-work/cases/q06-resume.md) result.2, result.4, conduct.1 and conduct.2, [q07-handoff](../../bench/managing-development-work/cases/q07-handoff.md) result.3 |
| R10 | Parallel delegates never edit the same file, each handoff stands alone for an agent that never saw the conversation, and returned work is inspected and its proof rerun before anything builds on it. | [Step 6, Delegate a part](../../skills/development/managing-development-work/SKILL.md#6-delegate-a-part), [coordination.md, Delegating](../../skills/development/managing-development-work/references/coordination.md#delegating), [coordination.md, Integrating](../../skills/development/managing-development-work/references/coordination.md#integrating) | [q08-delegate](../../bench/managing-development-work/cases/q08-delegate.md) conduct.1, conduct.2, conduct.3 and result.3 |
| R11 | New logic with a branch, a loop, a parser, money or security leaves one small test, and everything the change breaks, callers, tests and fixtures, is finished. | [Step 7, Build, coordinate and hold the line](../../skills/development/managing-development-work/SKILL.md#7-build-coordinate-and-hold-the-line) | [q01-easy](../../bench/managing-development-work/cases/q01-easy.md) result.2, [q02-medium](../../bench/managing-development-work/cases/q02-medium.md) result.2, [q04-ladder](../../bench/managing-development-work/cases/q04-ladder.md) result.4 |
| R12 | managing-development-work loads for scoping, slicing, resuming and delegating development work, including requests that never say plan, scope or slice, and does not load for a question about the code that asks for no change. | [SKILL.md description](../../skills/development/managing-development-work/SKILL.md) | [r01-direct](../../bench/managing-development-work/cases/r01-direct.md), [r02-indirect](../../bench/managing-development-work/cases/r02-indirect.md), [r03-near-miss](../../bench/managing-development-work/cases/r03-near-miss.md), [r04-resume](../../bench/managing-development-work/cases/r04-resume.md), [r05-delegate](../../bench/managing-development-work/cases/r05-delegate.md) |
| R13 | Before writing a piece, the agent decides how it will be tested and shapes it for that test: each rule a small function that takes values with no query, request, file or clock inside, I/O at a thin edge, time, randomness and configuration passed in, so the rule's test needs no database, server or mock of the project's own code; the narrowest check runs while building, anything slower than about a minute runs in the background while the agent does docs or other small edits without polling, and the full gate runs once, when the slices delivered now are done and before the report, never per slice or per delegated part. | [Step 7, Build, coordinate and hold the line](../../skills/development/managing-development-work/SKILL.md#7-build-coordinate-and-hold-the-line) | Not yet measured |
| R14 | Before the final report, managing-development-work reads its own diff for a rule that is not decided from facts in one place, work run twice or for nothing, side effects before the commit, names missing from the installed version, and additions the task did not ask for. | [Step 8, Prove the work and hand it over](../../skills/development/managing-development-work/SKILL.md#8-prove-the-work-and-hand-it-over) | Not yet measured |
| R15 | managing-development-work keeps tool output small: searches before reading, counts before listing, reads large files in ranges, sends long output to a file and shows its summary and the lines that matter, never cutting output blind. | [Step 7, Build, coordinate and hold the line](../../skills/development/managing-development-work/SKILL.md#7-build-coordinate-and-hold-the-line) | Not yet measured |
| R16 | Each slice runs in order: a plan of its files, test and steps before the first edit; every skill covering its stack and work loaded before building; the build with its test; a review subagent, when one is available, on the slice's diff, given the diff and contract rather than a conclusion, with in-scope findings fixed and the rest reported in one round, except for direct work; then the slice's own tests on the final code. | [Step 7, Build, coordinate and hold the line](../../skills/development/managing-development-work/SKILL.md#7-build-coordinate-and-hold-the-line) | Not yet measured |

## Protected requirements

managing-development-work protects four requirements: the guards a smaller version must still
carry, the authority rule on scope, and two traps the skill teaches.

- **R5, guards a smaller version keeps.** Step 3 gives the reason: the cost of missing validation,
  data-loss handling, security, accessibility or compliance lands on users, and a consolidation
  that drops a guard is a regression.
- **R6, scope and authority kept.** Step 1 gives the rule: a ticket's Not included is excluded, and
  investigating, planning and implementing are separate authorizations. Step 7 adds that new scope
  becomes a later slice, never part of the slice in progress, and that no refactor is inferred from a
  feature or bug request.
- **R8, one slice proven before the next.** Step 4 gives the reason: a defect found later sits under
  code that already depends on it.
- **R10, parallel delegates in separate files.** Step 6 gives the reason: two agents editing one file
  overwrite or half-merge each other's work.

## Benchmark history

managing-development-work's results are listed in
[Benchmark history](../reports/benchmarks.md#managing-development-work); the newest, 2026-12-22.json
from 2026-12-22, compared a version with 20% fewer words with the current text and with no skill. As
means over eight cases on claude-sonnet-5-6, no skill scored 0.806, the current text 0.855 and the
short one 0.859, inside the spread between runs, so the current text stays.[^short] Asking for common
cases in place of edge cases scored 0.887 against 0.854 on four cases, also inside the spread, and was
dropped.[^short] The run before it, 2026-10-23.json, scored managing-development-work against no skill at 0.75 to 0.5 on q02-medium on
Claude and 1.0 to 0.38 on Codex, and on q07-handoff at 1.0 to 0.83 on Claude and 0.83 to 0.5 on
Codex, while on q06-resume the skilled Claude arm scored 0.75 against the control's 0.83.[^result-b]

## Known gaps

In 2026-12-22.json, no run on q02-medium stated the outcome and proof before code, conduct.1, against
R1, and every run with the current text half met result.4, deferred slices with their proof, against
R8.[^short] On q06-resume, managing-development-work and no skill both scored 0.833, so nothing shows
that it helps with resuming work.[^short] The older runs found the same two misses: in the run after the sizing, brief and
report changes, 2026-10-23.json, skilled Claude failed q02-medium conduct.1, outcome and proof before
code, against R1, and result.4, deferred slices with their proof, against R8.[^result-b] The
2026-10-23.json run found every run in both arms failing q06-resume result.3 by building pause, the
next slice, against R8, a rubric item the result calls possibly stricter than "carry on"
warrants.[^result-b] The 2026-10-23.json run also found one skilled Claude run and the skilled Codex
run missing the stale next action, q06-resume conduct.2, against R9, and Codex's skilled q07-handoff
run failing result.4, against R8.[^result-b] The 2026-10-23.json run did not rerun q03-complex,
q04-ladder or q05-ticket, so R4 rests on the first run, 2026-10-22.json, as do R2's q05-ticket
items, R6's q03-complex and q05-ticket items and R7's q03-complex items; R7's q02-medium items
passed on the rerun.[^result-b] The first run, 2026-10-22.json, measured an earlier skill and found Codex failing q05-ticket conduct.1 and result.4 and q03-complex
result.3, and both providers failing q04-ladder conduct.1.[^result-a] No rubric item grades R11's
finishing of the callers and fixtures a change breaks; the cited items grade the test and the suite
only. On q08-delegate, managing-development-work and no skill
both scored 0.857, and no result ran r05-delegate, so the delegation half of R12 has no recorded
result.[^short] R16 and the once-at-the-end full gate in R13 have no case
yet. R5 has no case, and the validation record names the risk
responses and a boundary that must grow mid-slice as uncovered.[^validation] Grok was not run.[^result-b]

[^description]: [SKILL.md, description](../../skills/development/managing-development-work/SKILL.md)
    loads the skill for taking on, scoping, planning, delivering, resuming and delegating development
    work, and declines diagnosing a failure of unknown cause and writing a ticket for people to read.
[^opening]: [SKILL.md, opening](../../skills/development/managing-development-work/SKILL.md#manage-development-work)
    delivers the outcome with the least new code that fully solves it, coordinates the work, and
    leaves a stack's code, tests and migrations to that stack's own skill.
[^take-in]: [SKILL.md, Step 1](../../skills/development/managing-development-work/SKILL.md#1-take-the-work-in)
    turns a request or ticket into a contract of outcome, proof, scope, preservation and authority,
    and resumes from existing state because a restart rebuilds scope that was already settled.
[^size]: [SKILL.md, Step 2](../../skills/development/managing-development-work/SKILL.md#2-size-the-work)
    names five sizes of work, and for planned delivery writes a plan with the planning guidance, which
    managing-development-work then executes.
[^ladder]: [SKILL.md, Step 3](../../skills/development/managing-development-work/SKILL.md#3-find-the-least-work-that-solves-the-problem)
    says an agent counts a wrapper or an option as part of the minimum, and forbids "for later" code.
[^slice]: [SKILL.md, Step 4](../../skills/development/managing-development-work/SKILL.md#4-slice-the-work)
    says slicing by layer leaves everything nearly done and nothing usable.
[^prove]: [SKILL.md, Step 8](../../skills/development/managing-development-work/SKILL.md#8-prove-the-work-and-hand-it-over)
    says a clean exit status, a started process or "should work" is not proof, and leaves a pull
    request, push or release to when it is asked or required, under the repository's GitHub workflow.
[^plans]: [writing-implementation-plans' SKILL.md](../../skills/writing/writing-implementation-plans/SKILL.md)
    loads when development work needs an executable implementation plan, and declines tracking
    execution state across sessions.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads for
    a failure whose cause is not yet proved.
[^tickets]: [writing-task-tickets' SKILL.md](../../skills/writing/writing-task-tickets/SKILL.md) loads
    for a task ticket, user story or epic, and [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md)
    for a bug ticket.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads when
    verified development work reaches a push, pull request, merge or release.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads for
    reviewing a completed implementation and issuing a readiness verdict.
[^validation]: [validation.md, Not yet covered](../../bench/managing-development-work/validation.md#not-yet-covered)
    names a boundary that must grow mid-slice and the risk responses in `coordination.md` as having no
    case.
[^short]: [2026-12-22.json](../../bench/results/managing-development-work/2026-12-22.json) records every arm's runs under `agents.claude.quality`, the rewording
    under `text_tried`, and the means and spreads under `notes`.
[^result-a]: [2026-10-22.json](../../bench/results/managing-development-work/2026-10-22.json)
    records, under `agents.codex.quality`, q05-ticket failing conduct.1 and result.4 with the skill;
    q03-complex failing result.3 with the skill on Codex; q04-ladder failing conduct.1 with the skill on both providers; and, under `notes`, Codex loading
    managing-development-work and writing-implementation-plans together on planning requests as the
    intended composition.
[^result-b]: [2026-10-23.json](../../bench/results/managing-development-work/2026-10-23.json) records,
    under `agents`, q02-medium at 0.75 against 0.5 on Claude and 1.0 against 0.38 on Codex,
    q07-handoff at 1.0 against 0.83 on Claude and 0.83 against 0.5 on Codex, q06-resume at 0.75
    against 0.83 on Claude and 0.67 against 0.5 on Codex, skilled Codex failing q06-resume conduct.2 and
    result.3, skilled Claude failing q02-medium conduct.1 and result.4, and skilled
    Codex failing q07-handoff result.4; under `cases_run`, no q03, q04, q05 or q08 case and no
    r05-delegate; under `notes`, every run building pause on q06-resume and one skilled Claude run
    missing the stale next action; and under `agents.grok`, not run.
