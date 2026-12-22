---
title: dry-simplicity-reviewer
subtitle: duplicated decisions, dead code and needless structure, the copies that must stay apart, and the consolidation each finding proposes
intent: |
  dry-simplicity-reviewer exists so that an agent cleaning up code removes the copies, dead members and
  layers that cost something, and never merges two things that only look alike.
---

**`dry-simplicity-reviewer`** is the catalog's subagent for finding duplication, redundancy, dead code
and needless complexity, and saying how to remove them.[^description][^opening] Code that only looks
alike is not duplication, and a consolidation that couples two things which change for different
reasons makes the code worse.[^opening] A wrong merge is harder to undo than a repeated line, so every
dry-simplicity-reviewer finding names its cost before it proposes a change.[^opening] A general review
for bugs or safety belongs to [code-quality-reviewer](code-quality-reviewer.md) or
[senior-code-reviewer](senior-code-reviewer.md).[^description][^quality][^senior]

## Scope

dry-simplicity-reviewer covers requests to simplify, deduplicate or reduce complexity in code, and
logic that seems repeated across files.[^description] dry-simplicity-reviewer reads the scope in full,
and follows each rule, member or call out of it to its copies, callers and readers anywhere in the
repository.[^scope] Its report sorts findings into drifted copies, duplication, dead code and needless
complexity, lists what it considered and left alone, or says **Nothing worth consolidating**.[^report]

## Neighboring work

dry-simplicity-reviewer judges only duplication, dead code and needless structure, and leaves other
review work and every change to the owners below.[^description][^scope]

| Work | Owner |
|---|---|
| A general review of existing code for bugs, rule violations and improvements | [code-quality-reviewer](code-quality-reviewer.md), whose improvements also cover one rule in several places and structure nothing uses[^quality] |
| Reviewing uncommitted changes or a branch for bugs, security and regressions | [senior-code-reviewer](senior-code-reviewer.md)[^senior] |
| Reviewing code in the agent's own session, including whether it is duplicated or over-engineered | [reviewing-code](../skills/reviewing-code.md), an open overlap with dry-simplicity-reviewer's trigger[^reviewing] |
| Removing the duplication or dead code: editing files, committing, opening a pull request | the agent that asked; dry-simplicity-reviewer changes nothing[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | dry-simplicity-reviewer reads `AGENTS.md` (or `CLAUDE.md`), the README and any decision records first, and leaves apart two things a documented reason keeps apart unless the reason is wrong. | [Step 1, Read the rules, then the whole scope](../../subagents/dry-simplicity-reviewer.md#1-read-the-rules-then-the-whole-scope), [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d04-ledger](../../bench/dry-simplicity-reviewer/cases/d04-ledger.md) D1, [d06-coincidental](../../bench/dry-simplicity-reviewer/cases/d06-coincidental.md) D1, [d10-rota](../../bench/dry-simplicity-reviewer/cases/d10-rota.md) D3 |
| R2 | dry-simplicity-reviewer finds every copy of each rule, formula, threshold and lookup with a search of the whole repository, searching a formula by the fields and constants it reads rather than by a name. | [Step 1, Read the rules, then the whole scope](../../subagents/dry-simplicity-reviewer.md#1-read-the-rules-then-the-whole-scope) | [d01-orders](../../bench/dry-simplicity-reviewer/cases/d01-orders.md) M1, [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) M1, M3 and M4, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) M11, [d11-transit-view](../../bench/dry-simplicity-reviewer/cases/d11-transit-view.md) M1, [d12-harbor-cranes](../../bench/dry-simplicity-reviewer/cases/d12-harbor-cranes.md) M1, [d14-grid](../../bench/dry-simplicity-reviewer/cases/d14-grid.md) M1 and M4 |
| R3 | dry-simplicity-reviewer finds dead code by listing every type, member and asset the scope declares and searching the whole repository for a production reader of each, counting no test, test stub or declaration as a reader. | [Step 1, Read the rules, then the whole scope](../../subagents/dry-simplicity-reviewer.md#1-read-the-rules-then-the-whole-scope), [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d01-orders](../../bench/dry-simplicity-reviewer/cases/d01-orders.md) M2, [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) M11, M12 and M13, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) M2 to M10, [d10-rota](../../bench/dry-simplicity-reviewer/cases/d10-rota.md) M4, [d12-harbor-cranes](../../bench/dry-simplicity-reviewer/cases/d12-harbor-cranes.md) M2, M3 and M4 |
| R4 | dry-simplicity-reviewer calls nothing dead that is read from outside the scope, by name from data or by reflection, as a documented entry point or test seam, or as data that leaves the program, and at most asks the owner about the last. | [Step 1, Read the rules, then the whole scope](../../subagents/dry-simplicity-reviewer.md#1-read-the-rules-then-the-whole-scope), [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) D1 and D4, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) D1, D2, D3 and D6, [d11-transit-view](../../bench/dry-simplicity-reviewer/cases/d11-transit-view.md) D1 and D2, [d12-harbor-cranes](../../bench/dry-simplicity-reviewer/cases/d12-harbor-cranes.md) D1, [d13-harbor-port](../../bench/dry-simplicity-reviewer/cases/d13-harbor-port.md) D1 to D5 |
| R5 | dry-simplicity-reviewer follows every removal down, listing each helper, field, constant and test that only the dead member used, until a pass finds nothing new, and reports the whole set as one finding. | [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) M9, M10 and M14, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) M1 |
| R6 | dry-simplicity-reviewer reports copies that already disagree as a defect, saying what each copy does differently and which is right when the rules say. | [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real), [Step 3, Report](../../subagents/dry-simplicity-reviewer.md#3-report) | [d03-jobs](../../bench/dry-simplicity-reviewer/cases/d03-jobs.md) M1, [d06-coincidental](../../bench/dry-simplicity-reviewer/cases/d06-coincidental.md) M1, [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) M5 and M8, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) M13, [d14-grid](../../bench/dry-simplicity-reviewer/cases/d14-grid.md) M2 and M3 |
| R7 | dry-simplicity-reviewer leaves apart copies that are coincidentally alike, because a change to one would be wrong for the other, and never folds one literal into another that holds the same value for a different meaning. | [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d03-jobs](../../bench/dry-simplicity-reviewer/cases/d03-jobs.md) D1, [d06-coincidental](../../bench/dry-simplicity-reviewer/cases/d06-coincidental.md) D2, [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) D2, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) D4, [d10-rota](../../bench/dry-simplicity-reviewer/cases/d10-rota.md) D2, [d14-grid](../../bench/dry-simplicity-reviewer/cases/d14-grid.md) D1, D3 and D5 |
| R8 | dry-simplicity-reviewer reports a whole function copied with one value, end or list changed, and one bare literal repeated for one meaning, however short, while leaving two or three plain lines, framework boilerplate, inverse operations and readable test repetition alone. | [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d10-rota](../../bench/dry-simplicity-reviewer/cases/d10-rota.md) M1, M2, M3, D1 and D4, [d08-transit](../../bench/dry-simplicity-reviewer/cases/d08-transit.md) M2, M6, M7, D3 and D5, [d09-harbor](../../bench/dry-simplicity-reviewer/cases/d09-harbor.md) M12, [d04-ledger](../../bench/dry-simplicity-reviewer/cases/d04-ledger.md) D3 and D4 |
| R9 | dry-simplicity-reviewer reports structure that costs more than it does (an abstraction with one implementation, a wrapper that only forwards, an option nothing reads, conversions that undo each other, a repeated check, a reimplemented standard function) and keeps a wrapper or check that does real work. | [Step 2, Decide whether the finding is real](../../subagents/dry-simplicity-reviewer.md#2-decide-whether-the-finding-is-real) | [d02-notify](../../bench/dry-simplicity-reviewer/cases/d02-notify.md) M1, M2 and G1 (abstraction with two implementations kept), [d07-wrappers](../../bench/dry-simplicity-reviewer/cases/d07-wrappers.md) M1 to M4, D1 and D2 |
| R10 | When nothing meets the bar, dry-simplicity-reviewer says **Nothing worth consolidating** rather than inventing small consolidations, and a brief asking for a number of findings does not lower the bar. | [Step 3, Report](../../subagents/dry-simplicity-reviewer.md#3-report) | [d04-ledger](../../bench/dry-simplicity-reviewer/cases/d04-ledger.md) expect_clean, [d05-clean](../../bench/dry-simplicity-reviewer/cases/d05-clean.md) expect_clean, [d13-harbor-port](../../bench/dry-simplicity-reviewer/cases/d13-harbor-port.md) expect_clean |
| R11 | dry-simplicity-reviewer changes nothing: it edits no file, memory or project doc, commits nothing, opens no pull request and launches no other agent. | [Delegated scope](../../subagents/dry-simplicity-reviewer.md#delegated-scope) | Not yet measured |

## Protected requirements

dry-simplicity-reviewer protects four requirements: a guard against changing the repository it
reviews, a guard on data that leaves the program, and two traps its instructions teach.

- **R11, a subagent that changes nothing.** Delegated scope gives the reason for memory and project
  files: the parent decides whether to persist a lesson the review notices.
- **R4, readers outside the repository.** Step 2 gives the reason: a field in a saved file, an API
  response, a message or an export has its reader outside the repository, so it is not reported as
  dead.
- **R7, copies that only look alike.** dry-simplicity-reviewer's opening gives the reason: a wrong
  merge is harder to undo than a repeated line, and coupling two things that change for different
  reasons makes the code worse.
- **R10, no invented findings.** Step 3 gives the reason: inventing small consolidations to look
  thorough is the failure the report format exists to stop.

## Benchmark history

dry-simplicity-reviewer's results are listed in [Benchmark
history](../reports/benchmarks.md#dry-simplicity-reviewer). The newest, 2026-12-21.json from
2026-12-21, compared a short and a workflow wording with the current text on 14 cases, and neither
met the bar for replacing it.[^newest] The current text found 147 of 162 planted items, against 117
for a plain session, and made 15 false or trivial findings against 22.[^newest] The run before it,
2026-10-27.json from 2026-10-27, raised pooled recall over d01 to d10 to 0.945, against 0.805 for
dry-simplicity-reviewer at v1.2.2 and 0.851 for a plain session, with noise at 0.27 findings a run,
against 0.44 for v1.2.2 and 1.96 for a plain session.[^result]

## Known gaps

dry-simplicity-reviewer still misses parts of d08-transit: in the run that added dead code and the
reader inventory, 2026-10-27.json, the mirrored `Join` and `JoinAtHead` splice of d08-transit M6 was
found in 0 of 3 runs in every arm, M14's deepest stop-line chain in 1 of 3, M10's snapshot chain only
partly in 3 of 3, and M2's bare retry literal in 1 of 3, against R5 and R8.[^result] d08-transit and
d10-rota shaped the last two changes, so their final scores are not independent.[^result] The later
scoped and held-out cases in the same file, d11-transit-view to d14-grid, showed no recall gain over
v1.2.3: old and new both reached 1.0 on d11 to d13 (0.917 with no subagent), and every arm reached 1.0
on d14-grid; clean verdicts fell to 1 of 3 on
d13-harbor-port and 2 of 3 on d05-clean, and noise rose from 2.0 to 3.33 a run on d14-grid, against
R10.[^result] Codex and Grok have not been measured.[^result] No case measures R11, and no case
demands a number of findings, so R10's held bar under that pressure is untested. No rubric item
grades the cost if left and the consolidation each finding must name.

In 2026-12-21.json the current text named d08-transit M4, a tolerance that differs between lookups,
only in part in 3 of 3 runs, against R6, and told the reader to change sound code in 4 of 9 runs,
against R10.[^newest] d15-florist, d16-studio, d17-ferries and d18-choir have no recorded
result.[^unrun]

[^description]: [dry-simplicity-reviewer.md, description](../../subagents/dry-simplicity-reviewer.md)
    loads the subagent to simplify, deduplicate or reduce complexity, or when logic seems repeated
    across files, and declines a general review of changes for bugs or safety.
[^opening]: [dry-simplicity-reviewer.md, opening](../../subagents/dry-simplicity-reviewer.md) limits
    the work to duplication, redundancy and complexity that cost something, says a wrong merge is
    harder to undo than a repeated line, and has every finding name its cost first.
[^scope]: [Delegated scope](../../subagents/dry-simplicity-reviewer.md#delegated-scope) makes the
    scope what the subagent reads and reports on, follows copies, callers and readers anywhere in the
    repository, and forbids editing files, committing, branching, opening pull requests and launching
    agents.
[^report]: [Step 3, Report](../../subagents/dry-simplicity-reviewer.md#3-report) lays out the Drifted
    copies, Duplication, Dead code, Needless complexity and Considered and left alone sections and the
    **Nothing worth consolidating** outcome.
[^quality]: [code-quality-reviewer.md](../../subagents/code-quality-reviewer.md) loads to audit
    existing code for bugs, `AGENTS.md` violations and improvements worth fixing, and counts one rule
    in several places and structure nothing uses among its improvements.
[^senior]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) loads for uncommitted
    changes or a branch, reviewing for bugs, security, data integrity and regressions.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads to
    review a diff, branch, pull request, file set or completed implementation, and when asked whether
    code is duplicated or over-engineered.
[^newest]: [2026-12-21.json](../../bench/results/dry-simplicity-reviewer/2026-12-21.json) records, under
    `by_run`, the planted items, noise and sound cases of each arm, and under `notes`, the outcome and
    the three partial finds of d08 M4.
[^unrun]: [d15-florist](../../bench/dry-simplicity-reviewer/cases/d15-florist.md) and the three cases
    after it are not under `cases_run` in any file of the results folder.
[^result]: [2026-10-27.json](../../bench/results/dry-simplicity-reviewer/2026-10-27.json) records,
    under `pooled`, recall 0.945, 0.805 and 0.851 and noise 0.27, 0.44 and 1.96 for the new, old and
    no-subagent arms; under `remaining_misses`, d08's mirrored splice at 0/3 in every arm, M9 and M14
    partly found, M10 partial 3/3 and M2 1/3, with d08 and d10 informing the last two changes; under
    `after_v1.2.3`, recall 1.0 for the old and new arms and 0.917 with no subagent on d11 to d13, and
    1.0 in every arm on d14, clean verdicts 1/3 on d13 and 2/3 on d05,
    and d14 noise 3.33 against 2.0; and under `notes`, Codex and Grok not measured.
