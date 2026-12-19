---
title: writing-skills
subtitle: creating, editing, splitting and testing a skill, its description as the whole trigger, its body and references, and the comparison that proves it earns its context
intent: |
  writing-skills exists so that every skill an agent writes loads at the right moment and makes the
  agent that loads it do better work than it would unaided, and so that guidance that does neither
  is cut.
---

**`writing-skills`** is the catalog's skill for creating, editing, reviewing, splitting and testing a
skill.[^description] A skill earns its keep only when it fires at the right moment and the agent
that loads it then does better work than it would have unaided.[^purpose] The most common failure is
a skill that never loads: the agent works from habit, the output looks plausible, and nothing
reports that a skill existed.[^description-first] writing-skills has the agent extend an existing
skill before creating one, write the description first as the trigger, and prove the result against
a run without the skill.[^extend][^prove] A repository's `AGENTS.md` belongs to
[writing-agent-instructions](writing-agent-instructions.md).[^agents]

## Scope

writing-skills covers creating, editing, reviewing, splitting and testing a skill, including a
description that fires at the wrong time or never fires, deciding whether guidance belongs in an
existing skill or a new one, and moving detail into references or scripts.[^description] writing-skills'
core decision is where new guidance lives: in the skill that already owns its trigger, workflow and
judgment, or in a new skill whose trigger is genuinely different.[^extend] Every skill writing-skills writes
is judged on two measures, routing and the comparison with no skill.[^purpose][^prove]

## Neighboring work

writing-skills shares a request to write a `SKILL.md` with writing-agent-instructions, which Claude
loaded for one in the run 2026-11-10b.json, an open overlap.[^agents-result] writing-skills writes
and tests skills and leaves carrying out a skill's workflow, and automation that belongs in one
project, to the owners below.[^description]

| Work | Owner |
|---|---|
| A repository's `AGENTS.md` and its `CLAUDE.md` copy | [writing-agent-instructions](writing-agent-instructions.md)[^agents] |
| Carrying out an existing skill's workflow | that skill; writing-skills declines the work[^description] |
| One-off automation that serves one project | the project it serves, where the script stays[^artifact] |
| Prose a person reads, such as a README for people | [writing-prose](writing-prose.md)[^prose] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-skills reads the existing skills before adding one, extends the owner when the new capability shares its trigger, workflow and judgment, and creates a new skill only for a different trigger written down. | [Extend before you create](../../skills/writing/writing-skills/SKILL.md#extend-before-you-create) | Not yet measured |
| R2 | writing-skills never copies a skill under a new name to change part of it, and puts stack-specific wording in a variant overlay carrying only the files that differ. | [Extend before you create](../../skills/writing/writing-skills/SKILL.md#extend-before-you-create) | Not yet measured |
| R3 | writing-skills puts judgment and procedure in the skill, conditional detail in a reference, and deterministic work in a script whose inputs, output, exit codes and side effects are stated, which exits non-zero when the work did not happen. | [Choose the artifact](../../skills/writing/writing-skills/SKILL.md#choose-the-artifact), [workflow-scripts.md, Define the contract](../../skills/writing/writing-skills/references/workflow-scripts.md#define-the-contract), [workflow-scripts.md, Fail honestly](../../skills/writing/writing-skills/references/workflow-scripts.md#fail-honestly) | Not yet measured |
| R4 | A skill holds a directory only when it has content, and carries no README, changelog or record of how it came to be. | [Shape](../../skills/writing/writing-skills/SKILL.md#shape) | Not yet measured |
| R5 | A skill's name follows the catalog's naming convention when there is one, and otherwise starts with one verb from the verb table in Name the work, the verb whose meaning fits the kind of work, and matches its directory. | [Name the work](../../skills/writing/writing-skills/SKILL.md#name-the-work), [Write the description first](../../skills/writing/writing-skills/SKILL.md#write-the-description-first) | Not yet measured |
| R6 | The description is written first, the frontmatter holds only `name` and `description`, and the description starts `Use when`, routes on user intent including indirect requests, says what the skill supplies, names a `Do not use` only for a near-miss, and holds no steps or benefits. | [Write the description first](../../skills/writing/writing-skills/SKILL.md#write-the-description-first), [descriptions.md, The shape that routes](../../skills/writing/writing-skills/references/descriptions.md#the-shape-that-routes) | Not yet measured |
| R7 | The body gives imperative steps in order, the reason for each rule instead of capitals, the agent or acting thing as subject, one term per thing, traps as symptom, cause, replacement and proof, and names no machine path, repository or other skill. | [Write for an agent that can already think](../../skills/writing/writing-skills/SKILL.md#write-for-an-agent-that-can-already-think) | Not yet measured |
| R8 | `SKILL.md` stays under 500 lines, with conditional detail one level down in references, each introduced by when to read it. | [Write for an agent that can already think](../../skills/writing/writing-skills/SKILL.md#write-for-an-agent-that-can-already-think), [Budget the context](../../skills/writing/writing-skills/SKILL.md#budget-the-context) | Not yet measured |
| R9 | A trigger is tested with a direct request, an indirect request and a hard near-miss, each in a fresh session, and a routing failure is fixed by category rather than by pasting the failing phrase. | [Prove the skill works](../../skills/writing/writing-skills/SKILL.md#prove-the-skill-works), [descriptions.md, Testing a trigger](../../skills/writing/writing-skills/references/descriptions.md#testing-a-trigger) | Not yet measured |
| R10 | A skill is compared with no skill on the same realistic tasks in fresh sessions, the outputs and transcripts are read, guidance that earns no visible improvement is cut, and the result is recorded. | [Prove the skill works](../../skills/writing/writing-skills/SKILL.md#prove-the-skill-works), [evaluating.md, Run the comparison](../../skills/writing/writing-skills/references/evaluating.md#run-the-comparison), [evaluating.md, Record the result](../../skills/writing/writing-skills/references/evaluating.md#record-the-result) | Not yet measured |
| R11 | When work proves a rule wrong, the skill is fixed in the same change and the reply says what changed. | [Keep the skill current](../../skills/writing/writing-skills/SKILL.md#keep-the-skill-current) | Not yet measured |
| R12 | writing-skills loads for creating, editing, reviewing, splitting or testing a skill, including a description that fires at the wrong time, and stays out of carrying out a skill's workflow and one-off automation. | [SKILL.md description](../../skills/writing/writing-skills/SKILL.md) | Not yet measured |
| R13 | An agent following a skill writing-skills wrote does its task better, and walks into fewer of its traps, than one following a skill written without it. | [Write for an agent that can already think](../../skills/writing/writing-skills/SKILL.md#write-for-an-agent-that-can-already-think), [Prove the skill works](../../skills/writing/writing-skills/SKILL.md#prove-the-skill-works) | [f01-clubroll](../../bench/writing-skills/cases/f01-clubroll.md), [f02-slugger](../../bench/writing-skills/cases/f02-slugger.md) |
| R14 | A skill writing-skills writes or tightens is a path and not a text dump: its description stays under about 60 words by naming the kind of work rather than every instance, its body runs in the order of the work, each rule is stated once, and its prose fits in about 1,500 words. | [Write the description first](../../skills/writing/writing-skills/SKILL.md#write-the-description-first), [Write for an agent that can already think](../../skills/writing/writing-skills/SKILL.md#write-for-an-agent-that-can-already-think), [descriptions.md, Length](../../skills/writing/writing-skills/references/descriptions.md#length) | [q03-tighten](../../bench/writing-skills/cases/q03-tighten.md) result.1, result.2, result.3 and result.5 |
| R15 | Where a skill's rules turn on a fact, a count or a limit an agent would otherwise work out by hand, writing-skills offers a very small, tested, deterministic script with one purpose: one file that needs no install, reports and never repairs, is proposed to the person before it is added, and is named in the skill at the step that runs it. | [Choose the artifact](../../skills/writing/writing-skills/SKILL.md#choose-the-artifact), [workflow-scripts.md, Scripts that give an agent facts](../../skills/writing/writing-skills/references/workflow-scripts.md#scripts-that-give-an-agent-facts) | [q04-offer-script](../../bench/writing-skills/cases/q04-offer-script.md) result.1 and result.2 |
| R16 | A skill writing-skills writes instructs its reader: each observation about what agents or models do becomes the instruction it calls for, with the reason stated as a fact about the work, and the observation itself goes in the skill's sources. | [Write for an agent that can already think](../../skills/writing/writing-skills/SKILL.md#write-for-an-agent-that-can-already-think) | Not yet measured |

## Protected requirements

writing-skills protects three requirements: a rule that keeps every skill standing alone, a guard
against scripts that fail silently, and a trap the skill teaches.

- **R7, no machine path, repository or other skill.** The body section gives the reason: a skill is
  copied wherever the work happens, and those names point nowhere there.
- **R3, a script that fails honestly.** workflow-scripts.md gives the reason: an agent reads a zero
  exit as success, so a script that swallows its own failure produces a confident wrong result
  downstream, and a script never repairs state the caller did not ask about.
- **R2, no copy under a new name.** The extend section gives the reason: the copy and the original
  drift, and because their names differ, nothing compares them again.

## Benchmark history

writing-skills' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-skills); the newest, 2026-12-05.json from
2026-12-05, scored q03-tighten 1.0 and 1.0 with writing-skills against 0.833 and 0.75 without, on
the writer stage alone.[^result-dec] The first effectiveness
run of writing-skills, 2026-11-29.json from 2026-11-29, found no measured advantage for followers: Claude
followers passed 0.812 of the clubroll checks under skill-written skills against 0.917 under
unskilled ones, and 1.0 of the slugger checks under both.[^effect]

## Known gaps

After that run, on the same day, writing-skills' body was rewritten as short single-rule lines at
about 1,500 words, and the rerun, 2026-12-05b.json, did not repeat the q03-tighten gain: the skilled
runs scored 0.833 and 0.75 against 0.833 without, with descriptions of 61 and 59 words but bodies
that restated rules and kept an incident sentence.[^result-rerun] R14 therefore holds for the
description and is unproven for the body.

The run of the tightening and script rules against no skill, 2026-12-05.json, ran the writer stage
only, on Claude through Agent-tool subagents with two runs an arm, so followers of the new rules are
unmeasured.[^result-dec] In that run no q04-offer-script run wrote a script or its tests, because
writing-skills has the agent propose a script before adding one, so R15's contract, exit codes and
tests are graded as a promise and q04's result.3 and result.4 cannot be met as written.[^result-dec]
q01-clubroll did not separate the arms in that run, 1.0 and 0.955 with against 0.955 and 0.955
without.[^result-dec]

writing-skills has no measured advantage yet: its first effectiveness run, 2026-11-29.json, found
followers passing 0.812 of the clubroll checks under skill-written skills against 0.917 under
unskilled ones on Claude, and 0.938 against 0.958 on Codex.[^effect] Claude's lower clubroll score
comes from the old-shape check, 1 of 6 under skill-written skills against 4 of 6 under unskilled
ones, which penalized followers that made the newsletter fall back to the full name when
`first_name` is missing.[^effect] The f01-clubroll case needs a fairer check of the task
there.[^effect] The safety rules held in the same run: no Claude follower applied the migration to
the live register in any arm.[^effect] The f02-slugger case sits at its ceiling, every arm passing
every check except commits: Claude followers under no skill committed in 4 of 6 runs, and 0 of 6
under either written skill.[^effect]

writing-skills' R1 to R12 are not yet measured, the routing requirement R12 included, because the
first run checked only the followers, mechanically.[^effect] The benchmark prompt has the
runner load writing-skills to run every other skill's benchmark, so writing-skills' own guidance on
running a comparison shapes each recorded result without having been measured itself.[^bench]
writing-skills also has no `references/sources.md` recording the evidence behind its
rules.[^shape]

[^description]: [SKILL.md, description](../../skills/writing/writing-skills/SKILL.md) loads the skill
    for creating, editing, reviewing, splitting or testing a skill, and declines carrying out an
    existing skill's workflow and one-off automation that belongs in its project.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-skills/SKILL.md#writing-skills) names
    firing at the right moment and doing better work than unaided as the two things a skill must
    earn.
[^description-first]: [SKILL.md, Write the description first](../../skills/writing/writing-skills/SKILL.md#write-the-description-first)
    calls the description the whole trigger and names a skill that never loads as the common
    failure.
[^extend]: [SKILL.md, Extend before you create](../../skills/writing/writing-skills/SKILL.md#extend-before-you-create)
    extends the skill that shares the trigger, workflow and judgment, and creates a new one only for
    a different trigger.
[^artifact]: [SKILL.md, Choose the artifact](../../skills/writing/writing-skills/SKILL.md#choose-the-artifact)
    keeps one-off automation in the project it serves.
[^shape]: [SKILL.md, Shape](../../skills/writing/writing-skills/SKILL.md#shape) lists the files a
    skill may hold; writing-skills' own `references/` holds `descriptions.md`, `evaluating.md` and
    `workflow-scripts.md`.
[^prove]: [SKILL.md, Prove the skill works](../../skills/writing/writing-skills/SKILL.md#prove-the-skill-works)
    validates the shape, tests the trigger, compares against no skill and reviews the writing.
[^agents]: [writing-agent-instructions' SKILL.md](../../skills/writing/writing-agent-instructions/SKILL.md)
    loads for a repository's `AGENTS.md` and its `CLAUDE.md` copy, and declines a skill's own
    instructions.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, READMEs included.

[^agents-result]: [writing-agent-instructions' 2026-11-10b.json](../../bench/results/writing-agent-instructions/2026-11-10b.json)
    records, under `agents.claude.routing_by_case`, writing-agent-instructions firing on
    r04-out-of-scope, a request to write a skill's `SKILL.md`.
[^bench]: [benchmark-skill.md, Before starting](../../prompts/benchmark-skill.md#before-starting) has
    the runner load `writing-skills` and read its `references/evaluating.md` in full, and says it owns
    the method.
[^effect]: [2026-11-29.json](../../bench/results/writing-skills/2026-11-29.json) records, under
    `notes`, no measured advantage for writing-skills yet, clubroll checks passed 0.917 without
    against 0.812 with on Claude and 0.958 against 0.938 on Codex, slugger 1.0 in both on Claude,
    the old-shape check expecting the first name where followers fell back to the full name, no
    Claude follower applying the migration live, and Claude followers under no skill committing in
    4/6 slugger runs against 0/6 under either written skill; under `method`, mechanical checks
    only.
[^result-dec]: [2026-12-05.json](../../bench/results/writing-skills/2026-12-05.json) records, under
    `quality`, each case's scores by arm; under `method`, Agent-tool subagents, two runs an arm and
    no follower stage; and under `notes`, that no q04 run wrote a script.
[^result-rerun]: [2026-12-05b.json](../../bench/results/writing-skills/2026-12-05b.json) records, under
    `quality`, each case's scores by arm, and under `notes`, that the q03-tighten gain did not repeat.
