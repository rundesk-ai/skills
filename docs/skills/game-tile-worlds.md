---
title: game-tile-worlds
subtitle: the grid contract, autotile resolution, footprints and occupancy, planned edits shared by preview and commit, and dirty propagation
intent: |
  game-tile-worlds exists so that a tile world's semantic grid stays the one truth, every preview
  matches what its edit commits, and every incremental update equals a full rebuild.
---

**`game-tile-worlds`** is the catalog's skill for tile maps, board grids, terrain autotiling,
multi-cell placement, occupancy, stacked cells, map-edit commands and incremental tile-world
updates.[^description] game-tile-worlds makes semantic grid state authoritative and treats sprites,
meshes, colliders, connectivity masks and chunk products as views rebuilt from it, so saves stay
stable, previews stay honest and incremental updates can be compared with a full rebuild.[^opening]
Isometric projection and depth sit with [game-isometric-worlds](game-isometric-worlds.md), and
pathfinding over the grid with [game-pathfinding](game-pathfinding.md).[^description][^isometric][^pathfinding]

## Scope

game-tile-worlds covers designing, implementing and reviewing tile maps, board grids, terrain
autotiling, multi-cell placement, occupancy, stacked cells, map-edit commands and incremental
tile-world updates.[^description] Its engine-neutral contracts cover grid storage, neighborhood
rules, transactional edits, footprints and dirty propagation.[^description] Because the grid is the
one truth, the skill also owns the tile-coordinate dependency and dirty-set boundary of the world
simulation, and the authoritative grid and tile products that world generation installs.[^boundaries]

## Neighboring work

game-tile-worlds owns the grid and its edits, and leaves the systems that read it to the owners
below.[^description][^boundaries]

| Work | Owner |
|---|---|
| Pathfinding and agent movement, which consume semantic grid state | [game-pathfinding](game-pathfinding.md)[^pathfinding][^boundaries] |
| Isometric projection, grid-to-screen conversion, picking and draw depth | [game-isometric-worlds](game-isometric-worlds.md)[^isometric] |
| Camera behavior | [game-cameras-and-controls](game-cameras-and-controls.md)[^cameras] |
| Renderer architecture, draw order, batching and dirty chunks on screen | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Simulation cadences and globally coupled fields, networks, stocks and agents | [game-world-simulations](game-world-simulations.md)[^simulations][^boundaries] |
| Staged seeded generation, cross-stage invariants, repair and seed sweeps | [game-world-generation](game-world-generation.md)[^generation][^boundaries] |
| Engine API names and lifetime rules | the engine's own skill, such as [using-godot](using-godot.md)[^boundaries][^godot] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-tile-worlds writes one grid contract before choosing containers: topology, coordinates and orientation, ordered neighbor offsets, border semantics, one cell-to-world service, storage and chunk size, height model and edit revision rules. | [Establish one grid contract](../../skills/games/game-tile-worlds/SKILL.md#establish-one-grid-contract) | Not yet measured |
| R2 | game-tile-worlds keys cells by integer logical coordinates, routes every conversion, neighbor and rotation through the topology object, and chunks with mathematical floor division so negative coordinates land in the right chunk. | [Establish one grid contract](../../skills/games/game-tile-worlds/SKILL.md#establish-one-grid-contract) | Not yet measured |
| R3 | game-tile-worlds chooses storage from the world's shape behind grid accessors, and sorts coordinates canonically wherever save bytes, hashes, replays or network messages must be stable. | [Choose storage from world shape](../../skills/games/game-tile-worlds/SKILL.md#choose-storage-from-world-shape) | Not yet measured |
| R4 | game-tile-worlds stores durable meaning such as terrain and elevation as semantic fields, and derives sprites and atlas identifiers from them. | [Choose storage from world shape](../../skills/games/game-tile-worlds/SKILL.md#choose-storage-from-world-shape) | Not yet measured |
| R5 | game-tile-worlds chooses one explicit height model, and gives a wall, road or door that sits between two cells one canonical edge identity. | [Model height explicitly](../../skills/games/game-tile-worlds/SKILL.md#model-height-explicitly) | Not yet measured |
| R6 | game-tile-worlds resolves each tile's visual as a pure function of its kind, a semantic neighbor signature and a stable variation key, makes missing signatures fail visibly, and invalidates by inverting the resolver's read offsets. | [Resolve connectivity from semantics](../../skills/games/game-tile-worlds/SKILL.md#resolve-connectivity-from-semantics) | Not yet measured |
| R7 | game-tile-worlds validates and claims a placed item's whole rotated footprint as one set, keeps both the slot-to-owner and owner-to-placement indexes, and returns rejection reasons naming the conflicting cells. | [Own complete footprints and occupancy](../../skills/games/game-tile-worlds/SKILL.md#own-complete-footprints-and-occupancy) | Not yet measured |
| R8 | game-tile-worlds plans every edit once against a snapshot; the preview renders that plan, and the commit rechecks its preconditions and applies the whole plan or nothing. | [Plan once, preview and commit the same edit](../../skills/games/game-tile-worlds/SKILL.md#plan-once-preview-and-commit-the-same-edit) | Not yet measured |
| R9 | game-tile-worlds propagates one change set through declared dependencies, classifies each derived product as local, regional or globally coupled, rebuilds once per synchronization point, and exposes any full-rebuild fallback in metrics. | [Propagate dirt from primary changes](../../skills/games/game-tile-worlds/SKILL.md#propagate-dirt-from-primary-changes) | Not yet measured |
| R10 | game-tile-worlds compares every incremental or regional product with a clean full-reference build from the same semantic state. | [Propagate dirt from primary changes](../../skills/games/game-tile-worlds/SKILL.md#propagate-dirt-from-primary-changes), [Prove the contracts](../../skills/games/game-tile-worlds/SKILL.md#prove-the-contracts) | Not yet measured |
| R11 | game-tile-worlds proves its contracts with small exhaustive fixtures: negative chunk boundaries, every connectivity signature, every footprint orientation, a batch rejected midway leaving the world unchanged, exact undo, replay hashes and save round trips. | [Prove the contracts](../../skills/games/game-tile-worlds/SKILL.md#prove-the-contracts) | Not yet measured |
| R12 | game-tile-worlds loads for tile maps, grids, autotiling, placement, occupancy and map edits, and stays out of pathfinding, engine APIs, isometric projection, camera behavior and generic rendering. | [SKILL.md description](../../skills/games/game-tile-worlds/SKILL.md) | Not yet measured |

## Protected requirements

game-tile-worlds protects three requirements: a guard against a half-applied edit and two traps the
skill teaches.

- **R8, all-or-nothing edits.** SKILL.md's section
  [Plan once, preview and commit the same edit](../../skills/games/game-tile-worlds/SKILL.md#plan-once-preview-and-commit-the-same-edit)
  gives the reason: when any precondition fails, the
  commit applies nothing and replans from current state, so the world never holds part of an edit.
- **R2, coordinates through one topology contract.** SKILL.md's section
  [Establish one grid contract](../../skills/games/game-tile-worlds/SKILL.md#establish-one-grid-contract) gives the reason: arithmetic
  that works on one row parity fails on the other, and floor division matters once an unbounded map
  admits negative coordinates.
- **R6, missing signatures fail visibly.** SKILL.md's section
  [Resolve connectivity from semantics](../../skills/games/game-tile-worlds/SKILL.md#resolve-connectivity-from-semantics) gives the
  reason: an arbitrary
  closest-match fallback hides holes until a rare neighborhood appears in production.

## Benchmark history

game-tile-worlds' results are listed in [Benchmark history](../reports/benchmarks.md#game-tile-worlds);
no benchmark has been recorded for game-tile-worlds.[^no-result]

## Known gaps

game-tile-worlds has no benchmark cases, so every requirement, R1 to R12, is Not yet
measured.[^no-cases] No case tests the boundary with game-world-simulations, which declines tile
storage and map edits but owns invalidation inside the tick.[^simulations][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-tile-worlds/SKILL.md) loads the skill
    for tile maps, board grids, autotiling, placement, occupancy, stacked cells, map-edit commands and
    incremental updates, and declines pathfinding, engine APIs, isometric projection or depth, camera
    behavior and generic rendering.
[^opening]: [SKILL.md, opening](../../skills/games/game-tile-worlds/SKILL.md#build-tile-based-worlds)
    makes semantic grid state authoritative and treats every visual and derived product as a view
    rebuilt from it.
[^boundaries]: [SKILL.md, Keep boundaries clear](../../skills/games/game-tile-worlds/SKILL.md#keep-boundaries-clear)
    leaves engine APIs to the engine's own guidance, simulation cadences to the world simulation and
    staged generation to world generation, keeps the tile-coordinate boundary of each, and treats
    pathfinding as a consumer of the grid.
[^pathfinding]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) loads for
    pathfinding and agent movement over grids, graphs and navmeshes.
[^isometric]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md)
    loads for isometric projection, picking, footpoints and depth order, and declines tile simulation
    and autotiling.
[^cameras]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md)
    loads for a game's camera and viewpoint.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for
    a 2D renderer, draw order, batching and dirty chunks, and declines tile simulation.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for fields, networks, stocks, agents, cadences and local invalidation inside a world
    simulation, and declines tile storage and map edits.
[^generation]: [game-world-generation's SKILL.md](../../skills/games/game-world-generation/SKILL.md)
    loads for procedural world generation, staged passes, constraints, repair and seed sweeps.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for work inside the
    Godot engine.
[^no-cases]: [`bench/`](../../bench/) holds no `game-tile-worlds` folder, so game-tile-worlds has no
    benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-tile-worlds as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-tile-worlds` folder.
