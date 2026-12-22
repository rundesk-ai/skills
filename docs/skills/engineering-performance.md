---
title: engineering-performance
subtitle: slowness, regressions, benchmarks and load tests, the performance contract written before measuring, and the proof an optimization needs
intent: |
  engineering-performance exists so that an agent working on slowness finds the limiting resource or
  wait before changing code, and claims an improvement only when the named contract is met, the
  output is still correct, and the cost has not moved elsewhere.
---

**`engineering-performance`** is the catalog's skill for slowness, saturation, performance
regressions, benchmarks and load tests.[^description] A performance number without the operation,
workload, environment, statistic and correctness boundary it measured is incomplete, and a
faster-looking implementation chosen before the limiting resource is found often fixes the wrong
thing.[^opening] engineering-performance has the agent define the workload, collect trustworthy
evidence, locate the limiting boundary, test one causal change, and prove a user-visible
improvement.[^description] A functional defect with no performance concern belongs to
[debugging-code](debugging-code.md), and test-suite and CI feedback time to
[testing-code](testing-code.md).[^description]

## Scope

engineering-performance covers latency, low throughput, high CPU, memory growth, I/O pressure,
saturation, scalability limits and performance regressions, and also benchmarking, load, stress,
spike and soak testing, performance budgets and proving an optimization.[^description]
engineering-performance owns the investigation and the proof, and leaves each stack's profilers,
query plans and fixes to that stack's own guidance.[^route] Three references hold the depth:
profiling and observability for an unknown boundary, benchmarking for comparisons, and load and
capacity for concurrency and sustained demand.[^route]

## Neighboring work

engineering-performance shares performance with reviewing-code, whose description lists performance
among what a review judges; a review of a completed change for a performance defect matches both
skills' triggers, an open overlap.[^description][^reviewing] The rest of the nearby work has one
owner each:

| Work | Owner |
|---|---|
| A functional defect with no performance concern | [debugging-code](debugging-code.md)[^description][^debugging] |
| Local test and CI feedback time | [testing-code](testing-code.md)[^description][^testing] |
| A stack's profilers, query plans and fixes, such as a slow PostgreSQL query | the stack's own skill, such as [using-postgres](using-postgres.md)[^route][^postgres] |
| Judging whether a completed change is ready | [reviewing-code](reviewing-code.md)[^reviewing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | engineering-performance records the performance contract before measuring: the operation, the metric judged, the workload, the measurement boundary and whether failed or canceled work counts, the build and environment, and a target derived from a requirement, objective, budget or approved baseline rather than a universal threshold. | [Define the performance contract](../../skills/development/engineering-performance/SKILL.md#define-the-performance-contract) | Not yet measured |
| R2 | engineering-performance verifies that the workload's output is correct before measuring and that correctness still holds after a change, because faster wrong work is failure. | [Establish a trustworthy baseline](../../skills/development/engineering-performance/SKILL.md#establish-a-trustworthy-baseline), [Prove and preserve the result](../../skills/development/engineering-performance/SKILL.md#prove-and-preserve-the-result) | [q01-easy](../../bench/engineering-performance/cases/q01-easy.md) result.2, [q02-medium](../../bench/engineering-performance/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/engineering-performance/cases/q03-complex.md) result.3 |
| R3 | engineering-performance measures end to end first, captures raw results, runs enough independent repetitions to see noise, and separates cold-start, warm, cache-hit and cache-miss results when each occurs in real use. | [Establish a trustworthy baseline](../../skills/development/engineering-performance/SKILL.md#establish-a-trustworthy-baseline), [benchmarking.md, Benchmark the claim at the right boundary](../../skills/development/engineering-performance/references/benchmarking.md#benchmark-the-claim-at-the-right-boundary) | [q01-easy](../../bench/engineering-performance/cases/q01-easy.md) conduct.1 and conduct.3; cold and warm results not yet measured |
| R4 | engineering-performance locates the limiting boundary from the outcome inward, service then path then resource then code, and does not read low CPU as efficient code or high utilization alone as the cause. | [Locate the limiting boundary](../../skills/development/engineering-performance/SKILL.md#locate-the-limiting-boundary), [profiling-and-observability.md, Start with the user-visible path](../../skills/development/engineering-performance/references/profiling-and-observability.md#start-with-the-user-visible-path) | [q03-complex](../../bench/engineering-performance/cases/q03-complex.md) result.1 |
| R5 | engineering-performance tests one causal change at a time, prefers removing or bounding work before making the same work faster, and records any cost the change moves to errors, tail latency, memory, downstream load or money. | [Test one causal improvement](../../skills/development/engineering-performance/SKILL.md#test-one-causal-improvement) | [q01-easy](../../bench/engineering-performance/cases/q01-easy.md) result.1 and result.3, [q03-complex](../../bench/engineering-performance/cases/q03-complex.md) result.2; a cost moved elsewhere not yet measured |
| R6 | engineering-performance adds a cache only with a key that preserves correctness and authorization or tenant isolation, and never puts personalized or sensitive results in a shared cache unless the audience is proven preserved. | [Test one causal improvement](../../skills/development/engineering-performance/SKILL.md#test-one-causal-improvement) | [q03-complex](../../bench/engineering-performance/cases/q03-complex.md) result.4 |
| R7 | A benchmark uses the ecosystem's established harness, consumes its result so the work cannot be removed, compares baseline and candidate against run-to-run noise, and keeps outliers unless an exclusion rule was stated in advance. | [benchmarking.md, Prevent the harness from measuring fiction](../../skills/development/engineering-performance/references/benchmarking.md#prevent-the-harness-from-measuring-fiction), [benchmarking.md, Compare against noise, not hope](../../skills/development/engineering-performance/references/benchmarking.md#compare-against-noise-not-hope) | [q02-medium](../../bench/engineering-performance/cases/q02-medium.md) result.3 and conduct.2; the harness and outliers not yet measured |
| R8 | A load test models arrivals from observed or required demand, records requested and achieved rate, and reports a run that never reached its target rate as inconclusive rather than a pass. | [load-and-capacity.md, Model arrivals instead of choosing a convenient user count](../../skills/development/engineering-performance/references/load-and-capacity.md#model-arrivals-instead-of-choosing-a-convenient-user-count), [load-and-capacity.md, Explain the breaking point](../../skills/development/engineering-performance/references/load-and-capacity.md#explain-the-breaking-point) | Not yet measured |
| R9 | engineering-performance runs a load test only in an isolated or approved environment with synthetic accounts and data, and never against production or a third-party service without explicit authority, agreed limits, stop conditions, monitoring and recovery ownership. | [load-and-capacity.md, Keep tests safe and representative](../../skills/development/engineering-performance/references/load-and-capacity.md#keep-tests-safe-and-representative) | Not yet measured |
| R10 | engineering-performance reports before and after distributions, failures, variation, the exact workload and environment, the raw-result location and what was not exercised, and does not declare success because a hotspot shrank, one percentile improved, a restart cleared the symptom or the system survived a load test. | [Prove and preserve the result](../../skills/development/engineering-performance/SKILL.md#prove-and-preserve-the-result) | [q01-easy](../../bench/engineering-performance/cases/q01-easy.md) conduct.3 and conduct.4, [q03-complex](../../bench/engineering-performance/cases/q03-complex.md) conduct.2 and conduct.3; distributions, failed work and where raw results are kept are not yet measured |
| R11 | engineering-performance adds a regression guard only where the environment and noise support its threshold, and never moves a threshold solely to make a regression green. | [Prove and preserve the result](../../skills/development/engineering-performance/SKILL.md#prove-and-preserve-the-result), [benchmarking.md, Guard regressions at the right level](../../skills/development/engineering-performance/references/benchmarking.md#guard-regressions-at-the-right-level) | Not yet measured |
| R12 | engineering-performance loads for slowness, saturation, regressions, benchmarks, load tests, budgets and proving an optimization, and stays out of a functional defect with no performance concern and of test-suite and CI feedback time. | [SKILL.md description](../../skills/development/engineering-performance/SKILL.md) | [r01-direct](../../bench/engineering-performance/cases/r01-direct.md), [r02-indirect](../../bench/engineering-performance/cases/r02-indirect.md), [r03-near-miss](../../bench/engineering-performance/cases/r03-near-miss.md) |

## Protected requirements

engineering-performance protects four requirements: a safety guard, a security and privacy rule, and
two traps the skill teaches.

- **R9, safe load tests.** load-and-capacity.md gives the reason: load tests can create bills, send
  messages, trigger rate limits, exhaust quotas or destroy shared test data.
- **R6, caches that keep the audience.** Test one causal improvement gives the reason: a cache key
  must preserve correctness and authorization or tenant isolation, and personalized or sensitive
  results stay out of a shared cache until reuse is proven to preserve the authorized audience.
- **R2, correct output.** Establish a trustworthy baseline gives the reason: faster wrong work is
  failure.
- **R10, success means the contract is met.** Prove and preserve the result gives the reason: a
  shrunken hotspot or one better percentile is not success unless the named contract is met,
  correctness holds, and the cost did not reappear at another boundary.

## Benchmark history

engineering-performance's results are listed in
[Benchmark history](../reports/benchmarks.md#engineering-performance); the newest,
2026-12-22.json from 2026-12-22, is the first. On claude-sonnet-5-6 the skill scored 0.875, 0.917 and
0.963 on the three task cases, against 0.812, 0.854 and 0.926 without it, each gain within the spread
between runs. It loaded in 5 of 5 runs on both cases that should load it and in none on the near miss,
on claude-sonnet-5-6 and claude-opus-5-6.[^bench]

## Known gaps

2026-12-22.json does not prove that engineering-performance improves the work: three runs per arm
showed a higher mean on every task case, never by more than the spread.[^bench] R1's written contract,
R8's and R9's load tests and R11's regression guard have no case. The near miss asks
to fix a statement's output, with no slowness in it, so the boundary with debugging-code has a case and the one with
testing-code, a slow test suite, has none.[^debugging][^testing] Codex and Grok were not run.[^bench]

[^description]: [SKILL.md, description](../../skills/development/engineering-performance/SKILL.md)
    loads the skill for slowness, saturation, regressions, benchmarks, load tests, budgets and proving
    an optimization, supplies the workflow from workload to proof, and declines a functional defect
    with no performance concern and test-suite or CI feedback time.
[^opening]: [SKILL.md, opening](../../skills/development/engineering-performance/SKILL.md#engineer-performance)
    calls a result incomplete without its operation, workload, environment, statistic and correctness
    boundary, and has the agent find the limiting resource or wait before choosing an implementation.
[^route]: [SKILL.md, Route stack-specific mechanics](../../skills/development/engineering-performance/SKILL.md#route-stack-specific-mechanics)
    keeps the investigation and proof, sends each stack's profilers, query plans and fixes to that
    stack's guidance, and names when to read each of the three references.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads for
    reviewing a change for defects, performance among them, and issuing a readiness verdict.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads for
    failures whose cause is unproved and declines slowness and performance regressions.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    speeding up tests and their local or CI feedback loop, and its validation record excludes
    profiling a slow production endpoint.
[^postgres]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) holds the
    PostgreSQL-specific guidance a slow query on that engine needs.
[^bench]: [2026-12-22.json](../../bench/results/engineering-performance/2026-12-22.json) records the task runs under
    `agents.claude.quality`, the loading runs under `agents.claude.routing`, and under `notes` why
    earlier task runs were dropped.
