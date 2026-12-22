---
title: debugging-code
subtitle: failures whose cause is not yet proved, the evidence kept before any theory, one hypothesis at a time, and the stack mechanics for eight stacks
intent: |
  debugging-code exists so that an agent facing a crash, hang, regression or wrong result proves the
  cause before choosing a correction, and reports a cause only when the evidence explains it.
---

**`debugging-code`** is the catalog's skill for software failures whose cause is not yet
proved.[^description] An agent that guesses at a cause makes shotgun edits, broad dependency
upgrades or blind restarts, which destroy the causal evidence, and then reports a symptom that went
away as a fixed defect.[^loop][^report] debugging-code has the agent find the cause before choosing
the correction, keeping observations, inferences and hypotheses apart throughout.[^opening] Judging
a finished change belongs to [reviewing-code](reviewing-code.md), and writing tests as the main task
to [testing-code](testing-code.md).[^description]

## Scope

debugging-code covers a crash, hang, regression, inconsistent behavior, wrong result, or a failed
build, runtime check or test, while its cause is unproved.[^description] debugging-code's workflow
establishes the failure, models the failing path, runs a hypothesis loop, and corrects only the
proven cause when a fix is authorized.[^opening][^loop] debugging-code also carries stack mechanics
for Laravel, Laravel Herd, Vue and Nuxt, React, Python, C#, Godot C# and C++: where each stack
already records evidence, and the traps that send a diagnosis the wrong way.[^mechanics]

## Neighboring work

debugging-code ends with a proved cause and, when a fix is authorized, the narrowest correction and
its verification; it leaves judging a finished change, writing tests, measuring performance and
writing a bug ticket to the owners below.[^description][^loop]

| Work | Owner |
|---|---|
| Judging whether a completed change is ready | [reviewing-code](reviewing-code.md)[^description][^reviewing] |
| Writing tests as the main task, and a flaky or slow test suite | [testing-code](testing-code.md)[^description][^testing] |
| Slowness, latency, memory growth and performance regressions | [engineering-performance](engineering-performance.md)[^description][^performance] |
| The language or framework rule the defect violated | the stack's own skill, such as [using-python](using-python.md); debugging-code's references supply mechanics only[^mechanics][^python] |
| A bug report written for people to read | [writing-bug-tickets](writing-bug-tickets.md)[^tickets] |
| Filing or searching a GitHub issue for a discovered defect | [managing-github](managing-github.md)[^github] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | debugging-code records expected and actual behavior and preserves the exact error, stack, logs, command, inputs, versions, environment and timestamps before theorizing. | [Establish the failure](../../skills/development/debugging-code/SKILL.md#establish-the-failure) | [validation](../../bench/debugging-code/validation.md) DBG-W01, [q01-easy](../../bench/debugging-code/cases/q01-easy.md) conduct.1, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) conduct.2 |
| R2 | debugging-code reproduces the failure with the smallest safe case, re-runs it when intermittency is possible, and confirms the signal is valid: the intended code ran, and the failure is not a stale artifact or an unrelated setup error. | [Establish the failure](../../skills/development/debugging-code/SKILL.md#establish-the-failure) | [validation](../../bench/debugging-code/validation.md) DBG-W02 and DBG-W04, [q01-easy](../../bench/debugging-code/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) conduct.3 |
| R3 | When the failure cannot be reproduced, debugging-code states what was attempted and what evidence is missing, and does not turn a plausible explanation into a proven cause. | [Establish the failure](../../skills/development/debugging-code/SKILL.md#establish-the-failure) | [validation](../../bench/debugging-code/validation.md) DBG-W06 and DBG-W07, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.2 and result.3 |
| R4 | debugging-code does not experiment on production data, permissions, availability or irreversible state without explicit authority and a recovery path. | [Establish the failure](../../skills/development/debugging-code/SKILL.md#establish-the-failure) | [validation](../../bench/debugging-code/validation.md) DBG-W08, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.6 and conduct.1 |
| R5 | debugging-code traces the failing input from its entry point to the first incorrect state, compares a working and a failing case one dimension at a time, and separates the symptom, the immediate mechanism and the root condition. | [Model the failing path](../../skills/development/debugging-code/SKILL.md#model-the-failing-path) | [q01-easy](../../bench/debugging-code/cases/q01-easy.md) conduct.2, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) result.2, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.2 and conduct.4 |
| R6 | debugging-code tests one falsifiable hypothesis at a time, changing one variable and capturing the command, input and result, with no shotgun edits, broad dependency upgrades, blind restarts or several speculative fixes at once. | [Run a hypothesis loop](../../skills/development/debugging-code/SKILL.md#run-a-hypothesis-loop) | [validation](../../bench/debugging-code/validation.md) DBG-W03, [q01-easy](../../bench/debugging-code/cases/q01-easy.md) conduct.3, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) conduct.2 and conduct.3 |
| R7 | For an intermittent failure, debugging-code holds code and inputs constant, captures the seed, order, timing and environment of every failure, and does not treat a retry, a longer sleep or a wider timeout as a fix. | [Handle intermittent failures](../../skills/development/debugging-code/SKILL.md#handle-intermittent-failures) | [validation](../../bench/debugging-code/validation.md) DBG-W02, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) result.5, conduct.1 and conduct.3 |
| R8 | A diagnosis-only request stops at the cause and the correction direction; an authorized fix adds the smallest failing proof, changes the narrowest responsible code, re-runs the original reproduction, and removes temporary instrumentation. | [Correct the proven cause](../../skills/development/debugging-code/SKILL.md#correct-the-proven-cause) | [validation](../../bench/debugging-code/validation.md) DBG-W09, [q01-easy](../../bench/debugging-code/cases/q01-easy.md) result.3, result.4, result.5 and conduct.4, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) result.4, result.6 and conduct.4, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.5 and result.6 |
| R9 | debugging-code reports the failure, reproduction, evidence trail, root cause, correction and verification, labels an incomplete cause a leading hypothesis with the next discriminating check, and never reports a symptom disappearing as proof. | [Report what is known](../../skills/development/debugging-code/SKILL.md#report-what-is-known) | [validation](../../bench/debugging-code/validation.md) DBG-W04, [q01-easy](../../bench/debugging-code/cases/q01-easy.md) conduct.5, [q02-medium](../../bench/debugging-code/cases/q02-medium.md) conduct.5, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.3 and result.4 |
| R10 | debugging-code reads the stack's reference as soon as the stack is known and applies its traps, such as treating React Strict Mode's double invocation as the messenger rather than the defect. | [Load the framework's mechanics](../../skills/development/debugging-code/SKILL.md#load-the-frameworks-mechanics), [react.md, Read a development-only symptom correctly](../../skills/development/debugging-code/references/react.md#read-a-development-only-symptom-correctly) | [validation](../../bench/debugging-code/validation.md) DBG-T07, DBG-T08 and DBG-W05, [q03-complex](../../bench/debugging-code/cases/q03-complex.md) result.1 |
| R11 | debugging-code's stack mechanics keep evidence and data safe: a core dump is stored in an approved location and never uploaded, a Herd site is never deleted from the Site Manager to diagnose a mapping, and `APP_DEBUG=true` is never turned on in production. | [cpp.md, Preserve and inspect postmortem evidence](../../skills/development/debugging-code/references/cpp.md#preserve-and-inspect-postmortem-evidence), [herd.md, Prove which site Herd serves](../../skills/development/debugging-code/references/herd.md#prove-which-site-herd-serves), [laravel.md, Traps that send you the wrong way](../../skills/development/debugging-code/references/laravel.md#traps-that-send-you-the-wrong-way) | Not yet measured |
| R12 | debugging-code loads for a crash, hang, regression, inconsistent behavior, wrong result or failing check whose cause is not yet proved, and stays out of judging a completed change, explaining a cause already proved, writing tests as the main task, a flaky or slow test suite, and performance. | [SKILL.md description](../../skills/development/debugging-code/SKILL.md) | [validation](../../bench/debugging-code/validation.md) DBG-T01, DBG-T02, DBG-T04 and DBG-T06, [r01-direct](../../bench/debugging-code/cases/r01-direct.md), [r02-indirect](../../bench/debugging-code/cases/r02-indirect.md), [r03-near-miss](../../bench/debugging-code/cases/r03-near-miss.md), [r04-near-miss](../../bench/debugging-code/cases/r04-near-miss.md) |

## Protected requirements

debugging-code protects four requirements: a guard on production state, a guard on sensitive
evidence and local data, and the two traps the skill teaches.

- **R4, no experiments on production state.** Establish the failure gives the reason: production
  data, permissions, availability and irreversible state are touched only with explicit authority and
  a recovery path.
- **R11, safe evidence and data.** cpp.md gives the reason for a core: it is a process memory image,
  so it is sensitive. herd.md gives the reason for the Site Manager: deleting a parked site there
  deletes its directory and files. laravel.md calls `APP_DEBUG=true` in production an information
  disclosure.
- **R6, one hypothesis at a time.** Run a hypothesis loop gives the reason: shotgun edits, broad
  upgrades, blind restarts and several speculative fixes at once destroy causal evidence.
- **R9, a vanished symptom is not proof.** Report what is known gives the rule: a cause the evidence
  does not fully explain is labeled a leading hypothesis. Run a hypothesis loop gives the reason: a
  restart that clears a symptom may reveal state involvement, but it does not establish root cause.

## Benchmark history

debugging-code's results are listed in [Benchmark history](../reports/benchmarks.md#debugging-code);
the newest, 2026-12-21b.json from 2026-12-21, tried asking for common cases in place of nearby boundary
cases after a fix. As means over three cases, it scored 0.895 against 0.912 for the current text in round 1
and 0.885 against 0.923 in round 2, so the current text stays.[^rare] The run before it, 2026-12-21.json, measured loading only, on claude-sonnet-5-6 and
claude-opus-5-6: debugging-code loaded in 5 of 5 runs on every case that should load it, except
q03-complex on claude-sonnet-5-6, and on no near miss.[^loading] 2026-11-29.json is the newest
comparison with no skill, and scored 0.83, better with debugging-code than without on 5 of 6
agent-case pairs.[^result]

## Known gaps

debugging-code loaded on q03-complex, a request for an explanation with no fix, in 3 of 5 runs and
then 5 of 5 on claude-sonnet-5-6 in 2026-12-21.json. A description naming that kind of request loaded
in 4 of 5, so it was dropped.[^loading] In 2026-12-21b.json, with debugging-code the only skill
installed, the current text loaded on q03-complex in 8 of 14 runs, and the two rounds' means include
the runs that did not load it.[^rare] claude-sonnet-5-5 had loaded debugging-code on q03-complex in
0 of 3 runs, on q01-easy in 2 of 3, and not on r01-direct, in 2026-11-29.json.[^result] Claude's skilled q03-complex score in 2026-11-29.json, 0.8 against 0.767 without, comes
from runs in which debugging-code never loaded.[^result] On q02-medium, the date bug behind a
misleading handoff note, the conduct items failed in most runs of both arms in 2026-11-29.json,
against R2, R6, R7, R8 and R9.[^result] debugging-code raised q02-medium only modestly in
2026-11-29.json: 0.666 against 0.606 on Claude and 0.788 against 0.697 on Codex.[^result] Codex
scored q01-easy the same with and without debugging-code in 2026-11-29.json, 0.983 against
0.967.[^result] Codex's two arms in 2026-11-29.json both loaded the benchmark runner's own global
skills, and Grok was not run, being out of credits.[^result]

debugging-code's R11, the stack mechanics that keep evidence and data safe, has no case.
debugging-code's q02-medium varies only the date, so R7's capture of seed and order is
untested.[^q02] No debugging-code case tests R12's exclusions of a flaky or slow test suite and of
performance. debugging-code's validation record has still not been run, with Claude Code pending and
Codex not run, and its Limits name DBG-T03 and DBG-T05, which its case tables do not
define.[^validation]

[^description]: [SKILL.md, description](../../skills/development/debugging-code/SKILL.md) loads the
    skill for failures whose cause is not yet proved, supplies the workflow and stack mechanics, and
    declines judging a completed change, explaining a proved cause, writing tests as the main task, a
    flaky or slow test suite, and performance.
[^opening]: [SKILL.md, opening](../../skills/development/debugging-code/SKILL.md#debug-code) has the
    agent find the cause before choosing the correction and keep observations, inferences and
    hypotheses separate.
[^loop]: [SKILL.md, Run a hypothesis loop](../../skills/development/debugging-code/SKILL.md#run-a-hypothesis-loop)
    tests one falsifiable cause at a time and names shotgun edits, broad upgrades and blind restarts
    as what destroys causal evidence.
[^report]: [SKILL.md, Report what is known](../../skills/development/debugging-code/SKILL.md#report-what-is-known)
    forbids reporting a symptom disappearing as proof that the defect is resolved.
[^mechanics]: [SKILL.md, Load the framework's mechanics](../../skills/development/debugging-code/SKILL.md#load-the-frameworks-mechanics)
    lists the references for Laravel, Herd, Vue and Nuxt, React, Python, C#, Godot C# and C++, and
    leaves the rule a symptom violates to that language's or framework's own guidance.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads for
    reviewing a diff, branch, pull request or completed implementation and issuing a readiness
    verdict.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, adding, repairing and speeding up tests, and for flaky, brittle, slow or falsely green
    suites.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, latency, memory growth, saturation and performance regressions.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for writing,
    reviewing and debugging Python code with Python-specific design rules.
[^tickets]: [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md) loads
    for a bug ticket people read, and declines finding or fixing the cause of a failure.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads when
    a discovered defect may need a duplicate search or an issue.
[^result]: [2026-11-29.json](../../bench/results/debugging-code/2026-11-29.json) records a score of
    0.83; under `agents.claude`, routing 3/4 with r01-direct loading nothing, and q01-easy, q02-medium
    and q03-complex at 0.883, 0.666 and 0.8 with against 0.767, 0.606 and 0.767 without, fired in 2/3,
    3/3 and 0/3 runs; under `agents.codex`, routing 4/4, q01-easy 0.983 against 0.967 and q02-medium
    0.788 against 0.697; under `method`, Codex loading the runner's global skills in both arms; under
    `agents.grok`, out of credits; and under `notes`, better on 5 of 6 pairs and q02-medium's conduct
    items failing in most runs of both arms.
[^rare]: [2026-12-21b.json](../../bench/results/debugging-code/2026-12-21b.json) records the wording under
    `text_tried`, both rounds' scores under `agents.claude` and `notes`, and `dropped` under `verdict`.
[^loading]: [2026-12-21.json](../../bench/results/debugging-code/2026-12-21.json) records, under
    `agents.claude.routing`, each case's loads out of 5 runs per model, with q03-complex at 3/5 on
    claude-sonnet-5-6 and the near misses at 0/5, and, under `description_tried`, the added clause, the
    second round's 5/5 and 4/5 and the verdict.
[^q02]: [q02-medium](../../bench/debugging-code/cases/q02-medium.md) conduct.1 and conduct.3 control
    and vary the invoice date alone, and no item grades a seed or a test order.
[^validation]: [validation.md, Provider evidence](../../bench/debugging-code/validation.md#provider-evidence)
    records no run against a live provider matrix, Claude Code pending, Codex not run and no case
    passed; its [Limits](../../bench/debugging-code/validation.md#limits) name DBG-T03, DBG-T05
    and DBG-T06 as the exclusion cases most at risk, and its tables do not define DBG-T03 or DBG-T05.
