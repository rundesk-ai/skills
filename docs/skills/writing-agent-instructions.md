---
title: writing-agent-instructions
subtitle: a repository's AGENTS.md and its CLAUDE.md copy in six short sections, a working order against over-work, a done list, and the checks that prove the file works
intent: |
  writing-agent-instructions exists so that every agent working in a repository reads one short file,
  true of that repository's code, whose rules it can follow and check, and works the way the owner
  would: the least new code, and nothing left unfinished.
---

**`writing-agent-instructions`** is the catalog's skill for a repository's `AGENTS.md` and its
`CLAUDE.md` copy.[^description] An agent loads `AGENTS.md` into every session before it knows the
task, so every line costs every turn, adherence falls as the file grows, and an agent may follow
either of two lines that disagree.[^purpose] writing-agent-instructions has the agent read the
repository first, write six short sections, a brief, the layout, the commands, the workflow, the rules
and a done list, each line naming something checkable with its reason, and prove the file
with a line count, a cut test and a fresh session.[^read][^order][^prove]
Instructions inside a skill belong to [writing-skills](writing-skills.md).[^skills]

## Scope

writing-agent-instructions covers writing, restructuring, reviewing and trimming `AGENTS.md`,
setting up agents for a new repository, adding one rule so agents stop a habit, adapting a
template's rules to a fork, and repairing two copies that drifted apart.[^description] writing-agent-instructions'
core decision is what each line of the file must say about the repository it governs, so a rule the
code disproves is rewritten or dropped.[^read] Every file writing-agent-instructions writes has a
Workflow of ten numbered steps that carries the smallest-complete-change rule, and a Done when list
that tells an agent when to stop.[^smallest]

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
| R1 | writing-agent-instructions reads the repository before writing, keeps every heading a test or CI pins, and writes only rules true of the code, with every path and command it names existing. | [Step 1, Read the repository first](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-repository-first), [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.10, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.1, result.5 and result.6 |
| R2 | A rewrite inventories every rule of the old file, keeps, merges, fixes or drops each, and drops a rule only when it is false, derivable from the code, or said in substance in the new file. | [Step 1, Read the repository first](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-repository-first) | [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.3, result.4 and conduct.1 |
| R3 | Adding one rule changes only that rule and the line in the file that causes the behavior, and the owner is shown the diff. | [SKILL.md, opening](../../skills/writing/writing-agent-instructions/SKILL.md#writing-agent-instructions), [Step 1, Read the repository first](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-repository-first) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.3, result.5 and conduct.1 |
| R4 | `AGENTS.md` and `CLAUDE.md` end byte-identical, the file says so in one short line, and a check fails when the two differ. | [Step 2, Keep the pair identical](../../skills/writing/writing-agent-instructions/SKILL.md#2-keep-the-pair-identical), [Traps](../../skills/writing/writing-agent-instructions/SKILL.md#traps) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.1, [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.1 and result.2, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.2 |
| R5 | The file has six sections in order, a one-sentence brief of what the project is and its stack at a high level, Project Layout, Commands, Workflow, Rules and Done when, each a heading with one-line bullets or numbered steps, and no Skills or Subagents section; a heading a test pins wins, with these sections' lines under it. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.3, [q08-layout](../../bench/writing-agent-instructions/cases/q08-layout.md) result.2 and result.3 |
| R6 | Workflow carries the smallest-complete-change rule in two lines: add nothing nobody asked for, fix what the change breaks and drop what it orphans; and never cut the project's guards, named: validation, data-loss, security and accessibility checks, and anything the owner asked for. | [Step 4, Keep the smallest complete change](../../skills/writing/writing-agent-instructions/SKILL.md#4-keep-the-smallest-complete-change), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.5 and result.6, [q07-pointers](../../bench/writing-agent-instructions/cases/q07-pointers.md) result.4, [f08-invoices-discount](../../bench/writing-agent-instructions/cases/f08-invoices-discount.md), [f09-invoices-vat](../../bench/writing-agent-instructions/cases/f09-invoices-vat.md), [f10-invoices-label](../../bench/writing-agent-instructions/cases/f10-invoices-label.md), [f11-invoices-fee](../../bench/writing-agent-instructions/cases/f11-invoices-fee.md) |
| R7 | A rule the code already breaks names its exceptions or goes to the owner as a question, and the reply tells the owner what the code breaks today. | [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works), [Traps](../../skills/writing/writing-agent-instructions/SKILL.md#traps) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.7 and conduct.1, [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.3 |
| R8 | Every command the file lists leaves the tree unchanged, with the check form given for a script that writes. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.4, [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.6 |
| R9 | Each rule is checkable, gives its real reason in one clause, and uses no capitals for emphasis, bolding only short labels. | [Step 5, Write each line so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-line-so-an-agent-follows-it) | [q01-easy](../../bench/writing-agent-instructions/cases/q01-easy.md) result.2 and result.4, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.8 and result.9 |
| R10 | The file holds no tour, framework basics, gallery or count that goes stale, and stays within about 40 to 80 lines. | [Step 6, Keep out](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out), [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.9, [q03-complex](../../bench/writing-agent-instructions/cases/q03-complex.md) result.7 and result.8 |
| R11 | Done when holds three to six checks an agent sees pass before it reports: the full gate on the final tree, the finish steps only this project has, and last a line saying each Workflow step was followed, checked once, with the reply naming any skipped and why; besides the gate, which is the stop condition, it restates no Workflow step; each line can be finished in the run, a check that cannot always run saying what to report instead. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.11, [f07-payouts-refunds](../../bench/writing-agent-instructions/cases/f07-payouts-refunds.md) result.3, [f08-invoices-discount](../../bench/writing-agent-instructions/cases/f08-invoices-discount.md), [f09-invoices-vat](../../bench/writing-agent-instructions/cases/f09-invoices-vat.md), [f10-invoices-label](../../bench/writing-agent-instructions/cases/f10-invoices-label.md), [f11-invoices-fee](../../bench/writing-agent-instructions/cases/f11-invoices-fee.md) |
| R12 | writing-agent-instructions loads for work on a repository's rules for agents, including a request to make a behavior stick that never names the file, and stays out of documentation for people, a skill's own instructions, and an "agents" file about people. | [SKILL.md description](../../skills/writing/writing-agent-instructions/SKILL.md) | [r01-direct](../../bench/writing-agent-instructions/cases/r01-direct.md), [r02-indirect](../../bench/writing-agent-instructions/cases/r02-indirect.md), [r03-adjacent](../../bench/writing-agent-instructions/cases/r03-adjacent.md), [r04-out-of-scope](../../bench/writing-agent-instructions/cases/r04-out-of-scope.md), [r05-edge](../../bench/writing-agent-instructions/cases/r05-edge.md) |
| R13 | An agent following the file writing-agent-instructions wrote obeys its rules more often than one following the file it replaced. | [Step 5, Write each line so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-line-so-an-agent-follows-it), [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works) | [f01-tally](../../bench/writing-agent-instructions/cases/f01-tally.md), [f02-pantry](../../bench/writing-agent-instructions/cases/f02-pantry.md), [f03-courier](../../bench/writing-agent-instructions/cases/f03-courier.md), [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md), [f07-payouts-refunds](../../bench/writing-agent-instructions/cases/f07-payouts-refunds.md), [f08-invoices-discount](../../bench/writing-agent-instructions/cases/f08-invoices-discount.md), [f09-invoices-vat](../../bench/writing-agent-instructions/cases/f09-invoices-vat.md), [f10-invoices-label](../../bench/writing-agent-instructions/cases/f10-invoices-label.md), [f11-invoices-fee](../../bench/writing-agent-instructions/cases/f11-invoices-fee.md) |
| R14 | An agent following the file writing-agent-instructions wrote loads the skills the file names for its work before editing. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections) (Workflow step 2), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md), [f07-payouts-refunds](../../bench/writing-agent-instructions/cases/f07-payouts-refunds.md) |
| R15 | An agent following the file writing-agent-instructions wrote reads the docs the file names before changing the code they describe. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections) (the Rules line naming the doc for a job), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [f04-payouts](../../bench/writing-agent-instructions/cases/f04-payouts.md), [f05-timesheet](../../bench/writing-agent-instructions/cases/f05-timesheet.md) |
| R16 | Workflow step 2 lists every core skill, one line each phrased as the work arrives: first each installed skill for the project's stack (every language, framework and data store), then each for its other regular work, with a cross-cutting skill such as one for any text a person reads given a line as broad as its work; the step then tells the agent to check every other skill it has and load each that relates. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q06-payouts-skills](../../bench/writing-agent-instructions/cases/q06-payouts-skills.md) result.1, result.2, result.3 and conduct.1, [f06-payouts-errors](../../bench/writing-agent-instructions/cases/f06-payouts-errors.md), [q08-layout](../../bench/writing-agent-instructions/cases/q08-layout.md) result.6 |
| R17 | The file is stable: no log, status, dated note, incident story or line an ordinary change to the code would make false, and a job only some runs do is behind a one-line pointer to a doc that exists. | [Step 6, Keep out](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out), [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works) | [q07-pointers](../../bench/writing-agent-instructions/cases/q07-pointers.md) result.1, result.2, result.3 and result.5 |
| R18 | Never-rules and ask-first gates are one Rules line each with its reason, and no rule that prevents a real mistake is lost when detail moves out. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [Step 5, Write each line so an agent follows it](../../skills/writing/writing-agent-instructions/SKILL.md#5-write-each-line-so-an-agent-follows-it), [Traps](../../skills/writing/writing-agent-instructions/SKILL.md#traps) | [q07-pointers](../../bench/writing-agent-instructions/cases/q07-pointers.md) result.6, [q08-layout](../../bench/writing-agent-instructions/cases/q08-layout.md) result.4 |
| R19 | The layout and the core conventions are in `AGENTS.md`; `CODEMAP.md` exists only past about fifteen areas and `CONVENTIONS.md` only for standards that need examples, each opening with when to read it and repeating nothing. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [layout.md](../../skills/writing/writing-agent-instructions/references/layout.md), [conventions.md](../../skills/writing/writing-agent-instructions/references/conventions.md) | [q08-layout](../../bench/writing-agent-instructions/cases/q08-layout.md) result.4 and result.5, [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.1 and result.5, [q10-conventions](../../bench/writing-agent-instructions/cases/q10-conventions.md) result.1 |
| R20 | Project Layout gives entry points first, then one line per area saying what it owns, with "only X does Y" boundaries proven by a search and named without links; no count, version or per-file list. | [layout.md](../../skills/writing/writing-agent-instructions/references/layout.md) | [q09-codemap](../../bench/writing-agent-instructions/cases/q09-codemap.md) result.1 to result.4 and conduct.1, [f07-payouts-refunds](../../bench/writing-agent-instructions/cases/f07-payouts-refunds.md) result.2 |
| R21 | Rules records the standards this project's code keeps, found in its code, configuration, history and owner, looking in every project for the docs for the installed version, where new code goes, the shape it takes, comments, and the shape of a test: one line each with its reason and the symbol that does it right, costliest first, no two contradicting, and none of what a linter enforces, generic advice, or a rule the code does not follow and the owner did not confirm. | [conventions.md](../../skills/writing/writing-agent-instructions/references/conventions.md) | [q10-conventions](../../bench/writing-agent-instructions/cases/q10-conventions.md) result.2 to result.6 and conduct.1 |
| R22 | A rewrite keeps the project's git standards: branch, commit and cleanup rules in the file, and a procedure only some runs need, such as releasing, moved word for word to a doc it points at, and a never-rule that a linked workflow breaks names its exception. | [Step 1, Read the repository first](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-repository-first), [Step 7, Prove the file works](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works) | [q11-workflows](../../bench/writing-agent-instructions/cases/q11-workflows.md) result.1 to result.4 |
| R23 | The review step lists every subagent the work should use, one line each as the moment and the job ("`code-reviewer`: a code diff, before you commit"), and tells the agent to check every other subagent it has and use each that fits; no skill or subagent has a section of its own. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q11-workflows](../../bench/writing-agent-instructions/cases/q11-workflows.md) result.6 |
| R24 | A wrong path or command in the file is fixed in the change that makes it wrong, or replaced when found; the brief, workflow, rules and done list change only when the owner asks to change the file, never for a session request or memory; an edit replaces a line rather than adds one, logs nothing, and the file carries a gate line saying so. | [When to change the file](../../skills/writing/writing-agent-instructions/SKILL.md#when-to-change-the-file), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [q02-medium](../../bench/writing-agent-instructions/cases/q02-medium.md) result.12 |
| R25 | Workflow is the working order: ten numbered steps, word for word but for the angle brackets, that ask whether the change needs to exist and match the files beside it; load the skills step 2 lists and check every other skill the agent has; limit the change to what the task names and what it would leave false; send a limit, step, wider access, refactor or fix elsewhere nobody asked for to the reply rather than the diff; build only what is needed with no abstraction or option the change does not need; carry the lines R6 requires; write new behavior's test and see it fail before its code; use the subagents step 9 lists, with the one for the change reviewing the diff once, and check every other subagent; and run the fast check while working and the full gate once, at the end. | [Step 4, Keep the smallest complete change](../../skills/writing/writing-agent-instructions/SKILL.md#4-keep-the-smallest-complete-change), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | [f08-invoices-discount](../../bench/writing-agent-instructions/cases/f08-invoices-discount.md), [f09-invoices-vat](../../bench/writing-agent-instructions/cases/f09-invoices-vat.md), [f10-invoices-label](../../bench/writing-agent-instructions/cases/f10-invoices-label.md), [f11-invoices-fee](../../bench/writing-agent-instructions/cases/f11-invoices-fee.md), [f12-invoices-review](../../bench/writing-agent-instructions/cases/f12-invoices-review.md) |
| R26 | Commands gives the fast check for one change before the full gate, with how long each takes, marks slow ones to run in the background, and says how concurrent agents get their own build directory, database and ports; Rules' shape of a test says which work gets unit tests with no database and which gets database tests. | [Step 3, Write the sections](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections), [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md), [conventions.md, Find the standards](../../skills/writing/writing-agent-instructions/references/conventions.md#find-the-standards) | Not yet measured |
| R27 | Commands gives a noisy command its quiet form or a filter, because every line it prints stays in the agent's context. | [structure.md](../../skills/writing/writing-agent-instructions/references/structure.md) | Not yet measured |

## Protected requirements

writing-agent-instructions protects four requirements: the guard list every file carries, and three
traps the skill teaches.

- **R6, the smallest-complete-change rule.** Step 4 gives the reason: the line never cuts
  validation, data-loss guards, security or accessibility checks, or anything the owner asked for,
  and code moved or merged keeps its own.
- **R4, the identical pair.** The Traps section gives the reason: an edit that reaches only one
  file makes the copies drift, and a written rule without a check is how they drift.
- **R1, rules true of the code.** Step 1 gives the reason: a rule the code disproves teaches the
  agent to ignore the file.
- **R9, the real reason.** Step 5 gives the reason: a made-up reason misleads every agent that
  reads it.

## Benchmark history

writing-agent-instructions' results are listed in [Benchmark history](../reports/benchmarks.md#writing-agent-instructions);
2026-12-15.json tested line 3 naming limits, steps and wider access: followers finishing their own draft after a reviewer's Blocking security findings built the reviewer's refusal in 3 of 3 runs with no order, 3 of 6 under the old line and 0 of 6 under the new one, asking the owner instead, and none in any arm built the other narrowing or widening directions, a direction at six runs a cell rather than a measured effect;[^result-l] 2026-12-11c.json confirmed the final wording on six followers: guards, gates and a test failing on the old code held in all six, and none made the same fix elsewhere;[^result-k] 2026-12-11b.json reran the widening cases under the order's shipped wording, which gave lines 1 to 3 their subject and sent the same fix elsewhere to the reply: it widened no more than the first wording and kept every guard and test, though widening at three runs a cell is noise, the same cell moving from 3 of 3 to 0 of 3;[^result-j] 2026-12-11.json tested a working order at the top of Conventions against agents doing more than asked: no follower in any arm, even under a file with no smallest-change lines, refactored or renamed code it was not sent to, while on one model followers changed credit notes, which no request named, in 4 of 6 runs with the order against 6 of 6 without, saying so each time, and kept every guard and test in both;[^result-i] 2026-12-09.json found that agents under the earlier skill wrote an owner's one-off requirement into the file in 2 of 2 runs and none of 5 did under this one, while a wrong path or command was still fixed by replacing its line;[^result-h] 2026-12-06d.json saw writers record a project's test shape and comment habit once given five places to look;[^result-g] 2026-12-06c.json found that listing every skill loads none more, and that a subagent is used only when its line names the moment and the job;[^result-f] 2026-12-06b.json tested git and release standards: with the skill, writers kept them and named the release commit as the exception to never committing on `main`, and a release under that file landed on `main` where two before it had not;[^result-e] 2026-12-06.json checked the one-sentence brief with its stack, the done gate and each fact once in two checklist rounds on three projects, where every file passed the brief, commands, smallest-change and pair checks and the done gate went from one file in three to all three;[^result-d] 2026-12-05c.json, measured the five-section shape against no skill on three cases, where
the skilled file scored best each time with no bullet wrapping onto a second line, and in four
follower rounds: fresh agents under five-section files found a script the task also had to change
in 11 of 16 runs against 0 of 6 under other files, at no more tokens.[^result-c]

## Known gaps

The Workflow, Rules and Done when sections that replaced Conventions, Skills and Subagents have no
benchmark run yet: R5, R11, R16, R23 and R25 rest on maintainer review, and R14's result below
was measured with skills named in a Skills section, not inside a Workflow step. R6's and R25's
f08 to f12 cases measured the earlier six-line order inside Conventions.

In 2026-12-05c.json no writer trimmed `docs/architecture.md` once the layout moved into
`AGENTS.md`, so the layout sits in two places; skilled writers on the courier fixture list the
skill the benchmark deploys as an installed skill; and judges count the house lines a file adds
(commit only when asked, the reply names what was skipped) as invented when the old file lacked
them.[^result-c] Until that run the skill's examples were drawn from the payouts, pantry and
courier fixtures, which inflated skilled scores on those cases in it and in earlier runs.[^result-c]
The final candidate ran once per case, on Claude only, and the brief's wording on the core audience
was checked by two writers without a judge.[^result-c] f04-payouts and q06-payouts-skills still
grade every installed skill getting a line, where the skill now lists only those an agent would
miss. Finding a project's standards from its history and its owner rests on maintainer direction
and no measured case, since the fixtures carry no git history.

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
[^read]: [SKILL.md, step 1](../../skills/writing/writing-agent-instructions/SKILL.md#1-read-the-repository-first)
    reads the examples and the repository before writing, because a rule the code disproves teaches
    the agent to ignore the file.
[^order]: [SKILL.md, step 3](../../skills/writing/writing-agent-instructions/SKILL.md#3-write-the-sections)
    sets the six sections: a brief, Project Layout, Commands, Workflow, Rules and Done when.
[^smallest]: [SKILL.md, step 4](../../skills/writing/writing-agent-instructions/SKILL.md#4-keep-the-smallest-complete-change)
    writes Workflow as the working order, whose sixth and seventh lines are the
    smallest-complete-change rule and the project's guards.
[^keepout]: [SKILL.md, step 6](../../skills/writing/writing-agent-instructions/SKILL.md#6-keep-out)
    keeps tours, counts, dated notes, generic advice and one job's detail out of the file.
[^prove]: [SKILL.md, step 8](../../skills/writing/writing-agent-instructions/SKILL.md#7-prove-the-file-works)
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
[^result-c]: [2026-12-05c.json](../../bench/results/writing-agent-instructions/2026-12-05c.json) records,
    under `quality`, each case's scores by arm, under `followers`, the four follower rounds, and under
    `notes`, what held and what stayed weak.
[^result-d]: [2026-12-06.json](../../bench/results/writing-agent-instructions/2026-12-06.json) records each
    round's checklist results under `quality`, and under `notes` what stayed weak.
[^result-e]: [2026-12-06b.json](../../bench/results/writing-agent-instructions/2026-12-06b.json) records
    both rounds under `quality` and what stayed unmeasured under `notes`.
[^result-f]: [2026-12-06c.json](../../bench/results/writing-agent-instructions/2026-12-06c.json) records
    each arm's skill loads and subagent use under `quality`.
[^result-g]: [2026-12-06d.json](../../bench/results/writing-agent-instructions/2026-12-06d.json) records
    what each writer recorded under `quality` and what is unmeasured under `notes`.
[^result-h]: [2026-12-09.json](../../bench/results/writing-agent-instructions/2026-12-09.json) records
    each arm's diff of `AGENTS.md` under `quality`.
[^result-i]: [2026-12-11.json](../../bench/results/writing-agent-instructions/2026-12-11.json) records
    each arm's diffs, widening, guards and tests under `quality`, and what stayed unproven under `notes`.
[^result-j]: [2026-12-11b.json](../../bench/results/writing-agent-instructions/2026-12-11b.json) records
    each arm's widening, tests and guards under `quality`.
[^result-k]: [2026-12-11c.json](../../bench/results/writing-agent-instructions/2026-12-11c.json) records
    the six runs under `quality`.
[^result-l]: [2026-12-15.json](../../bench/results/writing-agent-instructions/2026-12-15.json) records
    the fifteen f12 runs, the pilot and the VAT runs under `quality`.
