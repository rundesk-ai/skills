---
title: game-world-generation
subtitle: procedural world generators, semantic world records, the reproduction envelope, staged passes and constraints, bounded repair and seed suites
intent: |
  game-world-generation exists so that a procedural world generator produces semantic worlds that
  downstream systems can inspect, simulate, render and reproduce, judged across its whole distribution
  rather than by one attractive seed.
---

**`game-world-generation`** is the catalog's skill for procedural generation of game-world terrain,
biomes, waterways, roads, regions, districts, settlements, sites and semantic population.[^description]
A plausible screenshot is not proof of a valid world, and one attractive seed says little about what a
generator produces across seeds.[^opening] game-world-generation supplies an engine-neutral workflow
that generates semantic worlds downstream systems can inspect, simulate, render and
reproduce.[^description][^opening] Building the result in Unreal sits with
[game-unreal-worlds](game-unreal-worlds.md), and authored level design with
[game-levels](game-levels.md).[^unreal-worlds][^levels]

## Scope

game-world-generation covers designing, implementing, reviewing and validating procedural generation
of a game world.[^description] Its scope includes the generator's machinery: seeds,
staged passes, constraints, repair and fallback, seed sweeps, distribution evidence, mixed-initiative
overrides and generator provenance.[^description]

## Neighboring work

game-world-generation produces semantic world records and leaves running, drawing and building the
world to the owners below.[^description]

| Work | Owner |
|---|---|
| Authored level design: routes, encounters, checkpoints and spatial pacing | [game-levels](game-levels.md)[^levels] |
| Runtime world simulation once the world exists | [game-world-simulations](game-world-simulations.md)[^simulations] |
| The authoritative tile grid, autotiling and map edits the generated world is installed into | [game-tile-worlds](game-tile-worlds.md)[^tiles] |
| Rendering the world | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Creating the sprites, tiles and models a semantic style key points at | [game-2d-art](game-2d-art.md) and [game-3d-models](game-3d-models.md)[^art] |
| Unreal Landscape, PCG, World Partition, navigation and commandlets | [game-unreal-worlds](game-unreal-worlds.md)[^unreal-worlds] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-world-generation records the generation contract before choosing a technique: purpose, world promise as a hypothesis, semantic outputs, granularity and scale, control and envelope, then uses the simplest generator family that satisfies it. | [Define the generation contract](../../skills/games/game-world-generation/SKILL.md#define-the-generation-contract) | Not yet measured |
| R2 | game-world-generation emits stable semantic domain records, never sprite names, texture slots, scene nodes or baked pixels. | [Keep semantic truth ahead of presentation](../../skills/games/game-world-generation/SKILL.md#keep-semantic-truth-ahead-of-presentation) | Not yet measured |
| R3 | game-world-generation persists the whole reproduction identity, not the seed alone: generator and stage versions, normalized configuration, random-stream policy, input identities, overrides and the compatibility envelope. | [Make reproducibility an explicit envelope](../../skills/games/game-world-generation/SKILL.md#make-reproducibility-an-explicit-envelope) | Not yet measured |
| R4 | game-world-generation gives stages independent named random streams or derives choices from stable semantic keys, so inserting an optional pass leaves every downstream river, road and settlement unchanged. | [Make reproducibility an explicit envelope](../../skills/games/game-world-generation/SKILL.md#make-reproducibility-an-explicit-envelope) | Not yet measured |
| R5 | game-world-generation orders passes from broad constraints to dependent detail, declares what each pass reads, writes, invalidates and guarantees, and reruns only the smallest downstream closure after an upstream change. | [Build a staged dependency pipeline](../../skills/games/game-world-generation/SKILL.md#build-a-staged-dependency-pipeline) | Not yet measured |
| R6 | game-world-generation classifies every important property as a hard invariant, soft objective or distribution target, checks each at the earliest stage that can decide it, and never hides a hard invariant inside a weighted score. | [Specify constraints before generation](../../skills/games/game-world-generation/SKILL.md#specify-constraints-before-generation) | Not yet measured |
| R7 | game-world-generation answers a failed invariant with a bounded response, from prevention through repair and fallback to a structured failure, records the failure and the repairs, caps attempts and time, and never silently picks a new seed. | [Repair without concealing failure](../../skills/games/game-world-generation/SKILL.md#repair-without-concealing-failure) | Not yet measured |
| R8 | game-world-generation states which designer edits are authoritative, preserves them through regeneration, and reports the smallest conflicting set of constraints instead of silently moving protected content. | [Support human direction at the semantic layer](../../skills/games/game-world-generation/SKILL.md#support-human-direction-at-the-semantic-layer) | Not yet measured |
| R9 | game-world-generation evaluates the generator with a versioned seed suite of regression, random, extreme, adversarial and curated seeds, reports medians, tails, failures and repair-heavy cases, and pairs metrics with multiscale inspection and playtests. | [Evaluate the generator, not a favorite seed](../../skills/games/game-world-generation/SKILL.md#evaluate-the-generator-not-a-favorite-seed) | Not yet measured |
| R10 | game-world-generation records the origin, version, terms, transformation and shipping status of every external dataset, template, rule library, model and content family, and never ships material merely because it is publicly viewable. | [Preserve provenance and shipping boundaries](../../skills/games/game-world-generation/SKILL.md#preserve-provenance-and-shipping-boundaries) | Not yet measured |
| R11 | game-world-generation delivers the generator contract in nine parts, from purpose and schema to unresolved failures and compatibility boundaries. | [Deliver and prove the generator contract](../../skills/games/game-world-generation/SKILL.md#deliver-and-prove-the-generator-contract) | Not yet measured |
| R12 | game-world-generation loads for procedural world generation and its seeds, passes, constraints, repair, seed sweeps, overrides and provenance, and stays out of authored level design, runtime simulation, rendering, asset creation and engine APIs alone. | [SKILL.md description](../../skills/games/game-world-generation/SKILL.md) | Not yet measured |

## Protected requirements

game-world-generation protects four requirements: a guard on a designer's work, a rights rule and two
traps the skill teaches.

- **R8, designer edits preserved.** SKILL.md's section
  [Support human direction at the semantic layer](../../skills/games/game-world-generation/SKILL.md#support-human-direction-at-the-semantic-layer)
  states the guard without a separate reason: regeneration
  preserves human intent and never silently moves protected content.
- **R10, provenance for every input.** SKILL.md's section
  [Preserve provenance and shipping boundaries](../../skills/games/game-world-generation/SKILL.md#preserve-provenance-and-shipping-boundaries)
  gives the reason: generated output does
  not automatically erase restrictions on its inputs.
- **R7, failure never hidden.** SKILL.md's section
  [Repair without concealing failure](../../skills/games/game-world-generation/SKILL.md#repair-without-concealing-failure) gives the
  reason: an unbounded reroll can hang at
  runtime and makes rare failures invisible, and a silent new seed destroys reproduction and biases
  distribution measurements.
- **R3, the whole reproduction identity.** SKILL.md's section
  [Make reproducibility an explicit envelope](../../skills/games/game-world-generation/SKILL.md#make-reproducibility-an-explicit-envelope)
  gives the reason: a log of the
  seed alone cannot reproduce a world once code, masks, templates or random call order change
  underneath it.

## Benchmark history

game-world-generation's results are listed in
[Benchmark history](../reports/benchmarks.md#game-world-generation); no benchmark has been recorded for
game-world-generation.[^no-result]

## Known gaps

game-world-generation has no benchmark cases, so every requirement, R1 to R12, is Not yet
measured.[^no-cases] No case tests the boundary with game-unreal-worlds, which takes Unreal generation
tooling while game-world-generation takes the generator's design.[^unreal-worlds][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-world-generation/SKILL.md) loads the
    skill for procedural generation of terrain, biomes, waterways, roads, regions, settlements and
    semantic population and for the generator's seeds, passes, constraints, repair, seed sweeps,
    overrides and provenance, and declines authored level design, runtime simulation, rendering, asset
    creation and engine-specific APIs alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-world-generation/SKILL.md#generate-game-worlds)
    generates semantic worlds downstream systems can inspect, simulate, render and reproduce, and says
    a screenshot or one seed proves little.
[^levels]: [game-levels' SKILL.md](../../skills/games/game-levels/SKILL.md) loads for planned and
    authored levels, routes, encounters and spatial pacing, and declines procedural-generation
    algorithms.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for engine-agnostic world simulation: state layers, fields, networks, agents, phases and
    cadences.
[^tiles]: [game-tile-worlds' SKILL.md, Keep boundaries clear](../../skills/games/game-tile-worlds/SKILL.md#keep-boundaries-clear)
    leaves staged seeded generation to world generation and keeps the authoritative grid and the tile
    products installed from it.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for a
    2D renderer and its draw order, culling and batching.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D game
    art, and [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) for 3D models and
    their reusable parts.
[^unreal-worlds]: [game-unreal-worlds' SKILL.md](../../skills/games/game-unreal-worlds/SKILL.md) loads
    for Unreal world-generation tooling, and declines engine-neutral generator design such as seeds,
    passes, constraints and distributions.
[^no-cases]: [`bench/`](../../bench/) holds no `game-world-generation` folder, so game-world-generation
    has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-world-generation as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-world-generation` folder.
