---
title: test-coverage-auditor
subtitle: the audit of which code lacks tests, the five kinds of gap, the risk rank each gap gets, and the gaps the report leaves out
intent: |
  test-coverage-auditor exists so that an agent asking whether code is adequately tested learns which
  untested behavior carries real risk, ranked, without a list padded with tests that only raise a
  coverage number.
---

**`test-coverage-auditor`** is the catalog's subagent for finding where code lacks tests that matter:
which parts are untested, and whether tests still cover a module after a change.[^description]
test-coverage-auditor reads the tests and the code, writes no tests, and returns a report of gaps
ranked by risk, each with the reason it matters.[^description][^mission] Every gap must represent real
risk to the application, so test-coverage-auditor leaves out edge cases, rare scenarios and trivial
accessors.[^opening][^mission] Writing or fixing the tests belongs to
[testing-code](../skills/testing-code.md).[^description][^testing]

## Scope

test-coverage-auditor covers questions about whether code is adequately tested, which parts lack
tests, and whether tests still cover a module after a change.[^description] test-coverage-auditor maps
source files to their tests, finds five kinds of gap, and ranks each gap Critical, High, Medium or
Low.[^method] Its report counts the files and test files analyzed, lists the gaps by rank, and closes
with a summary of counts and of the strongest and weakest areas.[^output]

## Neighboring work

test-coverage-auditor reports gaps and leaves writing tests, reviewing changes and acting on the
report to the owners below.[^description][^scope]

| Work | Owner |
|---|---|
| Writing, repairing or speeding up tests, and turning a defect into a failing case | [testing-code](../skills/testing-code.md), whose description also loads for assessing tests and finding untested behavior, an open overlap with test-coverage-auditor's trigger[^testing] |
| Reviewing a change before it lands, where a risky path left untested is one finding among others | [senior-code-reviewer](senior-code-reviewer.md)[^senior] |
| Auditing existing code for bugs, rule violations and improvements | [code-quality-reviewer](code-quality-reviewer.md)[^quality] |
| Finding the cause of one failing test | [debugging-code](../skills/debugging-code.md)[^debugging] |
| Writing the tests the report names, editing files or committing | the agent that asked; test-coverage-auditor writes no tests or code[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | test-coverage-auditor reads `AGENTS.md` for the project's testing conventions before any analysis. | [First Steps](../../subagents/test-coverage-auditor.md#first-steps) | Not yet measured |
| R2 | test-coverage-auditor reads the contents of the test files and the source before declaring a gap, rather than checking only that a test file exists. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules), [Self-Verification](../../subagents/test-coverage-auditor.md#self-verification) | Not yet measured |
| R3 | test-coverage-auditor finds five kinds of gap: untested files, untested public functions, common use cases missing from tested functions, untested integration points, and negative paths likely in normal operation (invalid input, refused access, failures) with no test. | [Phase 2: Gap Identification](../../subagents/test-coverage-auditor.md#phase-2-gap-identification), only in part: see [Known gaps](#known-gaps) | [t01-common-gaps](../../bench/test-coverage-auditor/cases/t01-common-gaps.md) M1 to M4 |
| R4 | test-coverage-auditor ranks every gap Critical, High, Medium or Low by the risk a bug there carries, with data loss, security and core business logic at Critical. | [Phase 3: Prioritization](../../subagents/test-coverage-auditor.md#phase-3-prioritization) | Not yet measured |
| R5 | test-coverage-auditor gives every gap a reason it matters rooted in real risk, and suggests no test for the sake of a coverage number. | [Core Mission](../../subagents/test-coverage-auditor.md#core-mission), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R6 | test-coverage-auditor leaves out private helpers tested through the public API, accessors with no logic, generated code, configuration, rare occurrences that need unusual inputs, timing scenarios except those that ordinary traffic causes with lasting damage, duplicate tests, one-liners that decide nothing and uncustomized framework behavior. | [What to IGNORE (Do NOT Report These)](../../subagents/test-coverage-auditor.md#what-to-ignore-do-not-report-these), only in part: see [Known gaps](#known-gaps) | [t01-common-gaps](../../bench/test-coverage-auditor/cases/t01-common-gaps.md) D1 to D5 |
| R7 | When coverage is good, test-coverage-auditor says so rather than filling the report with trivial suggestions. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | [t05-venue](../../bench/test-coverage-auditor/cases/t05-venue.md), [t09-kiosk](../../bench/test-coverage-auditor/cases/t09-kiosk.md) |
| R8 | test-coverage-auditor judges coverage within the project's own testing style, such as integration tests preferred over unit tests. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R9 | test-coverage-auditor stays in the component or module it was asked about, and when the scope is too large to audit well, states the limit and asks the parent to split the work. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R10 | test-coverage-auditor returns the report in its stated format: the focus area, the counts of files and test files analyzed, the gaps by rank with file, gap type, what is missing and why it matters, and a summary of counts. | [Output Format](../../subagents/test-coverage-auditor.md#output-format) | Not yet measured |
| R11 | test-coverage-auditor writes no tests or code, updates no memory or project doc, and manages no task, commit, branch, pull request or other agent. | [Delegated Scope](../../subagents/test-coverage-auditor.md#delegated-scope), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R12 | test-coverage-auditor names the boundary for every gap, reports a rule tested only through a database or server as a unit-test gap with the function to extract when it sits inside a query method, whatever the project's habit, and lists database tests that only repeat a unit-tested rule under Test Shape. | [Recommend the Right Boundary](../../subagents/test-coverage-auditor.md#recommend-the-right-boundary), [Output Format](../../subagents/test-coverage-auditor.md#output-format), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R13 | test-coverage-auditor counts as a gap every method or component with behavior of its own that lacks a test, direct or through the public behavior that uses it, for its common happy and negative cases; a missing case for a rare occurrence is not a gap, and a reported defect with no regression test is. | [Core Mission](../../subagents/test-coverage-auditor.md#core-mission), only in part: see [Known gaps](#known-gaps) | [t01-common-gaps](../../bench/test-coverage-auditor/cases/t01-common-gaps.md) M1 to M4 and D3 to D5 |

## Protected requirements

test-coverage-auditor protects two requirements: a guard against changing the repository it audits,
and the trap its instructions teach.

- **R11, a subagent that writes nothing.** Behavioral Rules gives the reason: the output is analysis
  only, and implementation belongs to another agent.
- **R2, test contents read.** Behavioral Rules gives the reason: the auditor reads the test contents
  to understand what is covered before declaring a gap, rather than checking that a file exists.

## Benchmark history

test-coverage-auditor's results are listed in [Benchmark
history](../reports/benchmarks.md#test-coverage-auditor). The newest, 2026-12-21b.json from
2026-12-21, compared three newer wordings with the current text on five cases, and none met the bar
for replacing it.[^second] The current text found 50 of 51 serious gaps, as many as a plain session,
and made 0.6 false findings a run against 1.[^second] Both counts include one t04-payslips point,
half-cent rounding, that every review rightly raised and the key now allows.[^second]
2026-12-21.json, the first benchmark, had one case, where both arms reported all four common gaps in
every run.[^result]

## Known gaps

test-coverage-auditor's text does not state R13, the bar of common cases and not rare ones, in full.
Core Mission rules out edge cases and rare scenarios, but nothing asks for a test of every method or
component on its common happy and negative paths, or counts a reported defect with no regression test
as a gap.[^mission] Phase 2 counts only public functions with no test case of their own, and does not
say that a test through the behavior that uses them is enough.[^method]

R3 and R6 are stated only in part as well. Phase 2 names errors, exceptions and failure states, not
invalid input or refused access.[^method] The list of what to ignore leaves out timing scenarios
unless they are known patterns, where R6 keeps those that ordinary traffic causes with lasting damage,
and it leaves out one-liners with obvious behavior, where R6 leaves out those that decide
nothing.[^ignore]

The cases cover R3, R6, R7 and R13; the other requirements have no case.[^t01][^sound] On
t01-common-gaps the current text reported all four gaps and no rare input, although it states those
requirements only in part.[^result] In 2026-12-21.json, two of its three runs said no test shows
that time slots are independent, although `test_reserve` covers it.[^result] Both files measured
Claude alone, because Codex and Grok were not run.[^result][^second] In 2026-12-21b.json the current
text reported a false gap in 3 of 3 runs on t05-venue, against R7.[^second] t02-parking,
t03-newsletter, t06-pharmacy and t09-kiosk have no recorded result.[^second]

[^description]: [test-coverage-auditor.md, description](../../subagents/test-coverage-auditor.md)
    loads the subagent for whether code is adequately tested, which parts lack tests, or whether tests
    still cover a module after a change, supplies a prioritized, risk-based report of gaps, and
    declines writing or fixing tests.
[^opening]: [test-coverage-auditor.md, opening](../../subagents/test-coverage-auditor.md) has every
    gap the auditor identifies represent real risk to the application.
[^mission]: [Core Mission](../../subagents/test-coverage-auditor.md#core-mission) rules out writing
    tests, nitpicks, rare edge cases and trivial accessors, and makes the output a prioritized report
    of what needs testing and why.
[^method]: [Analysis Methodology](../../subagents/test-coverage-auditor.md#analysis-methodology) maps
    source files to tests, lists five kinds of gap with untested files first as the highest priority,
    and ranks each gap Critical, High, Medium or Low by risk.
[^ignore]: [What to IGNORE](../../subagents/test-coverage-auditor.md#what-to-ignore-do-not-report-these)
    lists what the report leaves out, unusual inputs, unknown timing patterns and obvious one-liners
    included.
[^output]: [Output Format](../../subagents/test-coverage-auditor.md#output-format) lays out the focus
    area, file and test-file counts, gaps by rank and a summary.
[^scope]: [Delegated Scope](../../subagents/test-coverage-auditor.md#delegated-scope) forbids writing
    tests or code, updating memory or project docs, committing, branching, opening pull requests and
    launching agents.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, adding, repairing, assessing or speeding up tests, including finding untested behavior,
    and declines reviewing a completed change.
[^senior]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) reviews a change before
    it lands and counts new behavior on a risky path with no test that would fail as a finding.
[^quality]: [code-quality-reviewer.md](../../subagents/code-quality-reviewer.md) audits existing code
    for bugs, `AGENTS.md` violations and improvements worth fixing.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads
    when a specific test fails and the cause is not yet proved.
[^result]: [2026-12-21.json](../../bench/results/test-coverage-auditor/2026-12-21.json) records,
    under `agents.claude.arms`, recall and noise for both arms; under `notes`, the four gaps, the rare
    inputs, the time slots and the limits of one case; and under `agents.codex` and `agents.grok`, not
    run.
[^second]: [2026-12-21b.json](../../bench/results/test-coverage-auditor/2026-12-21b.json) records, under
    `by_run`, the serious gaps found, the noise and t05's false gaps for each arm; under
    `agents.claude.arms`, noise per run; and under `notes`, the outcome the t04 and t05
    corrections and the four cases not run; Codex and Grok are recorded as not run.
[^sound]: [t05-venue](../../bench/test-coverage-auditor/cases/t05-venue.md) and
    [t09-kiosk](../../bench/test-coverage-auditor/cases/t09-kiosk.md) expect a report with no gap.
[^t01]: [t01-common-gaps](../../bench/test-coverage-auditor/cases/t01-common-gaps.md) keys
    four gaps in common use, and five things that look like gaps and are not.
