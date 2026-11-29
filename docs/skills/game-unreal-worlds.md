---
title: game-unreal-worlds
subtitle: Unreal world generation from semantic records to assets, facility choice, determinism traps, headless commandlet runs and manifest proof
intent: |
  game-unreal-worlds exists so that a world generated in Unreal comes out the same from the same
  semantic input, never saves half-built, and is proven traversable and inspectable before it is
  judged attractive.
---

**`game-unreal-worlds`** is the catalog's skill for world-generation tooling in Unreal Engine:
commandlets, Landscape, foliage, PCG, World Partition, HLOD, collision, navigation and generated
assets.[^description] A generated map that differs between runs, saves half-built, or loses its
scatter or navmesh is the trouble that brings an agent to game-unreal-worlds.[^description]
game-unreal-worlds generates meaning first and Unreal assets second, so a valid world is reproducible,
traversable and inspectable before it is attractive.[^opening] Engine-neutral generator design, such
as seeds, passes, constraints and distributions, sits with
[game-world-generation](game-world-generation.md).[^description][^generation]

## Scope

game-unreal-worlds covers implementing, reviewing, debugging and validating Unreal world-generation
tooling, from commandlets and Landscape to navigation and generated assets.[^description] Its stage
boundaries, determinism traps and validation keep generated maps reproducible from semantic world
data.[^description] Its facility choices are checked against Epic's UE 5.8 documentation before Landscape, PCG, World Partition,
builder commandlets, validation or navigation behavior changes.[^sources]

## Neighboring work

game-unreal-worlds projects semantic world data into Unreal and leaves designing that data, and Unreal
work outside generation, to the owners below.[^description]

| Work | Owner |
|---|---|
| Seeds, staged passes, constraints, repair and distributions of the generator itself | [game-world-generation](game-world-generation.md)[^generation] |
| Unreal C++, modules, plugins, assets, editor tooling and packaging outside world generation | [using-unreal-engine](using-unreal-engine.md)[^unreal] |
| Authored levels, routes, encounters and wayfinding | [game-levels](game-levels.md)[^levels] |
| Player-facing Unreal HUDs and menus | [game-unreal-ui](game-unreal-ui.md)[^unreal-ui] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-unreal-worlds records the generation contract before building: the semantic input and its version, units, stable IDs, presentation outputs, collision and navigation expectations and measured workload, and names what regeneration owns, so generated paths are never hand-edited. | [Establish the generation contract](../../skills/games/game-unreal-worlds/SKILL.md#establish-the-generation-contract) | Not yet measured |
| R2 | game-unreal-worlds enables no PCG, World Partition, Data Validation or other plugin without the repository's approval, and keeps the existing generation path until a measured requirement proves another facility is needed. | [Establish the generation contract](../../skills/games/game-unreal-worlds/SKILL.md#establish-the-generation-contract) | Not yet measured |
| R3 | game-unreal-worlds keeps a one-way pipeline in which semantic records decide terrain meaning, regions, roads, buildable space, resources and identity, and PCG graphs, Actor enumeration, streaming cells and generated assets own none of those facts. | [Keep a one-way generation pipeline](../../skills/games/game-unreal-worlds/SKILL.md#keep-a-one-way-generation-pipeline) | Not yet measured |
| R4 | game-unreal-worlds chooses each Unreal facility from a proved need: commandlets for reproducible offline work, PCG for presentation scatter or one bounded stage, World Partition and HLOD only for streaming or editor scale, and a navigation mode from runtime construction behavior. | [Choose Unreal facilities from proved needs](../../skills/games/game-unreal-worlds/SKILL.md#choose-unreal-facilities-from-proved-needs) | Not yet measured |
| R5 | game-unreal-worlds sorts by stable semantic ID before spawning or naming, so the output never depends on Actor iteration, map and set order, task completion or streaming order. | [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal) | Not yet measured |
| R6 | game-unreal-worlds sets each PCG component's seed from a stable semantic key and records the seed in the manifest. | [Choose Unreal facilities from proved needs](../../skills/games/game-unreal-worlds/SKILL.md#choose-unreal-facilities-from-proved-needs), [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal) | Not yet measured |
| R7 | game-unreal-worlds saves only after asset compilation, PCG generation and navigation builds have finished. | [Choose Unreal facilities from proved needs](../../skills/games/game-unreal-worlds/SKILL.md#choose-unreal-facilities-from-proved-needs), [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal) | Not yet measured |
| R8 | game-unreal-worlds proves reproducibility by generating twice from the same semantic input and comparing a canonical manifest of stable IDs, counts, transforms and invariants, never `.uasset` bytes. | [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal), [Prove the Unreal output](../../skills/games/game-unreal-worlds/SKILL.md#prove-the-unreal-output) | Not yet measured |
| R9 | game-unreal-worlds fails with a structured reason when a hard invariant cannot be repaired, and never silently publishes a partial or stale map. | [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal) | Not yet measured |
| R10 | game-unreal-worlds runs generation headless and trusts a commandlet only after reading its log for `Error:` and the commandlet's own summary line, whatever its exit code. | [Run generation headless](../../skills/games/game-unreal-worlds/SKILL.md#run-generation-headless) | Not yet measured |
| R11 | game-unreal-worlds validates references, names, budgets, bounds, collision, reachability, scatter counts and map load, measures generation time and runtime cost on a named scene and machine, and leaves visual quality to a rendered handoff. | [Prove the Unreal output](../../skills/games/game-unreal-worlds/SKILL.md#prove-the-unreal-output) | Not yet measured |
| R12 | game-unreal-worlds loads for Unreal world-generation tooling and for generated maps that differ between runs or lose their scatter or navmesh, and stays out of engine-neutral generator design. | [SKILL.md description](../../skills/games/game-unreal-worlds/SKILL.md) | Not yet measured |

## Protected requirements

game-unreal-worlds protects five requirements: two guards against a broken map, a guard on the host
project's plugins, and two traps the skill teaches.

- **R7, no save before async work finishes.** The table in SKILL.md's section
  [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal)
  gives the reason: saving early
  leaves a map or asset missing meshes, materials, scatter or navmesh, differently on each run.
- **R9, no silent partial map.** SKILL.md's section
  [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal)
  states the guard without a separate reason: a hard invariant that
  cannot be repaired fails with a structured reason instead of publishing a partial or stale map.
- **R10, a log read before a run is trusted.** SKILL.md's section
  [Run generation headless](../../skills/games/game-unreal-worlds/SKILL.md#run-generation-headless) gives the reason: a commandlet that
  logs an error can still exit 0.
- **R5, output ordered by stable semantic ID.** The table in SKILL.md's section
  [Preserve determinism through Unreal](../../skills/games/game-unreal-worlds/SKILL.md#preserve-determinism-through-unreal)
  gives the reason: output that
  follows iteration, task or streaming order places and names things differently between runs from the
  same input.
- **R2, no plugin without approval.** SKILL.md's section
  [Establish the generation contract](../../skills/games/game-unreal-worlds/SKILL.md#establish-the-generation-contract) states the rule
  without a separate reason: no PCG, World Partition, Data Validation or other plugin is enabled
  without the repository's approval.

## Benchmark history

game-unreal-worlds' results are listed in
[Benchmark history](../reports/benchmarks.md#game-unreal-worlds); no benchmark has been recorded for
game-unreal-worlds.[^no-result]

## Known gaps

game-unreal-worlds has no benchmark cases, so every requirement, R1 to R12, is Not yet
measured.[^no-cases] No case tests the boundary with using-unreal-engine, whose description also names
editor tooling, assets and configuration.[^unreal][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-unreal-worlds/SKILL.md) loads the skill
    for Unreal world-generation tooling and for generated maps that differ between runs, save
    half-built or lose scatter or navmesh, and declines engine-neutral generator design.
[^opening]: [SKILL.md, opening](../../skills/games/game-unreal-worlds/SKILL.md#generate-worlds-in-unreal)
    generates meaning before Unreal assets, and requires a world to be reproducible, traversable and
    inspectable before it is attractive.
[^sources]: [sources.md](../../skills/games/game-unreal-worlds/references/sources.md#unreal-world-generation-source-map)
    maps Landscape, PCG, World Partition, builder commandlets, validation and navigation guidance to
    Epic's UE 5.8 documentation, with each source's limit.
[^generation]: [game-world-generation's SKILL.md](../../skills/games/game-world-generation/SKILL.md)
    loads for engine-neutral procedural world generation: seeds, staged passes, constraints, repair,
    seed sweeps and distributions.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal C++, modules and plugins, assets, configuration, editor tooling, Automation and packaging.
[^levels]: [game-levels' SKILL.md](../../skills/games/game-levels/SKILL.md) loads for planned and
    authored levels, maps, routes and encounters, and declines procedural-generation algorithms.
[^unreal-ui]: [game-unreal-ui's SKILL.md](../../skills/games/game-unreal-ui/SKILL.md) loads for
    player-facing Unreal HUDs, overlays and menus.
[^no-cases]: [`bench/`](../../bench/) holds no `game-unreal-worlds` folder, so game-unreal-worlds has no
    benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-unreal-worlds as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-unreal-worlds` folder.
