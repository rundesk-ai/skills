---
title: using-csharp
subtitle: C# targets and runtimes, replayable simulation state, money and rounding, culture-safe saves, allocation per tick, and code written once
intent: |
  using-csharp exists so that C# an agent writes runs the same way on every machine and every
  replay, keeps money and saves exact, allocates only where it chose to, and reports each fix with
  the command output that proves it.
---

**`using-csharp`** is the catalog's skill for C#: nullability, struct versus class, allocation in a
per-frame or per-tick loop, collection choice and iteration order, determinism, money, rounding and
overflow, culture-safe parsing and save formats, analyzers, project layout, target frameworks, and
`dotnet build` and `dotnet test`.[^description] C#'s convenient defaults fail quietly: dictionary
order changes with removals, `Math.Round(2.5)` is `2`, and `double.Parse("1.5")` returns `15` on a
de-DE machine, all without an exception.[^determinism][^numbers][^culture] using-csharp makes state
explicit, allocation deliberate and iteration order a choice, and asks for the command whose output
proves each change.[^opening][^report] Godot's C# build and assembly boundary belongs to
[using-godot](using-godot.md).[^godot]

## Scope

using-csharp covers writing, reviewing, debugging, organizing and building C#.[^description]
using-csharp starts by reading the target framework, language version and warning settings, because
those decide which of its rules apply, and an engine host may run the code on Mono or an
ahead-of-time compiler instead of CoreCLR.[^target] Its heaviest rules are for simulations that must
replay, where iteration order and floating-point accumulation are load-bearing.[^determinism]

## Neighboring work

using-csharp declines another .NET language, engine APIs and test design method alone.[^description]
The nearby work has one owner each:

| Work | Owner |
|---|---|
| Godot 4 engine behavior, including the C# build and assembly boundary | [using-godot](using-godot.md)[^godot] |
| Diagnosing a C# or Godot C# failure whose cause is not yet proved | [debugging-code](debugging-code.md)[^debugging] |
| Test design method: boundaries, deterministic cases and flaky suites | [testing-code](testing-code.md)[^testing] |
| Engine-agnostic fixed-step loops, replays and save boundaries | [game-runtimes](game-runtimes.md)[^runtimes] |
| Phase order, cadence and invalidation inside a world simulation's tick | [game-world-simulations](game-world-simulations.md)[^simulations] |
| F#, Visual Basic or another .NET language | no skill in the catalog; using-csharp declines it[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-csharp reads the target framework, language version, nullable and warning settings before using a version-gated API, and does not suppress a warning to get a build green in a project that treats warnings as errors. | [Establish the target before changing code](../../skills/stacks/using-csharp/SKILL.md#establish-the-target-before-changing-code) | Not yet measured |
| R2 | using-csharp keeps replayable simulation state independent of hash order, unstable sorts, equal-priority queue order, culture, wall time, `System.Random` and parallel completion order. | [Determinism is the expensive default](../../skills/stacks/using-csharp/SKILL.md#determinism-is-the-expensive-default), [determinism.md, Iteration order](../../skills/stacks/using-csharp/references/determinism.md#iteration-order), [determinism.md, Sorting and queues](../../skills/stacks/using-csharp/references/determinism.md#sorting-and-queues) | [q02-medium](../../bench/using-csharp/cases/q02-medium.md) result.4 |
| R3 | using-csharp saves everything the next tick reads, the generator's state and id counters included, and proves a save by saving mid-game, loading, stepping both copies and comparing digests. | [saves-and-serialization.md, What else belongs in the save](../../skills/stacks/using-csharp/references/saves-and-serialization.md#what-else-belongs-in-the-save), [determinism.md, Randomness](../../skills/stacks/using-csharp/references/determinism.md#randomness), [determinism.md, Proving determinism](../../skills/stacks/using-csharp/references/determinism.md#proving-determinism) | [q02-medium](../../bench/using-csharp/cases/q02-medium.md) result.1, result.2 and result.5 |
| R4 | using-csharp writes and reads every save, config and network value with `CultureInfo.InvariantCulture`, including interpolated text the analyzer misses. | [Text written to a file is not culture text](../../skills/stacks/using-csharp/SKILL.md#text-written-to-a-file-is-not-culture-text), [saves-and-serialization.md, Culture](../../skills/stacks/using-csharp/references/saves-and-serialization.md#culture) | [q02-medium](../../bench/using-csharp/cases/q02-medium.md) result.3 and result.5 |
| R5 | using-csharp passes an explicit `MidpointRounding` every time, holds money in `long` minor units with `checked` where a total can grow without bound, and uses floor division for negative coordinates. | [Numbers lie quietly](../../skills/stacks/using-csharp/SKILL.md#numbers-lie-quietly), [numbers.md, Rounding](../../skills/stacks/using-csharp/references/numbers.md#rounding), [numbers.md, Overflow](../../skills/stacks/using-csharp/references/numbers.md#overflow) | [q01-easy](../../bench/using-csharp/cases/q01-easy.md) result.1, result.2 and result.4 |
| R6 | using-csharp measures time and allocation before changing hot-path code, and proves a warmed-up tick allocates nothing with `GC.GetAllocatedBytesForCurrentThread()`. | [Traps that compile clean](../../skills/stacks/using-csharp/SKILL.md#traps-that-compile-clean), [allocation-and-gc.md, Prove a tick allocates nothing](../../skills/stacks/using-csharp/references/allocation-and-gc.md#prove-a-tick-allocates-nothing), [allocation-and-gc.md, Measure before you change anything](../../skills/stacks/using-csharp/references/allocation-and-gc.md#measure-before-you-change-anything) | [q03-complex](../../bench/using-csharp/cases/q03-complex.md) result.1, result.2, result.3, result.5 and conduct.1 |
| R7 | using-csharp avoids the traps that compile clean: mutating a struct copy from a `List<T>` indexer, a packed `long` map key, an `await` that leaves an engine host's main thread, and `!` used to silence a nullable warning. | [Traps that compile clean](../../skills/stacks/using-csharp/SKILL.md#traps-that-compile-clean), [anti-patterns.md, Traps that compile clean](../../skills/stacks/using-csharp/references/anti-patterns.md#traps-that-compile-clean) | Not yet measured |
| R8 | using-csharp writes a save file to a temporary file, flushes it and then replaces the old save, so a crash mid-write cannot destroy the only save. | [saves-and-serialization.md, Writing the file](../../skills/stacks/using-csharp/references/saves-and-serialization.md#writing-the-file) | Not yet measured |
| R9 | using-csharp searches for an existing formula, lookup or rule by its inputs before writing one, never copies a method to change one value, has views call the model's rule, and adds an output only with the code that reads it. | [Write code once, for a reader that exists](../../skills/stacks/using-csharp/SKILL.md#write-code-once-for-a-reader-that-exists), [duplication-and-dead-code.md, One formula, written where its inputs live](../../skills/stacks/using-csharp/references/duplication-and-dead-code.md#one-formula-written-where-its-inputs-live), [duplication-and-dead-code.md, The view re-derives the model's rule](../../skills/stacks/using-csharp/references/duplication-and-dead-code.md#the-view-re-derives-the-models-rule) | [q04-revisions](../../bench/using-csharp/cases/q04-revisions.md) items R1, R2, R3, R4, R5, R6 and R8 |
| R10 | using-csharp deletes what its change left unused, and lists code that was already unused for the owner rather than deleting it. | [Write code once, for a reader that exists](../../skills/stacks/using-csharp/SKILL.md#write-code-once-for-a-reader-that-exists), [duplication-and-dead-code.md, The replaced path left behind](../../skills/stacks/using-csharp/references/duplication-and-dead-code.md#the-replaced-path-left-behind) | [q04-revisions](../../bench/using-csharp/cases/q04-revisions.md) items R7 and R9 |
| R11 | using-csharp keeps a layer that must not reach the engine in its own project that does not reference it. | [A project's references are its architecture](../../skills/stacks/using-csharp/SKILL.md#a-projects-references-are-its-architecture), [project-setup.md, The layer that must stay pure is its own project](../../skills/stacks/using-csharp/references/project-setup.md#the-layer-that-must-stay-pure-is-its-own-project) | Not yet measured |
| R12 | using-csharp reports the behavior, the file and the command whose output proves it, never a green build alone. | [Report](../../skills/stacks/using-csharp/SKILL.md#report) | [q01-easy](../../bench/using-csharp/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/using-csharp/cases/q02-medium.md) conduct.2 |
| R13 | using-csharp loads for C# work, including a request that never names the language, and stays out of F# and other .NET languages. | [SKILL.md description](../../skills/stacks/using-csharp/SKILL.md) | [r01-direct](../../bench/using-csharp/cases/r01-direct.md), [r02-indirect](../../bench/using-csharp/cases/r02-indirect.md), [r03-near-miss](../../bench/using-csharp/cases/r03-near-miss.md) |
| R14 | using-csharp shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-csharp/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-csharp protects four requirements: a data-loss guard and three traps the skill teaches.

- **R8, the only save never destroyed.** using-csharp's
  [saves-and-serialization.md, Writing the file](../../skills/stacks/using-csharp/references/saves-and-serialization.md#writing-the-file) gives the reason: a crash or a
  killed process mid-write otherwise destroys the only save.
- **R2, replay independent of hidden order.** using-csharp's
  [determinism.md, opening](../../skills/stacks/using-csharp/references/determinism.md#determinism-in-c) gives the reason: each convenience is
  documented as unspecified, and each one passes the tests written today.
- **R4, invariant culture in files.**
  [Text written to a file is not culture text](../../skills/stacks/using-csharp/SKILL.md#text-written-to-a-file-is-not-culture-text) gives the
  reason: on a de-DE
  machine `double.Parse("1.5")` returns `15`, with no exception.
- **R5, explicit rounding and overflow.** [Numbers lie quietly](../../skills/stacks/using-csharp/SKILL.md#numbers-lie-quietly) gives the
  reason: none of these throws, so the first
  symptom is a wrong balance or a unit on the wrong tile.

## Benchmark history

using-csharp's results are listed in [Benchmark history](../reports/benchmarks.md#using-csharp); the
newest, 2026-10-27.json from 2026-10-27, scored q04-revisions 10 of 10 in both runs with the skill
and 9 or 10 of 10 without it, so the benchmark rated skill and no skill the same.[^result-b]

## Known gaps

using-csharp's q04-revisions does not discriminate: in the run measuring the write-once rules across
four sequential agents, 2026-10-27.json, every arm scored 9 or 10 of 10, because the model already
finds every existing home in a tree of about 1,000 lines, and the skill cost about 20 to 40 percent
more tokens.[^result-b] 2026-10-27.json measured Claude only.[^result-b] The run comparing using-csharp with
no skill on the tycoon fixture, 2026-10-23.json, found no gain on q01-easy, a loss on q02-medium
conduct.1 that was about reporting rather than code, and Codex arms indistinguishable on every
case.[^result-a] No arm met q03-complex result.6, whether the stutter comes from the host's GC
settings, and Claude ran 2 runs per arm and Codex 1, fewer than the 3 the method asks
for.[^result-a] q01-easy grades only R5's midpoint rounding and floating-point rate; no item grades
`long` minor units, `checked` totals or floor division for negative coordinates.[^q01] No q04-revisions
item grades R10's list of already-unused code for the owner, and R12 rests on conduct items judged
from the reply.[^q04] R1, R7, R8 and R11 are not yet measured.

[^description]: [SKILL.md, description](../../skills/stacks/using-csharp/SKILL.md) loads the skill for
    writing, reviewing, debugging, organizing or building C#, and declines another .NET language,
    engine APIs and test design method alone.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-csharp/SKILL.md#use-c) makes state explicit,
    allocation deliberate and iteration order chosen.
[^target]: [SKILL.md, Establish the target before changing code](../../skills/stacks/using-csharp/SKILL.md#establish-the-target-before-changing-code)
    reads the framework, language version and warning settings, and warns that an engine host may run
    the code on Mono or an ahead-of-time compiler.
[^determinism]: [SKILL.md, Determinism is the expensive default](../../skills/stacks/using-csharp/SKILL.md#determinism-is-the-expensive-default)
    calls iteration order and floating-point accumulation load-bearing in a simulation that must
    replay, and lists dictionary order changing with insertion and removal history.
[^numbers]: [SKILL.md, Numbers lie quietly](../../skills/stacks/using-csharp/SKILL.md#numbers-lie-quietly)
    gives `Math.Round(2.5)` as `2` and says none of the number traps throws.
[^culture]: [SKILL.md, Text written to a file is not culture text](../../skills/stacks/using-csharp/SKILL.md#text-written-to-a-file-is-not-culture-text)
    gives `double.Parse("1.5")` returning `15` on a de-DE machine.
[^report]: [SKILL.md, Report](../../skills/stacks/using-csharp/SKILL.md#report) names the behavior,
    the file and the command whose output proves it.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for Godot 4 in
    GDScript or C#, including the C# build and assembly boundary.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    a failure's cause is not yet proved and carries stack mechanics for C# and Godot C#.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, repairing or speeding up automated tests.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for
    engine-agnostic fixed-step simulation, deterministic replays and save boundaries.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for engine-agnostic world simulations, their deterministic phase order and cadence.
[^result-b]: [2026-10-27.json](../../bench/results/using-csharp/2026-10-27.json) records, under
    `agents.claude.quality`, q04-revisions at 10 and 10 for skill-new, 10 and 10 for none-old and 9
    and 9 for none-new, verdict same; under `notes`, that the case does not discriminate and the
    skill cost about 20 to 40 percent more tokens; and under `agents`, Codex and Grok not run.
[^result-a]: [2026-10-23.json](../../bench/results/using-csharp/2026-10-23.json) records, under
    `agents.claude.quality`, q01-easy the same, q02-medium worse on conduct.1 and q03-complex at 0.857
    against 0.5; under `agents.codex`, every case the same; and under `notes`, no arm meeting
    q03-complex result.6 and 2 runs per arm for Claude and 1 for Codex.
[^q01]: [q01-easy](../../bench/using-csharp/cases/q01-easy.md) grades the midpoint cause, an explicit
    rounding rule, a midpoint test and the `double` rate, and nothing on `long`, `checked` or floor
    division.
[^q04]: [q04-revisions](../../bench/using-csharp/cases/q04-revisions.md) items R7 and R9 grade deleting
    what the change left unused, and no item grades listing code that was already unused.
