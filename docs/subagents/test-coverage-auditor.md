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
| R3 | test-coverage-auditor finds five kinds of gap: untested files, untested public functions, common use cases missing from tested functions, untested integration points, and failure paths likely in normal operation with no test. | [Phase 2: Gap Identification](../../subagents/test-coverage-auditor.md#phase-2-gap-identification) | Not yet measured |
| R4 | test-coverage-auditor ranks every gap Critical, High, Medium or Low by the risk a bug there carries, with data loss, security and core business logic at Critical. | [Phase 3: Prioritization](../../subagents/test-coverage-auditor.md#phase-3-prioritization) | Not yet measured |
| R5 | test-coverage-auditor gives every gap a reason it matters rooted in real risk, and suggests no test for the sake of a coverage number. | [Core Mission](../../subagents/test-coverage-auditor.md#core-mission), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R6 | test-coverage-auditor leaves out private helpers tested through the public API, accessors with no logic, generated code, configuration, edge cases needing unusual inputs, timing scenarios that are not known patterns, duplicate tests, trivial one-liners and uncustomized framework behavior. | [What to IGNORE (Do NOT Report These)](../../subagents/test-coverage-auditor.md#what-to-ignore-do-not-report-these) | Not yet measured |
| R7 | When coverage is good, test-coverage-auditor says so rather than filling the report with trivial suggestions. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R8 | test-coverage-auditor judges coverage within the project's own testing style, such as integration tests preferred over unit tests. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R9 | test-coverage-auditor stays in the component or module it was asked about, and when the scope is too large to audit well, states the limit and asks the parent to split the work. | [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R10 | test-coverage-auditor returns the report in its stated format: the focus area, the counts of files and test files analyzed, the gaps by rank with file, gap type, what is missing and why it matters, and a summary of counts. | [Output Format](../../subagents/test-coverage-auditor.md#output-format) | Not yet measured |
| R11 | test-coverage-auditor writes no tests or code, updates no memory or project doc, and manages no task, commit, branch, pull request or other agent. | [Delegated Scope](../../subagents/test-coverage-auditor.md#delegated-scope), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |
| R12 | test-coverage-auditor names the boundary for every gap, reports a rule tested only through a database or server as a unit-test gap with the function to extract when it sits inside a query method, whatever the project's habit, and lists database tests that only repeat a unit-tested rule under Test Shape. | [Recommend the Right Boundary](../../subagents/test-coverage-auditor.md#recommend-the-right-boundary), [Output Format](../../subagents/test-coverage-auditor.md#output-format), [Behavioral Rules](../../subagents/test-coverage-auditor.md#behavioral-rules) | Not yet measured |

## Protected requirements

test-coverage-auditor protects two requirements: a guard against changing the repository it audits,
and the trap its instructions teach.

- **R11, a subagent that writes nothing.** Behavioral Rules gives the reason: the output is analysis
  only, and implementation belongs to another agent.
- **R2, test contents read.** Behavioral Rules gives the reason: the auditor reads the test contents
  to understand what is covered before declaring a gap, rather than checking that a file exists.

## Benchmark history

test-coverage-auditor's section of [Benchmark history](../reports/benchmarks.md#test-coverage-auditor)
holds no result: no benchmark of test-coverage-auditor has been recorded, and the catalog holds no
cases for it.[^bench]

## Known gaps

test-coverage-auditor has never been measured: the catalog holds no cases under
`bench/test-coverage-auditor/` and no results under `bench/results/test-coverage-auditor/`, so every
requirement from R1 to R11 is Not yet measured.[^bench]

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
[^bench]: [`bench/`](../../bench/) holds no `test-coverage-auditor` folder of cases, and
    [`bench/results/`](../../bench/results/) no `test-coverage-auditor` folder of results.
