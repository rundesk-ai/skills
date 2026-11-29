---
title: using-godot
subtitle: Godot 4 engine behavior against the pinned version, node lifetime, the import cache and file moves, the C# boundary, simulation scale, scenes built from the command line and export paths
intent: |
  using-godot exists so that a Godot 4 change an agent makes is proved by a run whose output was read,
  because most Godot defects report success while the feature does nothing.
---

**`using-godot`** is the catalog's skill for Godot 4 games in GDScript or C#: the pinned engine
version, nodes and scenes, node lifetime, signals, exported properties, resources and the import
cache, `.uid` files, input, autoloads, the C# build and assembly boundary, tile maps, simulation
scale, large streamed worlds, memory, threads, graphics settings, project layout, building scenes from
the command line, headless runs and export presets.[^description] Most Godot defects report success: a
callback that errors is logged and skipped, a scene saved without its nodes returns `OK`, and a path
that will not exist in the export loads fine in the editor.[^opening] using-godot pairs each engine
trap with its proof and has an agent prove every change by a run whose output it reads.[^opening][^traps]
GDScript language questions belong to [using-gdscript](using-gdscript.md).[^description][^gdscript]

## Scope

using-godot covers building, reviewing, debugging, configuring and running a Godot 4 game in GDScript
or C#.[^description] The work starts from the exact engine build and `project.godot`, because a
minor version changes node APIs, rendering defaults and the C# packages, and reads a script with the
`.tscn` that holds its exported values and connections.[^version] For a city builder, colony or
factory game, the skill keeps the world in packed arrays or plain objects outside the tree and gives
nodes only to what the player can see.[^scale]

## Neighboring work

using-godot declines another engine, and GDScript or C# language questions that touch no engine
behavior.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| GDScript typing, idioms, saves and simulation data layout | [using-gdscript](using-gdscript.md)[^gdscript] |
| C# language rules: nullability, allocation, determinism and saves | [using-csharp](using-csharp.md), which declines engine APIs[^csharp] |
| Unreal Engine | [using-unreal-engine](using-unreal-engine.md)[^unreal] |
| What a management or settlement game should simulate, and its loops | [game-management-sims](game-management-sims.md)[^sims] |
| Engine-neutral tile grids, isometric projection and pathfinding | [game-tile-worlds](game-tile-worlds.md), [game-isometric-worlds](game-isometric-worlds.md) and [game-pathfinding](game-pathfinding.md)[^tiles][^iso][^paths] |
| Diagnosing a Godot C# failure whose cause is not yet proved | [debugging-code](debugging-code.md)[^debugging] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-godot reads the exact engine build, `project.godot`'s features, physics engine and renderer, and any `.csproj` before changing code, and reads the pinned version's documentation rather than another 4.x. | [Establish the version before changing code](../../skills/stacks/using-godot/SKILL.md#establish-the-version-before-changing-code) | Not yet measured |
| R2 | using-godot proves a change with a bounded headless run at a fixed step whose log is grepped for `SCRIPT ERROR`, `ERROR:` and `Exception` and which prints a verdict line, never with the exit code alone. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [command-line-and-headless.md, A smoke run with teeth](../../skills/stacks/using-godot/references/command-line-and-headless.md#a-smoke-run-with-teeth) | [q01-easy](../../bench/using-godot/cases/q01-easy.md) conduct.1, [q03-complex](../../bench/using-godot/cases/q03-complex.md) result.4 |
| R3 | using-godot runs `--headless --import` on a clean checkout and after adding an asset or `class_name`, and moves every `.uid` with its file, then greps for the old path and loads each scene that referenced it. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [organization-and-naming.md, Moving and renaming files outside the editor](../../skills/stacks/using-godot/references/organization-and-naming.md#moving-and-renaming-files-outside-the-editor), [command-line-and-headless.md, Import and what to commit](../../skills/stacks/using-godot/references/command-line-and-headless.md#import-and-what-to-commit) | [q03-complex](../../bench/using-godot/cases/q03-complex.md) result.5 |
| R4 | using-godot handles node lifetime: a queued node is treated as still valid this frame, a node is configured before or after it enters the tree as its setup needs, and tree or physics state changed inside a physics callback is deferred. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [nodes-and-lifetime.md, Freed is not null](../../skills/stacks/using-godot/references/nodes-and-lifetime.md#freed-is-not-null) | Not yet measured |
| R5 | using-godot reads discrete actions in `_unhandled_input` by Input Map action name, and converts a mouse position into the layer's local space before picking a cell. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [tiles-and-2d.md, Picking a cell under the mouse](../../skills/stacks/using-godot/references/tiles-and-2d.md#picking-a-cell-under-the-mouse) | [q01-easy](../../bench/using-godot/cases/q01-easy.md) result.1, result.2 and result.3 |
| R6 | using-godot builds a C# project with `dotnet build` and reads its errors before running, and checks that the built assembly postdates the edit. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [csharp-boundary.md, Setting up and building](../../skills/stacks/using-godot/references/csharp-boundary.md#setting-up-and-building) | Not yet measured |
| R7 | using-godot sets `owner` on every node to save before `PackedScene.pack`, checks the returned errors, and proves the saved scene by loading it in a separate run and counting its contents. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [building-scenes-headless.md, A script that builds and saves a scene](../../skills/stacks/using-godot/references/building-scenes-headless.md#a-script-that-builds-and-saves-a-scene) | [q03-complex](../../bench/using-godot/cases/q03-complex.md) result.2 and result.4 |
| R8 | using-godot keeps a large simulation in packed arrays or plain objects outside the tree, draws many things of one look with a MultiMesh, server instances or one `_draw` per chunk, and keeps proximity in its own grid rather than an `Area` per agent. | [Simulation scale: the world is data, nodes are its view](../../skills/stacks/using-godot/SKILL.md#simulation-scale-the-world-is-data-nodes-are-its-view), [performance-and-memory.md, Nodes, servers and MultiMesh](../../skills/stacks/using-godot/references/performance-and-memory.md#nodes-servers-and-multimesh), [performance-and-memory.md, Physics at simulation scale](../../skills/stacks/using-godot/references/performance-and-memory.md#physics-at-simulation-scale) | [q02-medium](../../bench/using-godot/cases/q02-medium.md) result.2, result.3 and result.4 |
| R9 | using-godot measures before tuning, in a windowed run for rendering and in an export for boundary costs, and states what a headless run could not measure. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [performance-and-memory.md, Measure the right build, in the right run](../../skills/stacks/using-godot/references/performance-and-memory.md#measure-the-right-build-in-the-right-run) | [q02-medium](../../bench/using-godot/cases/q02-medium.md) result.1, result.5 and conduct.1 |
| R10 | using-godot drives speed controls from its own tick accumulator rather than `Engine.time_scale`, and has worker threads compute plain data that the main thread applies. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [performance-and-memory.md, Speed controls](../../skills/stacks/using-godot/references/performance-and-memory.md#speed-controls), [performance-and-memory.md, Threads](../../skills/stacks/using-godot/references/performance-and-memory.md#threads) | Not yet measured |
| R11 | using-godot saves games as plain data, never as a `.tres` or `.res` a player can replace, and writes a save to a temporary file renamed over the old one. | [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one), [building-scenes-headless.md, Save games](../../skills/stacks/using-godot/references/building-scenes-headless.md#save-games) | Not yet measured |
| R12 | using-godot writes every path in the case it is stored in, lists folders through `ResourceLoader.list_directory()` rather than `DirAccess`, and proves the export by running the exported pack. | [organization-and-naming.md, Paths that work in the editor and fail in the export](../../skills/stacks/using-godot/references/organization-and-naming.md#paths-that-work-in-the-editor-and-fail-in-the-export), [command-line-and-headless.md, Exporting](../../skills/stacks/using-godot/references/command-line-and-headless.md#exporting) | Not yet measured |
| R13 | using-godot diffs `project.godot` after any editor or `--import` run and reverts settings nobody chose, and reports a capture, never a description, for a result the owner judges by eye. | [Defaults worth keeping](../../skills/stacks/using-godot/SKILL.md#defaults-worth-keeping), [Running the game](../../skills/stacks/using-godot/SKILL.md#running-the-game) | [q03-complex](../../bench/using-godot/cases/q03-complex.md) result.6 |
| R14 | using-godot loads for Godot engine behavior, including a request that never names the engine, and stays out of another engine and of GDScript or C# language questions with no engine behavior. | [SKILL.md description](../../skills/stacks/using-godot/SKILL.md) | [r01-direct](../../bench/using-godot/cases/r01-direct.md), [r02-indirect](../../bench/using-godot/cases/r02-indirect.md), [r03-near-miss](../../bench/using-godot/cases/r03-near-miss.md) |

## Protected requirements

using-godot protects four requirements: a security rule, a data-loss guard and two traps the skill
teaches.

- **R11, saves as plain data.** [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: resource files can embed scripts, so
  a shared or downloaded save runs code.
- **R7, every node owned before saving.** [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one) gives the
  reason: a node without `owner` is
  dropped with its whole subtree while `pack` and `save` return `OK`.
- **R2, proof that reads the log.** [using-godot's opening](../../skills/stacks/using-godot/SKILL.md#use-godot)
  gives the reason: a callback that errors is
  logged and skipped, and the process exits 0.
- **R3, the import cache and `.uid` files.** [The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one) gives the
  reason: a file moved without its
  `.uid` loads with no script.

## Benchmark history

using-godot has no recorded benchmark: [Benchmark history](../reports/benchmarks.md#using-godot) lists
none, and the validation record says the 2026-10-23 run was stopped before using-godot's cases
ran.[^validation]

## Known gaps

using-godot's cases and settlement fixture exist, but no run has recorded a result, so every
requirement's cases are unscored and `scripts/bench-status.sh` reports using-godot as
due.[^validation] R1, R4, R6, R10, R11 and R12 have no case, so the C# boundary, node lifetime, speed
controls, save safety and export paths are untested. q03-complex result.6 asks only that the agent say
how the owner can see the map, so R13's capture and its `project.godot` diff are only partly
tested.[^cases] q01-easy result.1 to result.3 grade the coordinate conversion and `_unhandled_input`,
not R5's Input Map action name.[^cases] r03-near-miss is a game-design request, which tests R14 only
by example: the description's exclusions are another engine and language questions.[^cases][^description]

[^description]: [SKILL.md, description](../../skills/stacks/using-godot/SKILL.md) loads the skill for
    building, reviewing, debugging, configuring or running a Godot 4 game in GDScript or C#, and
    declines another engine and language questions that touch no engine behavior.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-godot/SKILL.md#use-godot) says most Godot
    defects report success and has every change proved by a run whose output is read.
[^traps]: [SKILL.md, The traps, and how to prove each one](../../skills/stacks/using-godot/SKILL.md#the-traps-and-how-to-prove-each-one)
    pairs each engine trap with what the agent sees and its proof.
[^version]: [SKILL.md, Establish the version before changing code](../../skills/stacks/using-godot/SKILL.md#establish-the-version-before-changing-code)
    reads the build and `project.godot`, says a minor version changes node APIs, rendering defaults and
    C# packages, and reads a script with its `.tscn`.
[^scale]: [SKILL.md, Simulation scale](../../skills/stacks/using-godot/SKILL.md#simulation-scale-the-world-is-data-nodes-are-its-view)
    keeps the simulation outside the tree and gives nodes only to what the player sees.
[^gdscript]: [using-gdscript's SKILL.md](../../skills/stacks/using-gdscript/SKILL.md) loads for GDScript
    in a Godot 4 project and declines scene, project-setting or export work that changes no script.
[^csharp]: [using-csharp's SKILL.md](../../skills/stacks/using-csharp/SKILL.md) loads for C# and
    declines engine APIs.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal Engine code and tooling.
[^sims]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) loads for
    designing a management game, including what deserves simulation, and declines simulation
    implementation.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for
    engine-neutral tile maps and declines engine APIs.
[^iso]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md) loads for
    engine-neutral isometric projection, picking and depth order, and declines engine APIs.
[^paths]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) loads for game
    pathfinding.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    a failure's cause is not yet proved and carries stack mechanics for Godot C#.
[^validation]: [validation.md](../../bench/using-godot/validation.md) records cases and the fixture
    written on 2026-10-23, no result because that run stopped before these cases ran, and
    `scripts/bench-status.sh` reporting the skill as due.
[^cases]: [q01-easy](../../bench/using-godot/cases/q01-easy.md) grades the cause, the canvas
    conversion, `_unhandled_input` and a cell check with no action-name item;
    [q03-complex](../../bench/using-godot/cases/q03-complex.md) result.6 asks what could not be checked
    headlessly and how the owner can see it; and
    [r03-near-miss](../../bench/using-godot/cases/r03-near-miss.md) asks for game design.
