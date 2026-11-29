---
title: using-gdscript
subtitle: statically typed Godot 4 GDScript, the traps that log an error and exit 0, packed-array simulations, worker threads and replayable saves
intent: |
  using-gdscript exists so that GDScript an agent writes parses on the engine version the project
  pins, fails loudly instead of logging and carrying on, and is proved by a headless parse and run
  whose verdict cannot pass by accident.
---

**`using-gdscript`** is the catalog's skill for GDScript in a Godot 4 project: static typing and
warnings, style and code order, signals, lambdas and `await`, exports and `@onready`, Resources versus
nodes, errors without exceptions, per-frame performance, simulations with thousands of agents or
large chunked maps, threads, deterministic replays, save formats and headless tests.[^description] A
GDScript failure is usually a logged line in a process that still exits 0, and an agent's recall mixes
Godot 3, early Godot 4 and Python.[^opening][^version] using-gdscript gates features on the pinned
engine version, pairs each trap with its proof, and proves every change with a headless parse and a
run whose log is grepped for errors.[^version][^prove] Engine behavior that changes no script belongs
to [using-godot](using-godot.md).[^description][^godot]

## Scope

using-gdscript covers writing, reviewing, debugging and refactoring GDScript in a Godot 4 project,
including Godot 3 or Python syntax that will not parse.[^description] A script is read together
with the `.tscn` that sets its exported values, node paths and signal connections, because
renaming one side breaks the other silently.[^version] The skill ships a checker script that
parses every `.gd` file and exits 1 on any failure.[^checker]

## Neighboring work

using-gdscript declines C# in Godot, and scene, project-setting or export work that changes no
script.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Godot engine behavior: scenes, nodes, the import cache, project settings, export presets and the C# boundary | [using-godot](using-godot.md)[^godot] |
| C# language rules, including C# run inside Godot | [using-csharp](using-csharp.md), which declines engine APIs[^csharp] |
| Engine-agnostic fixed-step loops, replays and save boundaries | [game-runtimes](game-runtimes.md)[^runtimes] |
| Phase order, cadence and invalidation inside a world simulation's tick | [game-world-simulations](game-world-simulations.md)[^simulations] |
| Engine-neutral tile-grid storage, autotiling and footprints | [game-tile-worlds](game-tile-worlds.md)[^tiles] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-gdscript reads the engine build, `config/features` and the installed test addons before writing code, gates newer syntax on the pinned version, and writes no Godot 3 or Python construct. | [Establish the version before writing code](../../skills/stacks/using-gdscript/SKILL.md#establish-the-version-before-writing-code), [syntax-from-elsewhere.md, Godot 3 → Godot 4](../../skills/stacks/using-gdscript/references/syntax-from-elsewhere.md#godot-3--godot-4), [syntax-from-elsewhere.md, Python → GDScript](../../skills/stacks/using-gdscript/references/syntax-from-elsewhere.md#python--gdscript) | Not yet measured |
| R2 | using-gdscript types variables, parameters, returns and collections statically, uses `:=` only where the type is visible on the line, and uses the typed math functions. | [Defaults and the failure each prevents](../../skills/stacks/using-gdscript/SKILL.md#defaults-and-the-failure-each-prevents), [typing-and-warnings.md, Typed global functions](../../skills/stacks/using-gdscript/references/typing-and-warnings.md#typed-global-functions) | [q01-easy](../../bench/using-gdscript/cases/q01-easy.md) result.4, [q02-medium](../../bench/using-gdscript/cases/q02-medium.md) result.3 |
| R3 | using-gdscript converts data read back from JSON at the load boundary, with `int()` on integer fields, because every number returns a `float` and every key a `String`. | [The traps, and how to prove each one](../../skills/stacks/using-gdscript/SKILL.md#the-traps-and-how-to-prove-each-one), [determinism-and-saves.md, Formats](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#formats) | [q01-easy](../../bench/using-gdscript/cases/q01-easy.md) result.1 and result.2, [q03-complex](../../bench/using-gdscript/cases/q03-complex.md) result.3 |
| R4 | using-gdscript gives each simulation its own `RandomNumberGenerator` instead of the global one, saves its `seed` and `state`, ends every ordering in a unique tie-break, and saves enums with explicit values or as ids. | [The traps, and how to prove each one](../../skills/stacks/using-gdscript/SKILL.md#the-traps-and-how-to-prove-each-one), [determinism-and-saves.md, Randomness](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#randomness), [determinism-and-saves.md, Order](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#order) | [q03-complex](../../bench/using-gdscript/cases/q03-complex.md) result.1 and result.2 |
| R5 | using-gdscript proves a replay or save with a test that saves at tick N, loads and runs both copies to tick M, compares a digest covering per-cell and per-agent state, and is seen to fail when the code is broken on purpose. | [determinism-and-saves.md, opening](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#determinism-and-saves) | [q03-complex](../../bench/using-gdscript/cases/q03-complex.md) result.4 and result.5 |
| R6 | using-gdscript loads no player-writable `.tres`, `.res` or `str_to_var` text as trusted data, and reads untrusted saves as JSON or `bytes_to_var`. | [determinism-and-saves.md, Formats](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#formats) | Not yet measured |
| R7 | using-gdscript stores a grid in one flat packed array and thousands of agents as packed columns, inlines work in the loop the profiler names, batches signals per tick, and avoids `sort_custom` on thousands of objects. | [Simulation scale](../../skills/stacks/using-gdscript/SKILL.md#simulation-scale), [simulation-scale.md, Grids and agents](../../skills/stacks/using-gdscript/references/simulation-scale.md#grids-and-agents), [simulation-scale.md, Hot loops](../../skills/stacks/using-gdscript/references/simulation-scale.md#hot-loops) | [q02-medium](../../bench/using-gdscript/cases/q02-medium.md) result.2 |
| R8 | using-gdscript measures a tick before changing it, measures again after, and proves the simulation's output unchanged for the same seed. | [simulation-scale.md, The numbers that decide the design](../../skills/stacks/using-gdscript/references/simulation-scale.md#the-numbers-that-decide-the-design), [determinism-and-saves.md, opening](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#determinism-and-saves) | [q02-medium](../../bench/using-gdscript/cases/q02-medium.md) result.1, result.4 and conduct.1 |
| R9 | using-gdscript runs worker tasks at high priority, one per chunk, has workers compute plain data that the main thread applies, and guards any shared container or counter with a `Mutex`. | [Simulation scale](../../skills/stacks/using-gdscript/SKILL.md#simulation-scale), [simulation-scale.md, Threads](../../skills/stacks/using-gdscript/references/simulation-scale.md#threads) | Not yet measured |
| R10 | using-gdscript searches for an existing formula or lookup by its inputs before writing one, has views call the simulation's rule, searches `.tscn` and `.tres` files before removing a function called by name, and deletes what its change left unused. | [Write code once, for a reader that exists](../../skills/stacks/using-gdscript/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R11 | using-gdscript proves a change with a headless import, the bundled checker's verdict line, and a run whose log is grepped for `SCRIPT ERROR`, never with `--check-only` or the exit code alone, and reports the engine version and that output. | [The traps, and how to prove each one](../../skills/stacks/using-gdscript/SKILL.md#the-traps-and-how-to-prove-each-one), [Prove a change](../../skills/stacks/using-gdscript/SKILL.md#prove-a-change), [checking-and-testing.md, What the obvious checks miss](../../skills/stacks/using-gdscript/references/checking-and-testing.md#what-the-obvious-checks-miss), [checking-and-testing.md, Run the game with a verdict](../../skills/stacks/using-gdscript/references/checking-and-testing.md#run-the-game-with-a-verdict) | [q01-easy](../../bench/using-gdscript/cases/q01-easy.md) result.3 and conduct.1, [q03-complex](../../bench/using-gdscript/cases/q03-complex.md) conduct.1 |
| R12 | using-gdscript raises a warning to an error only with the owner's agreement, because every existing violation becomes a parse error. | [typing-and-warnings.md, Warnings reach a headless check only as errors](../../skills/stacks/using-gdscript/references/typing-and-warnings.md#warnings-reach-a-headless-check-only-as-errors) | Not yet measured |
| R13 | using-gdscript loads for a change in a `.gd` script, including a request that never names the language, and stays out of a change to project settings alone. | [SKILL.md description](../../skills/stacks/using-gdscript/SKILL.md) | [r01-direct](../../bench/using-gdscript/cases/r01-direct.md), [r02-indirect](../../bench/using-gdscript/cases/r02-indirect.md), [r03-near-miss](../../bench/using-gdscript/cases/r03-near-miss.md) |

## Protected requirements

using-gdscript protects three requirements: a security rule and two traps the skill teaches.

- **R6, untrusted data never loaded as resources.** using-gdscript's
  [determinism-and-saves.md, Formats](../../skills/stacks/using-gdscript/references/determinism-and-saves.md#formats) gives the reason: loading
  a `.tres` or `.res` from a place the player can write runs whatever script it names, so a downloaded
  save or mod is code.
- **R11, proof that does not trust the exit code.**
  [using-gdscript's opening](../../skills/stacks/using-gdscript/SKILL.md#use-gdscript) gives the reason: a
  GDScript failure is usually a logged line in a process that still exits 0.
- **R3, JSON converted at the load boundary.**
  [The traps, and how to prove each one](../../skills/stacks/using-gdscript/SKILL.md#the-traps-and-how-to-prove-each-one)
  gives the reason: lookups miss and
  `match` skips every branch when numbers come back as floats and keys as strings.

## Benchmark history

using-gdscript has no recorded benchmark:
[Benchmark history](../reports/benchmarks.md#using-gdscript) lists none, and the validation record
says the 2026-10-23 run was stopped before using-gdscript's cases ran.[^validation]

## Known gaps

using-gdscript's cases and colony fixture exist, but no run has recorded a result, so every
requirement's cases are unscored and `scripts/bench-status.sh` reports using-gdscript as
due.[^validation] R1, R6, R9, R10 and R12 have no case. No rubric item grades whether the bundled
checker ran, so R11's cases grade only the log check and the headless run.[^cases] q01-easy result.4 and
q02-medium result.3 grade static typing only, so R2's `:=` rule and typed math functions are
untested.[^cases] q01-easy result.2 credits `str_to_var` as a fix, which R6 forbids for a
player-writable save, so R3's proof can pass a fix R6 rejects.[^cases] q03-complex result.1 and result.2
grade only R4's generator and its saved state, not the tie-break ordering or enum ids.[^cases]

[^description]: [SKILL.md, description](../../skills/stacks/using-gdscript/SKILL.md) loads the skill for
    writing, reviewing, debugging or refactoring GDScript in a Godot 4 project, and declines C# in
    Godot and scene, project-setting or export work that changes no script.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-gdscript/SKILL.md#use-gdscript) says a
    GDScript failure is usually a logged line in a process that still exits 0.
[^version]: [SKILL.md, Establish the version before writing code](../../skills/stacks/using-gdscript/SKILL.md#establish-the-version-before-writing-code)
    says recall mixes Godot 3, early Godot 4 and Python, gates features on `config/features`, and
    reads a script with its `.tscn`.
[^prove]: [SKILL.md, Prove a change](../../skills/stacks/using-gdscript/SKILL.md#prove-a-change) runs a
    headless import, the checker and a logged run grepped for `SCRIPT ERROR`.
[^checker]: [`check_scripts.gd`](../../skills/stacks/using-gdscript/scripts/check_scripts.gd) reloads
    every `.gd` file under the roots, prints `GDSCRIPT CHECKED n FAILED m`, and quits with 1 on any
    failure or when it checked nothing.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for Godot 4 engine
    behavior in GDScript or C#, and declines language questions that touch no engine behavior.
[^csharp]: [using-csharp's SKILL.md](../../skills/stacks/using-csharp/SKILL.md) loads for C# and
    declines engine APIs.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for
    engine-agnostic fixed-step simulation, deterministic replays and save boundaries.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for engine-agnostic world simulations, their phase order and cadence.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for
    engine-neutral tile maps, autotiling and footprints, and declines engine APIs.
[^validation]: [validation.md](../../bench/using-gdscript/validation.md) records cases and the fixture
    written on 2026-10-23, no result because that run stopped before these cases ran, and
    `scripts/bench-status.sh` reporting the skill as due.
[^cases]: [q01-easy](../../bench/using-gdscript/cases/q01-easy.md),
    [q02-medium](../../bench/using-gdscript/cases/q02-medium.md) and
    [q03-complex](../../bench/using-gdscript/cases/q03-complex.md) grade typing, the JSON fix (crediting
    `var_to_str`/`str_to_var`), the owned generator and its saved state, and the log check, and name no
    checker verdict line, `:=` rule, typed math function, tie-break or enum id.
