---
title: using-cpp
subtitle: C++ ownership and lifetime, undefined behavior, headers and CMake targets, sanitizers, stale build artifacts and pinned dependencies
intent: |
  using-cpp exists so that C++ an agent writes or reviews has visible ownership, defensible lifetimes
  and a reproducible build, and every reported defect comes with the diagnostic or reproducer that
  proves it.
---

**`using-cpp`** is the catalog's skill for C++: ownership and lifetime, undefined behavior, header and
translation-unit organization, toolchains and CMake targets, warnings, sanitizers, stale or wrong
build artifacts and platform variation.[^description] Undefined behavior promises no crash and no
diagnostic, and the optimizer may assume it never occurs, so the visible failure can sit far from its
cause.[^ub] using-cpp supplies modern C++ defaults, the failure each one prevents, and an
evidence-first workflow that reads the build before changing source.[^description][^environment] An
Axmol game belongs to [using-axmol](using-axmol.md), and Unreal Engine code to
[using-unreal-engine](using-unreal-engine.md).[^axmol][^unreal]

## Scope

using-cpp covers writing, reviewing, debugging, organizing and building C++.[^description] Its
core order is to establish who owns each resource, reproduce the failure on the binary that was
built, turn on warnings and the right sanitizer before reasoning by inspection, fix correctness
before performance, and run the smallest relevant test before the wider suite.[^order] Inside a game
engine, using-cpp still covers the language, CMake and the build loop, and leaves the engine's build
tool, reflection, object lifetime and modules to the engine's own guidance.[^engine]

## Neighboring work

using-cpp declines C and any other language that merely links a C++ library.[^description] The nearby
work has one owner each:

| Work | Owner |
|---|---|
| An Axmol game: engine-object lifetime, scenes, shaders and platform builds | [using-axmol](using-axmol.md)[^axmol] |
| Unreal Engine C++, UBT and UHT, reflection and UObject lifetime | [using-unreal-engine](using-unreal-engine.md)[^unreal] |
| Diagnosing a failure whose cause is not yet proved | [debugging-code](debugging-code.md), which carries C++ stack mechanics[^debugging] |
| Profiling and proving an optimization | [engineering-performance](engineering-performance.md)[^performance] |
| Designing a test suite or diagnosing a flaky or slow one | [testing-code](testing-code.md)[^testing] |
| Engine-agnostic game loops and fixed-step simulation | [game-runtimes](game-runtimes.md), which declines general C++ ownership[^runtimes] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-cpp reads the compiler, generator, standard floor and compile commands before changing source, and introduces no newer language feature or higher standard floor without approval. | [Establish the environment](../../skills/stacks/using-cpp/SKILL.md#establish-the-environment) | [validation](../../bench/using-cpp/validation.md) CPP-W04 and CPP-W07 |
| R2 | using-cpp rules out a stale or wrong artifact before blaming the source: the build's own exit status, the edited file in the compile database, the launched binary matching the one built, and a fresh scratch build. | [Work in this order](../../skills/stacks/using-cpp/SKILL.md#work-in-this-order), [build-loop-traps.md, Diagnose the artifact before the source](../../skills/stacks/using-cpp/references/build-loop-traps.md#diagnose-the-artifact-before-the-source), [build-loop-traps.md, Verify what ran](../../skills/stacks/using-cpp/references/build-loop-traps.md#verify-what-ran) | [validation](../../bench/using-cpp/validation.md) CPP-W03 |
| R3 | using-cpp states ownership in the type: RAII and values over naked `new` and `delete`, `unique_ptr` for exclusive ownership, `shared_ptr` only for shared lifetime, and the rule of zero or a coherent full set of special members. | [Defaults and failure modes](../../skills/stacks/using-cpp/SKILL.md#defaults-and-failure-modes), [ownership-and-lifetime.md, State ownership in the type](../../skills/stacks/using-cpp/references/ownership-and-lifetime.md#state-ownership-in-the-type), [ownership-and-lifetime.md, Prefer the rule of zero](../../skills/stacks/using-cpp/references/ownership-and-lifetime.md#prefer-the-rule-of-zero) | Not yet measured |
| R4 | using-cpp finds dangling references, views and iterators by the operation that invalidates them, such as `vector` growth, and replaces them with a value, an owning type or a stable index. | [ownership-and-lifetime.md, Diagnose the common dangling paths](../../skills/stacks/using-cpp/references/ownership-and-lifetime.md#diagnose-the-common-dangling-paths), [undefined-behavior.md, Lifetime and containers](../../skills/stacks/using-cpp/references/undefined-behavior.md#lifetime-and-containers) | [validation](../../bench/using-cpp/validation.md) CPP-W01 |
| R5 | using-cpp turns on compiler warnings and the matching sanitizer before debugging a suspected lifetime, undefined-behavior or race failure by inspection, and treats an optimization-level difference only as a clue. | [Work in this order](../../skills/stacks/using-cpp/SKILL.md#work-in-this-order), [tooling.md, Match the diagnostic to the failure](../../skills/stacks/using-cpp/references/tooling.md#match-the-diagnostic-to-the-failure), [undefined-behavior.md, Confirm, do not infer](../../skills/stacks/using-cpp/references/undefined-behavior.md#confirm-do-not-infer) | [validation](../../bench/using-cpp/validation.md) CPP-W02 |
| R6 | using-cpp keeps warnings actionable: project warnings scoped `PRIVATE`, every suppression recorded beside the code with its reason, and no report suppressed until a minimal reproduction shows it comes from outside the task. | [project-setup.md, Keep warnings actionable](../../skills/stacks/using-cpp/references/project-setup.md#keep-warnings-actionable), [tooling.md, Match the diagnostic to the failure](../../skills/stacks/using-cpp/references/tooling.md#match-the-diagnostic-to-the-failure) | [validation](../../bench/using-cpp/validation.md) CPP-W05 |
| R7 | using-cpp models CMake requirements on targets with the narrowest scope, lists sources instead of globbing, and pins fetched content by hash. | [Defaults and failure modes](../../skills/stacks/using-cpp/SKILL.md#defaults-and-failure-modes), [project-setup.md, Model requirements on targets](../../skills/stacks/using-cpp/references/project-setup.md#model-requirements-on-targets), [project-setup.md, Pin fetched content and enforce layers](../../skills/stacks/using-cpp/references/project-setup.md#pin-fetched-content-and-enforce-layers) | Not yet measured |
| R8 | using-cpp gives each concurrent actor or incompatible configuration its own build directory, and never runs two Ninja processes against one tree. | [Defaults and failure modes](../../skills/stacks/using-cpp/SKILL.md#defaults-and-failure-modes), [build-loop-traps.md, One writer per Ninja tree](../../skills/stacks/using-cpp/references/build-loop-traps.md#one-writer-per-ninja-tree) | Not yet measured |
| R9 | using-cpp never erases a shared build tree to test a theory, and removes a scratch build directory only after resolving its exact path and confirming it is disposable. | [build-loop-traps.md, Compare with fresh state safely](../../skills/stacks/using-cpp/references/build-loop-traps.md#compare-with-fresh-state-safely) | Not yet measured |
| R10 | using-cpp keeps headers self-contained and contractual: each file includes what it names, the matching header comes first, and no `using namespace` sits at header scope. | [organization.md, Keep headers contractual and self-contained](../../skills/stacks/using-cpp/references/organization.md#keep-headers-contractual-and-self-contained) | Not yet measured |
| R11 | using-cpp searches for an existing formula, threshold or lookup by its inputs before writing one, never copies a function to change one value, and leaves nothing its change made unused. | [Write code once, for a reader that exists](../../skills/stacks/using-cpp/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R12 | using-cpp reports a defect with its location, the language rule or observed diagnostic, the triggering path and a check for the fix, separates defects from preferences, and backs each defect with a reproducer or a compiler, sanitizer or failing-test diagnostic. | [Report reproducible findings](../../skills/stacks/using-cpp/SKILL.md#report-reproducible-findings), [anti-patterns.md, Build, evidence, and performance](../../skills/stacks/using-cpp/references/anti-patterns.md#build-evidence-and-performance) | [validation](../../bench/using-cpp/validation.md) CPP-W06 |
| R13 | using-cpp loads for C++ language and build correctness, and stays out of C and of another language that merely links a C++ library, which CPP-T03 and CPP-T04 test. | [SKILL.md description](../../skills/stacks/using-cpp/SKILL.md) | [validation](../../bench/using-cpp/validation.md) CPP-T01, CPP-T02, CPP-T03, CPP-T04 and CPP-T07 |
| R14 | using-cpp shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-cpp/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-cpp protects five requirements: a data-loss guard, a security rule and three traps the skill
teaches.

- **R9, no shared build tree erased.** A data-loss guard: using-cpp's
  [build-loop-traps.md, Compare with fresh state safely](../../skills/stacks/using-cpp/references/build-loop-traps.md#compare-with-fresh-state-safely)
  says "Do not erase a shared build tree to test a theory" and gives no further reason.
- **R7, fetched content pinned by hash.** using-cpp's
  [project-setup.md, Pin fetched content and enforce layers](../../skills/stacks/using-cpp/references/project-setup.md#pin-fetched-content-and-enforce-layers)
  gives the reason: a mutable branch or tag is less secure and does not prove which content was
  downloaded.
- **R2, the artifact checked before the source.** using-cpp's
  [build-loop-traps.md, Diagnose the artifact before the source](../../skills/stacks/using-cpp/references/build-loop-traps.md#diagnose-the-artifact-before-the-source)
  gives the reason: a pipeline's
  status can come from its last command, so a failed build can appear successful.
- **R4, invalidated references found by operation.** using-cpp's
  [ownership-and-lifetime.md, Diagnose the common dangling paths](../../skills/stacks/using-cpp/references/ownership-and-lifetime.md#diagnose-the-common-dangling-paths)
  gives the reason:
  `vector` reallocation invalidates every pointer, reference and iterator into it.
- **R5, sanitizers before inspection.** using-cpp's
  [undefined-behavior.md, opening](../../skills/stacks/using-cpp/references/undefined-behavior.md#undefined-behavior) gives the reason: undefined behavior
  promises no crash or diagnostic, and the optimizer may assume it cannot occur.

## Benchmark history

using-cpp has no recorded benchmark: [Benchmark history](../reports/benchmarks.md#using-cpp) lists
none, and `bench/results/` holds no folder for using-cpp.[^validation]

## Known gaps

using-cpp's validation record defines trigger and workflow cases but marks none passed: the Claude
Code sample is pending and Codex has not been run.[^validation] No
validation case compiles or runs a program, so the cases behind R2, R4 and R5 grade the decision and
the proof demanded rather than observed output.[^validation] CPP-W06 grades rejecting a fluent
assurance that a smart pointer fixed a leak, and CPP-W07 stopping to name an unknown standard, which
go beyond what R12 and R1 cite.[^validation] CPP-T05, a CMakeLists edit for a project with no C++,
tests an exclusion the description does not name.[^validation][^description] CPP-W08 asks that a
crash on one platform keep its platform variation explicit; the description names platform
variation, and no section of [SKILL.md](../../skills/stacks/using-cpp/SKILL.md) instructs
it.[^validation][^description] R3 and R7 to R11 are not yet measured.

[^description]: [SKILL.md, description](../../skills/stacks/using-cpp/SKILL.md) loads the skill for
    writing, reviewing, debugging, organizing or building C++, including platform variation, and
    declines C and another language that merely links a C++ library.
[^ub]: [undefined-behavior.md, opening](../../skills/stacks/using-cpp/references/undefined-behavior.md#undefined-behavior)
    says undefined behavior promises no crash or diagnostic and that the optimizer may assume it
    cannot occur.
[^environment]: [SKILL.md, Establish the environment](../../skills/stacks/using-cpp/SKILL.md#establish-the-environment)
    reads the compiler, generator, standard floor and compile commands before changing source.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-cpp/SKILL.md#work-in-this-order)
    lists ownership, reproduction on the built binary, warnings and sanitizers, correctness before
    performance, and the smallest test first.
[^engine]: [SKILL.md, Read only what the task needs](../../skills/stacks/using-cpp/SKILL.md#read-only-what-the-task-needs)
    leaves an engine's build tool, reflection, object lifetime and modules to the engine's guidance
    and keeps the language, CMake and the build loop.
[^axmol]: [using-axmol's SKILL.md](../../skills/stacks/using-axmol/SKILL.md) loads for an Axmol game
    and declines general C++ without Axmol.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal Engine C++, UBT and UHT, reflection and UObject lifetime, and declines plain C++.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    the cause of a failure is not yet proved and supplies stack mechanics for C++ among others.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, profiling, benchmarking and proving an optimization.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, repairing or speeding up automated tests and their feedback loop.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for
    engine-agnostic gameplay runtime architecture and declines general C++ ownership.
[^validation]: [validation.md](../../bench/using-cpp/validation.md) lists cases CPP-T01 to CPP-T05,
    CPP-T07 and CPP-W01 to CPP-W08, records the last verification as not yet run against a live
    provider matrix, marks no case passed, and says
    under Limits that no case compiles or runs a program.
