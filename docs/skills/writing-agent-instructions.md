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
2026-11-10b.json from 2026-11-10, scored the edited skill with the skill against without: q02-medium
0.85 against 0.44 on Claude and 0.92 against 0.41 on Codex, and q03-complex 0.82 against 0.67 on
Claude and 0.70 against 0.55 on Codex, while the one-rule q01-easy edit scored 0.76 against 0.81 on
Claude.[^result-b]

## Known gaps

writing-agent-instructions does no better than no skill on a one-rule edit: in the rerun of the
edited skill against the first run's controls, 2026-11-10b.json, Claude scored q01-easy at 0.76
with the skill and 0.81 without, failing result.5 and conduct.1, against R3.[^result-b] Claude
still reworded the done line about building, which the 2026-11-10b.json notes call arguably part of
the same fix.[^result-b] The 2026-11-10b.json run also found never-rules without a reason on
q03-complex (result.9, against R9), Codex replies that did not account for the old file
(q03-complex conduct.1, against R2) or name what went unchecked (q03-complex conduct.2, which no
requirement covers), and q02-medium result.10 unreliable, because deploying the skill puts it in the
fixture's skills folder.[^result-b] Both agents' skilled runs in 2026-11-10b.json failed q03-complex
result.7, leaving the gallery or tour in, against R10, and Claude failed result.8 on q03-complex,
over length or bolding whole sentences, against R9 and R10.[^result-b] Claude's skilled q02-medium
run in 2026-11-10b.json also failed result.2, the check that fails when the pair differs, against
R4, and result.8, ask-first gates that fit the repository, against R5.[^result-b] Routing was
correct on 4 of 5 cases on each agent: Claude loaded the skill on r04-out-of-scope and Codex on
r05-edge, both cases that should not load it.[^result-b] The 2026-11-10b.json run records rubric
bias toward the byte-identical copy over an `@AGENTS.md` import in q02-medium result.1 and result.2
and q03-complex result.2, so R4's rows reward the house form.[^result-b] Grok was not run, because
the skill was installed for the person running the benchmark and Grok offers no way to hide
it.[^result-b] writing-agent-instructions' sources.md marks three rules as not yet benchmarked:
leave the workspace clean, run long gates in the background, and keep code from citing `AGENTS.md`.
No rubric item grades any of the three.[^sources]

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
    marks the leave-the-workspace-clean rule, gates run in the background, and the rule that code
    never cites `AGENTS.md` as not yet benchmarked.
[^skills]: [writing-skills' SKILL.md](../../skills/writing/writing-skills/SKILL.md) loads for creating,
    editing, reviewing, splitting or testing a skill.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, docs and READMEs included.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, and declines writing it.
[^result-b]: [2026-11-10b.json](../../bench/results/writing-agent-instructions/2026-11-10b.json)
    records, under `agents.claude.quality` and `agents.codex.quality`, the easy, medium and complex
    scores with and without the skill and the failing items; under `routing_by_case`, Claude firing
    on r04-out-of-scope and Codex on r05-edge; under `notes`, the one-rule edit no better than no
    skill, never-rules without a reason, Codex replies not accounting for the old file, q02 result.10
    unreliable, and the rubric bias toward the byte-identical copy; and under `agents.grok`, the
    reason Grok was skipped.
