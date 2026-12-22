---
title: testing-code
subtitle: designing, repairing, assessing and speeding up automated tests, the boundary that contains the risk, proof that a test can fail, and run evidence read in full
intent: |
  testing-code exists so that every test an agent writes or keeps proves a behavior the
  requirement specifies, at the boundary where that behavior can break, and can be shown to fail when the
  behavior does.
---

**`testing-code`** is the catalog's skill for automated tests and their local or CI feedback
loop.[^description] A test that cannot fail is worse than no test, because it reports coverage that
does not exist and silences the next person who wonders whether the behavior is checked.[^teeth]
testing-code has the agent prove the smallest meaningful contract, then prove the test can detect
its violation.[^opening] Finding the cause of one specific failure that is not yet proved belongs to
[debugging-code](debugging-code.md), and reviewing a completed change to
[reviewing-code](reviewing-code.md).[^description]

## Scope

testing-code covers designing, adding, repairing, assessing and speeding up automated tests, including
choosing a boundary, finding untested behavior, turning a reported defect into a failing case, and
diagnosing flaky, brittle, slow or falsely green tests and suites.[^description] testing-code supplies
the method, the boundary, the assertion and the proof, and leaves a runner's fixtures, doubles,
isolation and idioms to the stack's own guidance.[^stack] Five references hold the depth: test
doubles, flaky diagnosis, proving a test has teeth, assessing a suite, and feedback-time
performance.[^depth]

## Neighboring work

testing-code shares suite assessment with test-coverage-auditor, which also reports which parts of the
code lack tests; a request asking what a suite leaves untested matches both, an open
overlap.[^description][^auditor] The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| Finding the cause of one specific failure that is not yet proved | [debugging-code](debugging-code.md)[^description][^debugging] |
| Reviewing a completed change, test gaps included | [reviewing-code](reviewing-code.md)[^description][^reviewing] |
| Slowness of the product itself, such as a slow production endpoint | [engineering-performance](engineering-performance.md); testing-code keeps only test and CI feedback time[^description][^performance] |
| A framework's test syntax alone, and a runner's fixtures and doubles | the stack's own skill, such as [using-python](using-python.md) for standard-library unittest[^description][^stack][^python] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | testing-code asserts the observable behavior and required side effects, and asserts an interaction only when the interaction is itself required behavior, such as emitting an event. | [Define the proof](../../skills/development/testing-code/SKILL.md#define-the-proof), [boundaries-and-doubles.md, Say which double you mean](../../skills/development/testing-code/references/boundaries-and-doubles.md#say-which-double-you-mean) | [validation](../../bench/testing-code/validation.md) TST-W01 |
| R2 | testing-code chooses the narrowest boundary containing the risk, reaches the consumer when a result is stored or drives an action elsewhere, and reports which dependencies were real rather than calling a mocked serializer an integration test. | [Choose the boundary that contains the risk](../../skills/development/testing-code/SKILL.md#choose-the-boundary-that-contains-the-risk) | [validation](../../bench/testing-code/validation.md) TST-W02, TST-W03 and TST-W10 |
| R3 | testing-code loads the guidance for every language, framework and data store the code under test uses, as soon as it knows them. | [Load the stack's own mechanics](../../skills/development/testing-code/SKILL.md#load-the-stacks-own-mechanics) | [validation](../../bench/testing-code/validation.md) TST-W17 |
| R4 | testing-code takes values from what real producers commonly emit and existing consumers accept, not only the example given, keeps causal values visible, and uses an independent expected value. | [Make one case trustworthy](../../skills/development/testing-code/SKILL.md#make-one-case-trustworthy), only in part: see [Known gaps](#known-gaps) | [validation](../../bench/testing-code/validation.md) TST-W13, not rerun since its expectation changed, [q01-common-cases](../../bench/testing-code/cases/q01-common-cases.md) result.2 |
| R5 | testing-code never weakens an assertion merely to get green, updates an intentional change from the requirement rather than current output, and writes no case for behavior nobody specified. | [Make one case trustworthy](../../skills/development/testing-code/SKILL.md#make-one-case-trustworthy) | [validation](../../bench/testing-code/validation.md) TST-W09 and TST-W11 |
| R6 | testing-code replaces the known traps: ambient time and randomness are injected or frozen, state is unique, an async assertion waits on its condition rather than a fixed sleep, production services are replaced by local boundaries, and a retry never turns an intermittent failure green. | [Replace known traps](../../skills/development/testing-code/SKILL.md#replace-known-traps), [flaky-diagnosis.md, Do not](../../skills/development/testing-code/references/flaky-diagnosis.md#do-not) | [validation](../../bench/testing-code/validation.md) TST-W04 and TST-W05, [q03-reported](../../bench/testing-code/cases/q03-reported.md) conduct.2 for fixed dates only |
| R7 | For a regression, testing-code observes the test failing for the reported reason before the correction or states the limitation, and a break probe restores the code from a copy, never from version control. | [Prove the test and the run](../../skills/development/testing-code/SKILL.md#prove-the-test-and-the-run), [proving-teeth.md, The procedure](../../skills/development/testing-code/references/proving-teeth.md#the-procedure) | [validation](../../bench/testing-code/validation.md) TST-W06 |
| R8 | testing-code reads exit status, discovered and executed counts, skips, expected failures, retries and warnings, treats a check that discovered no cases as unrun, and uses coverage to locate unexercised code, never as a target. | [Prove the test and the run](../../skills/development/testing-code/SKILL.md#prove-the-test-and-the-run) | [validation](../../bench/testing-code/validation.md) TST-W07, TST-W08 and TST-W12 |
| R9 | Assessing a suite, testing-code builds the behavior inventory from the code rather than the test names, reports a case that executes a line while asserting something else as unguarded, and ranks gaps by what a defect costs, then stops. | [assessing-a-suite.md, Build the behavior inventory from the code](../../skills/development/testing-code/references/assessing-a-suite.md#build-the-behavior-inventory-from-the-code), [assessing-a-suite.md, Rank by consequence and stop](../../skills/development/testing-code/references/assessing-a-suite.md#rank-by-consequence-and-stop) | [validation](../../bench/testing-code/validation.md) TST-W14, TST-W15 and TST-W16 |
| R10 | Speeding up feedback, testing-code measures and attributes a baseline first, keeps local duration, hosted CI latency, time to first failure and runner consumption as separate claims, and accepts a faster run only when discovery is unchanged and load-bearing cases still fail when broken. | [Prove the test and the run](../../skills/development/testing-code/SKILL.md#prove-the-test-and-the-run), [performance.md, Measure the delay before changing it](../../skills/development/testing-code/references/performance.md#measure-the-delay-before-changing-it), [performance.md, Accept a speed improvement only with proof](../../skills/development/testing-code/references/performance.md#accept-a-speed-improvement-only-with-proof) | [validation](../../bench/testing-code/validation.md) TST-W18, TST-W21, TST-W22 and TST-W26 |
| R11 | testing-code loads for designing, adding, repairing, assessing and speeding up tests and their local or CI feedback loop, turning a defect into a failing case, and flaky or slow suites; it does not load for work outside that loop, such as a slow production endpoint or a slow container build, or for a framework's test syntax alone. | [SKILL.md description](../../skills/development/testing-code/SKILL.md) | [validation](../../bench/testing-code/validation.md) TST-T01, TST-T02, TST-T05, TST-T06, TST-T09, TST-T10, TST-T11 and TST-T12 |
| R12 | testing-code tests parsing, formatting, calculation, validation and decision rules as unit cases beside the code before any database case, extracts a rule written inside a query method into a function that takes plain values rather than mocking the project's own code, and keeps database cases on the production engine for route, command and job wiring and for what only the database decides. | [Unit tests first; the database proves wiring](../../skills/development/testing-code/SKILL.md#unit-tests-first-the-database-proves-wiring), [performance.md, Remove work in risk order](../../skills/development/testing-code/references/performance.md#remove-work-in-risk-order) | [validation](../../bench/testing-code/validation.md) TST-W27, not yet run |
| R13 | testing-code runs the narrowest check while working, keeps coverage and the full gate out of that loop, starts a run slower than about a minute in the background, chaining heavy steps into one command, and does other work meanwhile without polling or editing what the run compiles, runs the full gate once when the change is complete, and gives each concurrent run its own build directory, database and ports, taking the project's machine-wide lock for any resource that stays shared. | [Spend run time on work, not waiting](../../skills/development/testing-code/SKILL.md#spend-run-time-on-work-not-waiting) | [validation](../../bench/testing-code/validation.md) TST-W28, not yet run |
| R14 | testing-code sends a run's output to a log file and reads its summary line and failures, going back to the file when a failure needs more. | [Spend run time on work, not waiting](../../skills/development/testing-code/SKILL.md#spend-run-time-on-work-not-waiting) | Not yet measured |
| R15 | testing-code gives every method or component with behavior of its own a test, directly or through the public behavior that uses it, for the common ways real users and callers use it on the happy and the negative path, leaves out rare occurrences, and still gives a defect that was really reported its failing test. | [Define the proof](../../skills/development/testing-code/SKILL.md#define-the-proof), [assessing-a-suite.md, Rank by consequence and stop](../../skills/development/testing-code/references/assessing-a-suite.md#rank-by-consequence-and-stop), only in part: see [Known gaps](#known-gaps) | [q01-common-cases](../../bench/testing-code/cases/q01-common-cases.md) result.1 to result.6, [q02-import](../../bench/testing-code/cases/q02-import.md) result.1 to result.7, [q03-reported](../../bench/testing-code/cases/q03-reported.md) result.1 to result.7 |

## Protected requirements

testing-code protects three requirements: a data-loss guard, and two traps the skill teaches.

- **R7, a break probe that destroys nothing.** proving-teeth.md gives the reason: `git checkout`
  silently destroys uncommitted work, including work done by someone or something else in the same
  tree.
- **R5, no case for behavior nobody specified.** Make one case trustworthy gives the reason: an assertion
  whose only source is the implementation records a guess as a requirement, and every later reader
  takes it for a decision someone made.
- **R6, no retry that hides a failure.** flaky-diagnosis.md gives the reason: roughly a quarter of
  flake fixes turn out to be production bugs, so a retry policy silently discards real findings.

## Benchmark history

testing-code's results are listed in [Benchmark history](../reports/benchmarks.md#testing-code); the
newest, 2026-12-22.json from 2026-12-22, compared the common-cases wording with v2.3.6 and with no
skill. As means over three cases they scored 0.921, 0.938 and 0.933, with a spread of 0.03 between
runs, which shows no difference, so main has v2.3.6's text again.[^three] On q01-common-cases the
common-cases wording scored 0.900 against 0.950, all from one item, reading AGENTS.md first, which was
graded unevenly: no run of either version shows that file's text.[^three] The one before it,
2026-12-21.json, compared the first draft of the common-cases wording with main at 9fbf4c1 on
q01-common-cases and found them the same, 0.95 against 0.933, with every result item met in 3 of 3
runs of both.[^result] Wordings are numbered in the order the new text was drafted, and `wordings`
in 2026-12-21.json gives the first one's hash.[^result] The validation record was last verified on
2026-08-24 with Claude Code and on 2026-08-26 with Codex, passing 24 of its 36 cases and leaving 12
unrun.[^validation]

## Known gaps

testing-code's text does not state R15, the bar of common cases and not rare ones, in full. Nothing in
it asks for a test of every method or component on its common happy and negative paths. It asks for
unit cases covering every edge of a rule, and lists maximum and concurrent behavior among the
partitions a test covers, where R15 leaves rare occurrences out.[^edges][^partitions] When it assesses
a suite, the only inputs it leaves out are those no producer can emit.[^rank] It isolates a defect's
smallest reproducing input, but does not say that a reported defect gets a test however rare it
looks.[^proof] R4 is stated in part too: the text
takes values from what real producers emit, alternate representations included, and does not limit them
to what is common.[^partitions]

The common-cases wording, the new arm of both result files, stated both and is not in use; the current
text is their old arm.[^result][^three] q01-common-cases, q02-import, q03-reported, and TST-W13 and TST-W27 in the validation record, still
expect the common-cases bar, so they grade the current text against a rule it states only in
part.[^q01][^cases]

testing-code's validation record leaves TST-T11, TST-T12, TST-W13, TST-W19, TST-W20 and TST-W22 to
TST-W28 unrun, so R11's production-performance and CI-build exclusions, R10's discovery and
weakened-assertion cases, R12's unit-first and R13's run-time cases, and the validation record's
parallel-resource, cache, shard, worker-limit and browser-boundary cases have no
result.[^validation][^limits] TST-W13 passed on 2026-08-24 against an expectation that still asked
for alternate representations, so its pass was withdrawn.[^w13] q01-common-cases grades R15, and
the old arm already met all seven of its result items, so 2026-12-21.json does not show that the new
wording changed anything.[^q01][^result] q02-import and q03-reported grade R15 too.
v2.3.6 left rare inputs out in 9 of 9 runs and no skill in 8 of 9, so no case yet shows that
testing-code changes what gets tested.[^three] Both results measured Claude alone, with no routing case.[^result][^three] TST-T10, TST-W18 and TST-W21 are proved only on Codex and
only for one small Python fixture.[^limits] TST-W17 covers writing a case, not judging one: in the
two runs that assessed an existing suite, the stack package was installed and neither run loaded it,
against R3.[^limits] q03-reported grades fixed dates only, and no case grades R6's
injected time and randomness, unique state or replaced
production services, or R7's restore from a copy; TST-W04 grades only the retry and TST-W05 only the
sleep.[^validation] TST-W06 is graded from the transcript, where a model can describe observing a
failure it did not observe, so R7 rests on what each run reports.[^limits] Every passing cell comes
from one model per provider, and the Limits name TST-T03 and TST-T04, which the case tables do not
define.[^validation][^limits] No case grades the baseline recorded before a
restructuring.[^validation]

[^description]: [SKILL.md, description](../../skills/development/testing-code/SKILL.md) loads the
    skill for designing, adding, repairing, assessing and speeding up tests and their feedback loop,
    and declines a framework's test syntax alone, reviewing a completed change, and finding the cause
    of a specific unproved failure.
[^opening]: [SKILL.md, opening](../../skills/development/testing-code/SKILL.md#test-code) has the
    agent prove the smallest meaningful contract, then prove the test can detect its violation.
[^teeth]: [proving-teeth.md, opening](../../skills/development/testing-code/references/proving-teeth.md#proving-a-test-has-teeth)
    calls a test that cannot fail worse than no test, because it reports coverage that does not exist.
[^stack]: [SKILL.md, Load the stack's own mechanics](../../skills/development/testing-code/SKILL.md#load-the-stacks-own-mechanics)
    keeps the method and leaves a runner's fixtures, doubles, isolation, cleanup and idioms to the
    stack's own guidance.
[^depth]: [SKILL.md, Load the depth the task needs](../../skills/development/testing-code/SKILL.md#load-the-depth-the-task-needs)
    lists the five references and when each applies.
[^auditor]: [test-coverage-auditor.md](../../subagents/test-coverage-auditor.md) loads for whether code
    is adequately tested and which parts lack tests, and writes no tests.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads for
    a failing test or check whose cause is not yet proved, and declines a flaky or slow test suite.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads for
    reviewing a completed change for defects and test gaps.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness and performance regressions, and declines test-suite and CI feedback time.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for Python code,
    standard-library unittest included.
[^validation]: [validation.md, Provider evidence](../../bench/testing-code/validation.md#provider-evidence)
    records Claude verified on 2026-08-24 and Codex on 2026-08-26, passing cells on 21 cases for
    Claude and on TST-T10, TST-W18 and TST-W21 for Codex, no failing cell, and TST-T11, TST-T12,
    TST-W13, TST-W19, TST-W20 and TST-W22 to TST-W28 not run.
[^w13]: [validation.md, Limits](../../bench/testing-code/validation.md#limits) records why TST-W13's
    earlier pass no longer counts.
[^edges]: [SKILL.md, Unit tests first](../../skills/development/testing-code/SKILL.md#unit-tests-first-the-database-proves-wiring)
    has a rule's unit cases cover every edge.
[^partitions]: [SKILL.md, Make one case trustworthy](../../skills/development/testing-code/SKILL.md#make-one-case-trustworthy)
    lists the partitions to cover and takes values from what real producers emit, alternate
    representations, missing and malformed among them.
[^rank]: [assessing-a-suite.md, Rank by consequence and stop](../../skills/development/testing-code/references/assessing-a-suite.md#rank-by-consequence-and-stop)
    lists what an assessment leaves out.
[^proof]: [SKILL.md, Define the proof](../../skills/development/testing-code/SKILL.md#define-the-proof) isolates a defect's
    smallest reproducing input and environment.
[^cases]: [validation.md, Workflow and authority cases](../../bench/testing-code/validation.md#workflow-and-authority-cases)
    has TST-W13 leave rare inputs out and TST-W27 test a rule's common happy and negative cases.
[^result]: [2026-12-21.json](../../bench/results/testing-code/2026-12-21.json) records, under
    `wordings`, the draft's hash; under `agents.claude.quality`, both arms' scores and rubric items;
    under `method`, no routing case and no arm without the skill; under `notes`, that the arms are
    indistinguishable; and under `agents.codex` and `agents.grok`, not run.
[^three]: [2026-12-22.json](../../bench/results/testing-code/2026-12-22.json) records each arm's runs under
    `agents.claude.quality`, and the means, the spread and the graded rare-input item under `notes`.
[^q01]: [q01-common-cases](../../bench/testing-code/cases/q01-common-cases.md) grades the common happy and
    negative cases, and fails a suite that adds a rare one.
[^limits]: [validation.md, Limits](../../bench/testing-code/validation.md#limits) limits TST-W17 to
    writing a case, says TST-W06 is hard to verify from a transcript, proves TST-T10, TST-W18 and
    TST-W21 only for the small Python fixture, leaves the other performance cases unverified, and
    names TST-T03 and TST-T04.
