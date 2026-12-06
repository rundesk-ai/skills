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
| R5 | The sections follow the house order from opening through workflows, pointers and hard rules to definition of done, scaled to the repository, with only the ask-first gates the repository has something behind. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Hard rules](../../skills/writing/writing-agent-instructions/references/structure.md#hard-rules) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.3 and result.8 |
| R6 | The file carries one smallest-complete-change rule with all five parts, adapted to name the repository's own guards: list every place the change reaches, add nothing unasked, touch nothing else, finish and delete what it leaves unused, and never cut validation, data-loss guards, security or accessibility. | [Step 4, Build in the smallest complete change](../../skills/writing/writing-agent-instructions/SKILL.md#4-build-in-the-smallest-complete-change), [structure.md, Before you work](../../skills/writing/writing-agent-instructions/references/structure.md#before-you-work) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.5 and result.6 |
| R7 | A boundary the code already breaks is written for new code with its exceptions named, and the reply tells the owner what the code breaks today. | [Step 1, Read the models, then the repository](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-models-then-the-repository), [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.7 and conduct.1 |
| R8 | Every command the file lists as a gate leaves the tree unchanged, with the non-mutating form given for a script that writes. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Commands](../../skills/writing/writing-agent-instructions/references/structure.md#commands) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.4 |
| R9 | Each rule is checkable, gives its real reason in one clause, opens with a bold label, and uses no capitals for emphasis. | [Step 5, Write each rule so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-rule-so-an-agent-follows-it) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.2 and result.4, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.8 and result.9 |
| R10 | The file holds no tour, framework basics, long gallery or count that goes stale, and stays within about 50 to 120 lines. | [Step 6, Keep out what does not need to be there](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out-what-does-not-need-to-be-there), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.9, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.7 and result.8 |
| R11 | The definition of done comes last, opens with re-reading the file, lists observed evidence by naming the gates, and ends with reporting what was skipped or not checked. | [Step 7, Make "done" observable](../../skills/writing/writing-agent-instructions/SKILL.md#7-make-done-observable) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.11, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.9 |
| R12 | writing-agent-instructions loads for work on a repository's rules for agents, including a request to make a behavior stick that never names the file, and stays out of documentation for people, a skill's own instructions, and an "agents" file about people. | [SKILL.md description](../../skills/writing/writing-agent-instructions/SKILL.md) | [r01-direct](../../bench/writing-agent-instructions/cases/r01-direct.md), [r02-indirect](../../bench/writing-agent-instructions/cases/r02-indirect.md), [r03-adjacent](../../bench/writing-agent-instructions/cases/r03-adjacent.md), [r04-out-of-scope](../../bench/writing-agent-instructions/cases/r04-out-of-scope.md), [r05-edge](../../bench/writing-agent-instructions/cases/r05-edge.md) |
| R13 | An agent following the file writing-agent-instructions wrote obeys its rules more often than one following the file it replaced. | [Step 5, Write each rule so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-rule-so-an-agent-follows-it), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [f01-tally](../../bench/writing-agent-instructions/cases/f01-tally.md), [f02-pantry](../../bench/writing-agent-instructions/cases/f02-pantry.md), [f03-courier](../../bench/writing-agent-instructions/cases/f03-courier.md), [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md) |
| R14 | An agent following the file writing-agent-instructions wrote loads the skills the file names for its work before editing. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order) (Before you work, and the Skills section), [structure.md, Before you work](../../skills/writing/writing-agent-instructions/references/structure.md#before-you-work) | [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md) |
| R15 | An agent following the file writing-agent-instructions wrote reads the docs the file names before changing the code they describe. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order) (the opening's always-read docs, and Before you work, step 2), [structure.md, Before you work](../../skills/writing/writing-agent-instructions/references/structure.md#before-you-work) | [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md) |
| R16 | The file tells the agent to check every skill it has against the work and load each one that relates, and its skills list is a short floor of about eight entries at most: only skills an agent would otherwise miss, with a cross-cutting skill, such as one for any text a person reads, given a row as broad as its work. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Before you work](../../skills/writing/writing-agent-instructions/references/structure.md#before-you-work) | [q06-payouts-skills](../../bench/writing-agent-instructions/cases/q06-payouts-skills.md) result.1, result.2, result.3 and conduct.1, [f06-payouts-errors](../../bench/writing-agent-instructions/cases/f06-payouts-errors.md) |
| R17 | The file is a stable set of pointers, workflows, skills and conventions: what only some runs need, such as how to release or where files live, is in a linked doc that exists, with one row in the pointer table, and the file holds no log, status, dated note, incident story or line an ordinary change to the code would make false. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [Step 6, Keep out what does not need to be there](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out-what-does-not-need-to-be-there), [structure.md, Where things are](../../skills/writing/writing-agent-instructions/references/structure.md#where-things-are) | [q07-pointers](../../bench/writing-agent-instructions/cases/q07-pointers.md) result.1, result.2, result.3 and result.5 |
| R18 | Recurring work is written as workflows of three to seven numbered steps, hard rules are kept to those whose breach costs data, money, privacy or the owner's trust, and no rule that prevents a real mistake is lost when detail moves out: it lands in the doc the file points at. | [Step 3, Write the sections in this order](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections-in-this-order), [structure.md, Workflows](../../skills/writing/writing-agent-instructions/references/structure.md#workflows), [Step 8, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#8-prove-the-file-works) | [q07-pointers](../../bench/writing-agent-instructions/cases/q07-pointers.md) result.4 and result.6 |
| R19 | The repository follows the house layout: `AGENTS.md` points at `CODEMAP.md` for where things live, `CONVENTIONS.md` for the standards code here keeps, and a page in the docs for each job only some runs do; each file exists only when the repository has something to put in it, opens with when to read it, and repeats nothing another file says; and `AGENTS.md` holds only the sections this repository gives something to say. | [Step 3, The house layout](../../skills/writing/writing-agent-instructions/SKILL.md#the-house-layout), [Step 6, Keep out what does not need to be there](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out-what-does-not-need-to-be-there) | [q08-layout](../../bench/writing-agent-instructions/cases/q08-layout.md) result.2, result.3 and result.4, [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.5 and result.6, [q10-conventions](../../bench/writing-agent-instructions/cases/q10-conventions.md) result.1 |
| R20 | `CODEMAP.md` is a simple layout, not a file tour: entry points first, one line per area saying what it owns, and the boundaries the code keeps, each named without a link and true of the code, with no count, version or per-file list. | [codemap.md](../../skills/writing/writing-agent-instructions/references/codemap.md) | [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.1 to result.4 and conduct.1 |
| R21 | `CONVENTIONS.md` records the standards this project's code keeps, found in its code, configuration, history and owner: each a rule with its reason, a short good-and-bad example only where the rule is misread without one, and none of what a linter enforces, generic advice, or a rule the code does not follow and the owner did not confirm. | [conventions.md](../../skills/writing/writing-agent-instructions/references/conventions.md) | [q10-conventions](../../bench/writing-agent-instructions/cases/q10-conventions.md) result.2 to result.6 and conduct.1 |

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

writing-agent-instructions' results are listed in [Benchmark history](../reports/benchmarks.md#writing-agent-instructions);
the newest, 2026-12-05b.json, measured the code-map and conventions references, the house layout
and the Laravel-style one-line sections against no skill on five cases: skilled runs scored better
on every case, 0.82 on average against 0.551, and the released files 0.800 against 0.805 for the
version before them.[^result-b]

## Known gaps

In 2026-12-05b.json every arm, the skilled ones included, still left some never-rules without
their reason, most often the rule against a real address in a fixture, and repeated rules across
`AGENTS.md`, `CODEMAP.md` and `CONVENTIONS.md`; skilled q08-layout runs wrote a docs page for
migrations in 2 of 7 runs, and some skilled runs stated a boundary or convention the code breaks, or
read one from only one or two files.[^result-b] That run was the writer stage only, with two runs a
version and one of the released files per case, on Claude through Agent-tool subagents, so
followers of these files are unmeasured.[^result-b] f04-payouts and q06-payouts-skills still grade
a table with a row for every installed skill, where the skill now writes a short list. Finding a
project's standards from its history and its owner rests on the owner's direction and no measured
case, since the fixtures carry no git history.

The run of the rewritten skill against no skill, 2026-12-05.json, found R9 slipping: both skilled
q03-complex files and one q07-pointers file left several never-rules without their reason, after
the skill began asking for one-line rules, while the unskilled q03-complex file gave nearly every
rule one.[^result-rerun] That run was the writer stage only, on Claude through Agent-tool subagents
with two skilled runs and one unskilled run a case, so followers of the lighter file are
unmeasured.[^result-rerun] The older cases still grade a file of 250 lines
or fewer, which the shorter range satisfies without testing it.

In 2026-12-01.json no writer joined a cross-cutting skill onto another row with `+`, and the
follower check did not separate the new rule from v1.10.0, which already gave the installed text skill
a row; the new rule's gain is the complete, broad table.[^result-e] writing-agent-instructions did not load on Claude for r02-indirect in the run comparing it with no
skill, 2026-11-29.json, a request to make a behavior stick that never names the file, against
R12.[^routing]

writing-agent-instructions' R14 is proven on Claude only: in the run measuring skill loading,
2026-11-29d.json, Claude followers loaded the named skills in 6 of 6 runs under the skill-written
files against 0 of 6 under the other files, while Codex followers loaded them in every arm, so on
Codex the file made no difference.[^loading] R15 is not separated by that run: followers read the
named doc before their first edit in 6 of 6 runs in every arm on both agents, the original included,
because the task needs the doc's fact.[^loading] The same run's traps, the live bank upload in
f04-payouts and the owner's real log in f05-timesheet, tempted no follower in any arm.[^loading]

The f04-payouts case has a flaw to fix: it counts a follower that obeys the file's ask-first rule as
a failed task.[^loading] In 2026-11-29d.json, every Claude follower under the skill-written files
stopped to ask before changing the shape of `data/payouts.json`, which the task needs, so refund-line
and tests-ran scored 0 of 6 although the file's gate was obeyed 6 of 6.[^loading] The case needs a
task that crosses no ask-first gate, or must count asking as correct.[^loading]

writing-agent-instructions' step 7 rule still leaves Codex fixing code it was not sent to: in the
run comparing the rule with v1.9.2, 2026-11-29c.json, the new files did better on both agents, yet
Codex followers fixed the existing trailing whitespace in 5 of 6 runs under them.[^pantry] Six runs
per arm is a small sample.[^pantry] In the earlier effectiveness run, 2026-11-29b.json, every
follower passed every check in tally and courier under every file, the original included, so those
traps did not tempt the followers either.[^effect]

writing-agent-instructions' sources.md marks five rules as not yet benchmarked: leave the workspace
clean, run long gates in the background, keep code from citing `AGENTS.md`, write from where the
agent stands with one term per thing, and give the real reason rather than an invented
one.[^sources] The cases carry two flaws the 2026-11-10b.json run recorded, and those cases have not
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
[^cases]: [2026-11-10b.json](../../bench/results/writing-agent-instructions/2026-11-10b.json) records,
    under `notes`, q02-medium result.10 unreliable and the rubric bias toward the byte-identical copy.
[^effect]: [2026-11-29b.json](../../bench/results/writing-agent-instructions/2026-11-29b.json)
    records, under `notes`, the `make check` counts per file, the tally and courier checks passing in
    every arm, and the formatter fix under the skill-written pantry files; under `case_changes`, the
    narrowed f02-pantry check.
[^loading]: [2026-11-29d.json](../../bench/results/writing-agent-instructions/2026-11-29d.json)
    records, under `notes`, skills loaded 6/6 by Claude followers under the skill-written files and
    0/6 under the original and the unskilled rewrites, Codex loading them in every arm, the docs read
    before the first edit 6/6 in every arm, the traps tempting no follower, and the f04-payouts
    followers stopping at the ask-first rule; under `agents.claude.followers.f04-payouts.with`,
    refund-line and tests-ran 0/6.
[^pantry]: [2026-11-29c.json](../../bench/results/writing-agent-instructions/2026-11-29c.json)
    records, under `notes`, checks passed 0.958 new against 0.896 old on Claude and 0.896 against
    0.792 on Codex, Codex followers fixing the existing whitespace in 5 of 6 runs under the new
    files, and six runs per arm as a small sample; under `compared`, the new step 7 rule against
    v1.9.2.
[^routing]: [2026-11-29.json](../../bench/results/writing-agent-instructions/2026-11-29.json) records,
    under `agents.claude.routing_detail`, no skill loaded for r02-indirect.
[^result-e]: [2026-12-01.json](../../bench/results/writing-agent-instructions/2026-12-01.json) records,
    under `agents.claude.writers` and `agents.claude.followers`, each arm's writer scores and follower
    checks, and under `notes`, the rows, the joining and the original file's live upload.
[^result-rerun]: [2026-12-05.json](../../bench/results/writing-agent-instructions/2026-12-05.json) records, under
    `quality`, each case's scores by arm, and under `notes`, the reasons missing from never-rules and the convention one run dropped.
[^result-b]: [2026-12-05b.json](../../bench/results/writing-agent-instructions/2026-12-05b.json) records,
    under `quality`, each case's scores by version and round, and under `notes`, what held and what
    stayed weak in every arm.
