---
name: testing-code
description: Use when designing, adding, repairing, assessing, or speeding up automated tests and their local or CI feedback loop, including choosing a boundary, finding untested behavior, turning a reported defect into a failing case, or diagnosing flaky, brittle, slow, or falsely green tests and suites. It supplies a runner-neutral workflow for deterministic cases, trustworthy assertions, measured feedback-time changes, and auditable evidence. Do not use it for a framework's test syntax alone, to review a completed change, or to find the cause of one specific failure that is not yet proved, which is debugging.
---

# Test code

Prove the smallest meaningful contract, then prove the test can detect its violation.

## Define the proof

1. Read repository rules, test commands, nearby tests, and the authoritative requirement.
2. State the observable behavior, required side effects, and risk if it breaks.
3. List the cases: every method or component in the task's scope that has behavior of its own gets a
   test, directly or through the public behavior that uses it, for the common ways real users and
   callers use it. Cover the happy path and the negative one: invalid input, refused access, a failure
   that normally happens.
4. Leave out rare occurrences, such as one odd unicode character: each case costs upkeep and run time,
   and real users never meet the failure it guards.
5. Search existing tests by behavior; add only missing proof.
6. For a defect that was really reported, isolate the smallest reproducing input and environment, and
   give it a failing test however rare it looks.

```text
Good: assert the public result and required state change.
Bad:  assert a private collaborator was called before another, although users cannot observe it.
```

Assert an interaction only when it is required behavior, such as emitting an event or avoiding an
expensive boundary.

## Load the stack's own mechanics

This skill supplies the method — the boundary, the assertion, and the proof. A runner's fixtures,
doubles, isolation, cleanup, and the idioms a reviewer of that stack expects belong to that stack's
own guidance.

Load the guidance for every language, framework, and data store the code under test uses, as soon as
you know what they are. A framework and the database under it are two stacks, not one. None of that
guidance needs to be installed for the method here to work.

## Choose the boundary that contains the risk

| Boundary | Prove |
|---|---|
| Unit | Decision, transformation, invariant, or error path without infrastructure. |
| Integration | Wiring to a real local boundary such as persistence, filesystem, queue, network, process, or serializer. |
| Contract | Producer and consumer agree on the messages and formats each uses. |
| End to end | A few critical journeys or wiring decisions narrower tests cannot establish. |

Prefer the narrowest boundary containing the risk. Add a wider case only when it answers another
question; do not replay every case through the full system. Report what ran and which
dependencies were real because labels vary.

The risk is not always where the code changed. When a local result is stored, or decides an action
somewhere else, the narrowest boundary containing it reaches that consumer: prove the transformation
in a unit and the consequence where it lands. A unit case alone reports a transformation as correct
while the state or action it drives is wrong.

```text
Good: use the real serializer to prove its stored format.
Bad:  mock the serializer and call the result an integration test.
```

### Unit tests first; the database proves wiring

A database stores the application's state; the rules belong in code that takes data, so a rule is
tested by passing it data. A database-backed case is a feature test: it costs a migrated database, a
connection and often seconds, so it proves what only the database can. A rule tested only through
the database is slow to run and leaves common cases untested, because each one costs a full setup.

1. **Test rules as units first.** Parsing, formatting, calculation, validation, state transitions
   and output shaping get unit cases beside the code, on the happy and negative paths: they run in
   milliseconds and fail on the line that broke.
2. **Extract a rule that sits inside a query method.** Move it into a small function that takes
   plain values and returns a result, with callers unchanged, then unit-test it. Pass it the
   facts (a date, an amount), not a yes or no the query decided, or part of the rule stays in
   the query. Never mock the
   project's own code to reach it: a mock of your own query tests the mock.
3. **Then add database cases for the business requirement:** one per route, command or job path
   to prove the wiring, plus SQL, constraints, transactions, locks, races ordinary
   traffic causes, and query plans.
4. **Keep the production engine** for those. A lighter database runs different SQL, so a pass
   there proves nothing about the one in production.

Fake only services outside the project (payment, mail, a remote API).

## Make one case trustworthy

- Arrange only relevant state, perform one action, and assert the contract.
- Name the condition and behavior; make failures print useful expected and actual values. A case
  that starts a server or process prints that process's warnings and errors when it fails; CI
  otherwise shows the assertion and never the cause.
- Take the values from what real producers commonly emit and existing consumers accept, not only from
  the one example the assignment happened to give.
- Keep causal values visible. Helpers hide noise, not why the case passes.
- Use an independent expected value or oracle. Duplicating production logic can make both wrong.

Never weaken an assertion merely to get green. When behavior changes intentionally, update it from
the requirement—not current output. Never write a case for behavior nobody specified: an assertion
whose only source is the implementation records a guess as a requirement, and every later reader
takes it for a decision someone made.

Restructuring is a change whose requirement is the current output: every observable answer stays
as it was. Before restructuring code that serves many inputs, record what it returns, prints, and
stores for a fixed set of inputs, and compare after. Change a recorded answer only for an approved
change in behavior, and say in the case that it records what the code did, so nobody later reads it
as a decision.

## Replace known traps

| Avoid | Do instead | Prove the replacement |
|---|---|---|
| Ambient time, locale, randomness, environment, identifiers, or scheduling | Inject or freeze inputs; record seeds | Re-run the seed and boundaries |
| Shared state or order-dependent cleanup | Use unique state; register cleanup on acquisition | Run alone, reordered, and in parallel |
| Production services or data | Use a real local dependency, hermetic service, contract, or maintained fake | Name the real boundary; test drift separately |
| Mock choreography for computation | Stub inputs; mock only an observable interaction against its real interface | Refactor internals; behavior tests stay green |
| Fixed sleep before an async assertion | Wait for the event or condition with a diagnostic timeout | Delay the operation; completion follows the event |
| Retry that converts intermittent failure to green | Preserve seed, order, timing, logs, and artifacts; fix the cause | Repeat the failing conditions; report retries |

A flaky result is a defect in the test, system, runner, or environment. Quarantine may protect the
main signal temporarily; keep the failure visible and owned.

## Spend run time on work, not waiting

The owner pays for your time and the machine's, so a suite you sit watching wastes both.

- **While working, run the narrowest check:** the changed case, then its file or package. Keep
  coverage, mutation testing and the full gate out of this loop, because instrumentation rebuilds
  far more than the edit touched.
- **Start anything slower than about a minute in the background,** and do the docs, the README or
  the report while it runs, editing nothing the run compiles or tests. Come back when it reports;
  never poll it or sleep on it.
- **Run one heavy job at a time.** Chain the slow steps (lint, build, full suite, coverage) into
  one background command, because two builds at once compete for the same cores and both run
  slower.
- **Send a run's output to a log file** and read its summary line and its failures, not the whole
  log: a full suite's output can fill much of an agent's context and stays there. Go back to the
  file for more when a failure needs it.
- **Run the full gate once,** when the change is complete and before handing it over or
  committing, because a gate after every edit repeats work the narrow check already did.
- **Run on your own resources,** because runs sharing a build directory, a database or a port
  slow or break each other. Give each run its own, as the project's scripts allow. Where a
  resource stays shared, such as one database server, every run that reaches it takes the
  project's machine-wide lock, the baseline and a single test included.
- **Measure a run that got slower** with [performance.md](references/performance.md) before
  accepting it or working around it, because the cause is usually setup or contention rather
  than the tests.

## Prove the test and the run

1. For a regression, observe failure for the reported reason before the correction. If that is unsafe
   or impractical, state the limitation instead of claiming the defect was reproduced.
2. Run the changed case, containing suite, then required broader checks.
3. Read exit status, discovery/execution counts, skips, expected failures, retries, and warnings. A
   check that builds its cases from fixtures, generation, or discovery reports how many it exercised;
   one that found none did not run, whatever it returned.

```text
Good: exit 0; 37 discovered, 37 executed, 0 skipped; new regression passed.
Bad:  "green"; 0 discovered, or the relevant case skipped because its dependency was absent.
```

Coverage locates unexercised code; it does not prove assertions or justify an invented target.

For performance work, keep local duration, hosted CI latency, time to first failure, and runner
consumption as separate claims. Name only the metric observed: a local benchmark cannot prove hosted
CI latency, and removing parallel duplicate work reduces cost rather than the critical path unless
queue or resource contention was measured.

Report the behavior, boundary, command, result, counts, real dependencies, and unresolved paths. Do
not claim more than the evidence covers.

## Load the depth the task needs

- [boundaries-and-doubles.md](references/boundaries-and-doubles.md) — the double vocabulary, stub
  versus mock, and which dependencies to keep real.
- [flaky-diagnosis.md](references/flaky-diagnosis.md) — reproducing a flake, isolating which axis
  causes it, and fixing by category.
- [proving-teeth.md](references/proving-teeth.md) — breaking the code to prove the test detects it,
  safely, and what a false pass looks like.
- [assessing-a-suite.md](references/assessing-a-suite.md) — judging what an existing suite protects
  and what it leaves unguarded, when the task is to assess coverage rather than to add a case.
- [performance.md](references/performance.md) — measuring and reducing local test and CI feedback
  time without weakening coverage, isolation, or failure evidence.

Read [the source map](references/sources.md) when auditing, changing, or extending these rules.
