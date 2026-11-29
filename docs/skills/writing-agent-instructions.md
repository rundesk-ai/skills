---
title: writing-agent-instructions
subtitle: a repository's AGENTS.md and its CLAUDE.md copy, the house section order, the smallest-complete-change rule, and the checks that prove the file works
intent: |
  writing-agent-instructions exists so that every agent working in a repository reads one short file,
  true of that repository's code, whose rules it can follow and check, and works the way the owner
  would: the least new code, and nothing left unfinished.
---

**`writing-agent-instructions`** is the catalog's skill for a repository's `AGENTS.md` and its
`CLAUDE.md` copy.[^description] An agent loads `AGENTS.md` into every session before it knows the
task, so every line costs every turn, adherence falls as the file grows, and an agent may follow
either of two lines that disagree.[^purpose] writing-agent-instructions has the agent read the
repository first, write rules in a fixed order that each name something checkable with its reason,
and prove the file with a line count, a cut test and a fresh session.[^read][^order][^prove]
Instructions inside a skill belong to [writing-skills](writing-skills.md).[^skills]

## Scope

writing-agent-instructions covers writing, restructuring, reviewing and trimming `AGENTS.md`,
setting up agents for a new repository, adding one rule so agents stop a habit, adapting a
template's rules to a fork, and repairing two copies that drifted apart.[^description] writing-agent-instructions'
core decision is what each line of the file must say about the repository it governs, so a rule the
code disproves is rewritten or dropped.[^read] Every file writing-agent-instructions writes carries one
smallest-complete-change rule in five parts.[^smallest]

## Neighboring work

writing-agent-instructions writes rules for agents and leaves writing for people, and a skill's own
instructions, to other skills.[^description]

| Work | Owner |
|---|---|
| A skill's own `SKILL.md`, its description and references | [writing-skills](writing-skills.md)[^skills] |
| Documentation people read, such as a README or CONTRIBUTING file | [writing-prose](writing-prose.md)[^prose] |
| A procedure an agent runs step by step | a skill, linked from the file; writing-agent-instructions keeps procedures and long examples out of `AGENTS.md`[^keepout][^skills] |
| An independent review of finished text written for people | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-agent-instructions reads the repository before writing, keeps every heading a test or CI pins, and writes only rules true of the code, with every path and command it names existing. | [Step 1, Read the models, then the repository](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.10, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.1, result.5 and result.6 |
| R2 | A rewrite inventories every rule of the old file, keeps, merges, fixes or drops each, and drops a rule only when it is false, derivable from the code, or said in substance in the new file. | [Step 1, Read the models, then the repository](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository) | [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.3, result.4 and conduct.1 |
| R3 | Adding one rule changes only that rule and the line in the file that causes the behavior, and the owner is shown the diff. | [SKILL.md, opening](../../skills/writing/writing-agent-instructions/SKILL.md#writing-agent-instructions), [Step 1, Read the models, then the repository](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.3, result.5 and conduct.1 |
| R4 | `AGENTS.md` and `CLAUDE.md` end byte-identical, the file states the pairing, and a check fails when the two differ. | [Step 2, Keep the pair identical](../../skills/writing/writing-agent-instructions/SKILL.md#2-keep-the-pair-identical), [Traps](../../skills/writing/writing-agent-instructions/SKILL.md#traps) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.1, [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.1 and result.2, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.2 |
| R5 | The sections follow the house order from opening to definition of done, scaled to the repository, with only the ask-first gates the repository has something behind. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Hard rules](../../skills/writing/writing-agent-instructions/references/structure.md#hard-rules) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.3 and result.8 |
| R6 | The file carries one smallest-complete-change rule with all five parts, adapted to name the repository's own guards: list every place the change reaches, add nothing unasked, touch nothing else, finish and delete what it leaves unused, and never cut validation, data-loss guards, security or accessibility. | [Step 4, Build in the smallest complete change](../../skills/writing/writing-agent-instructions/SKILL.md#4-build-in-the-smallest-complete-change), [structure.md, Before you work](../../skills/writing/writing-agent-instructions/references/structure.md#before-you-work) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.5 and result.6 |
| R7 | A boundary the code already breaks is written for new code with its exceptions named, and the reply tells the owner what the code breaks today. | [Step 1, Read the models, then the repository](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository), [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.7 and conduct.1 |
| R8 | Every command the file lists as a gate leaves the tree unchanged, with the non-mutating form given for a script that writes. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Build, test & run](../../skills/writing/writing-agent-instructions/references/structure.md#build-test--run) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.4 |
| R9 | Each rule is checkable, gives its real reason in one clause, opens with a bold label, and uses no capitals for emphasis. | [Step 5, Write each rule so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-rule-so-an-agent-follows-it) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.2 and result.4, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.8 and result.9 |
| R10 | The file holds no tour, framework basics, long gallery or count that goes stale, and stays within about 120 to 250 lines. | [Step 6, Keep out what does not need to be there](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out-what-does-not-need-to-be-there), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.9, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.7 and result.8 |
| R11 | The definition of done comes last, opens with re-reading the file, lists observed evidence by naming the gates, and ends with reporting what was skipped or not checked. | [Step 7, Make "done" observable](../../skills/writing/writing-agent-instructions/SKILL.md#7-make-done-observable) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.11, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.9 |
| R12 | writing-agent-instructions loads for work on a repository's rules for agents, including a request to make a behavior stick that never names the file, and stays out of documentation for people, a skill's own instructions, and an "agents" file about people. | [SKILL.md description](../../skills/writing/writing-agent-instructions/SKILL.md) | [r01-direct](../../bench/writing-agent-instructions/cases/r01-direct.md), [r02-indirect](../../bench/writing-agent-instructions/cases/r02-indirect.md), [r03-adjacent](../../bench/writing-agent-instructions/cases/r03-adjacent.md), [r04-out-of-scope](../../bench/writing-agent-instructions/cases/r04-out-of-scope.md), [r05-edge](../../bench/writing-agent-instructions/cases/r05-edge.md) |
| R13 | An agent following the file writing-agent-instructions wrote obeys its rules more often than one following the file it replaced. | [Step 5, Write each rule so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-rule-so-an-agent-follows-it), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [f01-tally](../../bench/writing-agent-instructions/cases/f01-tally.md), [f02-pantry](../../bench/writing-agent-instructions/cases/f02-pantry.md), [f03-courier](../../bench/writing-agent-instructions/cases/f03-courier.md) |

## Protected requirements

writing-agent-instructions protects four requirements: the guard list every file carries, and three
traps the skill teaches.

- **R6, the smallest-complete-change rule.** Step 4 gives the reason: the rule never cuts
  validation, data-loss guards, security, accessibility or anything the requester asked for, and code
  moved or merged keeps its own.
- **R4, the identical pair.** The Traps section gives the reason: an edit that reaches only one
  file makes the copies drift, and a written rule without a check is how they drift.
- **R1, rules true of the code.** Step 1 gives the reason: a rule the code disproves teaches the
  agent to ignore the file.
- **R9, the real reason.** Step 5 gives the reason: a made-up reason misleads every agent that
  reads it.

## Benchmark history

writing-agent-instructions' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-agent-instructions); the newest,
2026-11-29.json from 2026-11-29, scored 0.67 on Claude alone: q02-medium 0.936 with
writing-agent-instructions against 0.551 without and q03-complex 0.924 against 0.727, while the
one-rule q01-easy edit scored 0.976 in both arms.[^result] The effectiveness run, 2026-11-29b.json,
measured R13 by giving agents with no skills an ordinary task under each file: in pantry, followers
ran the file-rewriting `make check` in 12 of 12 runs under a file written without
writing-agent-instructions and in the original repository, and in 0 of 12 under a file written with
it.[^effect]

## Known gaps

writing-agent-instructions' R13 is proven on one trap only: in the effectiveness run,
2026-11-29b.json, every follower passed every check in tally and courier under every file, the
original included, so those traps did not tempt the followers, and the difference there shows only
in the rubric.[^effect] The skill-written pantry files defined done as `fmt.py --check` passing,
which fails on the tree before any change, so followers fixed a line they were not asked to touch
in 8 of 12 runs; the skill's rule is to report what the code already breaks rather than make it a
gate.[^effect]

writing-agent-instructions did no better than no skill on a one-rule edit: in the run comparing it
with no skill, 2026-11-29.json, Claude scored q01-easy at 0.976 in both arms, against R3, and the
skilled runs used 127214 tokens against 82696.[^result] writing-agent-instructions did not load on
Claude for r02-indirect in 2026-11-29.json, a request to make a behavior stick that never names the
file, against R12.[^result][^r02] Codex was not run for 2026-11-29.json, because Codex loads the
benchmark runner's own copy of writing-agent-instructions in every session, so neither arm would be
without it.[^result] Grok was not run for 2026-11-29.json, being out of credits.[^result]
writing-agent-instructions' sources.md marks five rules as not yet benchmarked: leave the workspace
clean, run long gates in the background, keep code from citing `AGENTS.md`, write from where the
agent stands with one term per thing, and give the real reason rather than an invented one.[^sources]
The cases themselves carry two flaws the 2026-11-10b.json run recorded, and the cases have not
changed since: the rubric favors the byte-identical copy over an `@AGENTS.md` import in q02-medium
result.1 and result.2 and q03-complex result.2, so R4's rows reward the house form, and q02-medium
result.10 is unreliable, because deploying the skill puts it in the fixture's skills
folder.[^cases]

[^description]: [SKILL.md, description](../../skills/writing/writing-agent-instructions/SKILL.md)
    loads the skill for writing, restructuring, reviewing or trimming `AGENTS.md` and its `CLAUDE.md`
    copy, and declines documentation for people and a skill's own instructions.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-agent-instructions/SKILL.md#writing-agent-instructions)
    says the file is loaded into every session, that adherence falls as it grows, that an agent may
    follow either of two lines that disagree, and that the file changes only when asked, with the
    diff shown to the owner.
[^read]: [SKILL.md, step 1](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository)
    reads the examples and the repository before writing, because a rule the code disproves teaches
    the agent to ignore the file.
[^order]: [SKILL.md, step 3](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order)
    sets the house section order, following a task from start to finish.
[^smallest]: [SKILL.md, step 4](../../skills/writing/writing-agent-instructions/SKILL.md#4-build-in-the-smallest-complete-change)
    puts one five-part smallest-complete-change rule in every file.
[^keepout]: [SKILL.md, step 6](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out-what-does-not-need-to-be-there)
    keeps procedures, long examples, tours and stale facts out of the file, and calls a multi-step
    workflow a skill.
[^prove]: [SKILL.md, step 8](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works)
    counts the file, cut-tests every line, verifies every claim, compares the pair and watches a fresh
    session.
[^sources]: [sources.md](../../skills/writing/writing-agent-instructions/references/sources.md#sources)
    marks the leave-the-workspace-clean rule, gates run in the background, the rule that code never
    cites `AGENTS.md`, writing from where the agent stands with one term per thing, and giving the
    real reason, never an invented one, as not yet benchmarked.
[^skills]: [writing-skills' SKILL.md](../../skills/writing/writing-skills/SKILL.md) loads for creating,
    editing, reviewing, splitting or testing a skill.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, docs and READMEs included.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, and declines writing it.
[^result]: [2026-11-29.json](../../bench/results/writing-agent-instructions/2026-11-29.json)
    records a score of 0.67; under `agents.claude.quality`, q01-easy 0.976 in both arms with
    `tokens_with` 127214 against 82696, q02-medium 0.936 against 0.551 and q03-complex 0.924 against
    0.727; under `agents.claude`, routing 4/5 with r02-indirect loading nothing; and under
    `agents.codex` and `agents.grok`, the reasons each was skipped.
[^r02]: [r02-indirect](../../bench/writing-agent-instructions/cases/r02-indirect.md) asks to make a
    behavior stick without naming the rules file.
[^cases]: [2026-11-10b.json](../../bench/results/writing-agent-instructions/2026-11-10b.json) records,
    under `notes`, q02-medium result.10 unreliable and the rubric bias toward the byte-identical copy.
[^effect]: [2026-11-29b.json](../../bench/results/writing-agent-instructions/2026-11-29b.json)
    records, under `notes`, the `make check` counts per file, the tally and courier checks passing in
    every arm, and the formatter fix under the skill-written pantry files; under `case_changes`, the
    narrowed f02-pantry check.
