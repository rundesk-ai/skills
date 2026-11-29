---
title: game-2d-rendering
subtitle: an engine-agnostic 2D renderer as a read-only projection of game state, with semantic order, bounded work, explicit sampling and layered visual proof
intent: |
  game-2d-rendering exists so that a 2D renderer draws exactly what the game state says, in the right
  order, within derived limits, and is proven through the pipeline that ships.
---

**`game-2d-rendering`** is the catalog's skill for an engine-agnostic 2D renderer or render
seam.[^description] An offline compositor that repeats the renderer's placement or blend logic can
reproduce the same mistake and return a false green, and a viewport the ceilings never assumed can
overrun a command buffer.[^proof][^capacity] game-2d-rendering makes the renderer a bounded, read-only projection of
authoritative state, keeps semantic order intact before any optimization of draw submission, and
proves pixels through the shipped pipeline rather than a reconstruction.[^opening] The art that the
renderer draws belongs to [game-2d-art](game-2d-art.md), and isometric projection math to
[game-isometric-worlds](game-isometric-worlds.md).[^art][^iso]

## Scope

game-2d-rendering covers designing, implementing, reviewing and debugging a 2D renderer: snapshot
extraction, sprite placement and pivots, coordinate transforms, draw order, culling, pooling, batching,
atlas and page limits, dirty chunks, level of detail, pixel snapping and filtering, alpha, blending,
shaders and visual proof.[^description] Its contracts keep pixels faithful to authoritative state and
keep render work bounded without corrupting order.[^description]

## Neighboring work

game-2d-rendering consumes what neighboring systems decide and hands their rules back to them.[^description]

| Work | Owner |
|---|---|
| Sprites, tiles, atlases and their metadata as art | [game-2d-art](game-2d-art.md)[^art] |
| Isometric projection, picking, and the occlusion order of stacked or multi-cell content | [game-isometric-worlds](game-isometric-worlds.md); game-2d-rendering consumes its dependency order[^iso][^order] |
| Tile adjacency, autotiling, footprints and cross-chunk semantic invalidation | [game-tile-worlds](game-tile-worlds.md); game-2d-rendering expands only the closure the tile rules emit[^tiles][^bound] |
| Fixed-step snapshot timing and the interpolation clock | [game-runtimes](game-runtimes.md)[^runtimes][^snapshot] |
| Camera feel: framing, smoothing and motion comfort | [game-cameras-and-controls](game-cameras-and-controls.md)[^cameras] |
| Profiling and benchmarking a slow frame | [engineering-performance](engineering-performance.md)[^performance] |
| Engine APIs, shader syntax and batching mechanics of one engine | the engine's own skill, such as [using-godot](using-godot.md)[^godot] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-2d-rendering records the render contract before changing code: the state and tick boundary the renderer may observe, every coordinate space with one owner per transform, anchors and visual bounds, semantic passes and ordering key, sampling and alpha policy, display targets, and per-frame limits derived rather than assumed. | [Establish the render contract](../../skills/games/game-2d-rendering/SKILL.md#establish-the-render-contract) | Not yet measured |
| R2 | game-2d-rendering reads one coherent snapshot through an explicit adapter, never keeps a pointer into storage that may move or mutate, and never writes interpolation, animation phase, pooling, culling or level of detail back into authoritative state. | [Build one read-only presentation seam](../../skills/games/game-2d-rendering/SKILL.md#build-one-read-only-presentation-seam), [render-contracts.md, Extract a coherent render snapshot](../../skills/games/game-2d-rendering/references/render-contracts.md#extract-a-coherent-render-snapshot) | Not yet measured |
| R3 | game-2d-rendering implements each coordinate conversion once with its inverse derived from the same parameters, drives drawing, culling and picking overlays from that one chain, and rounds only at the final presentation boundary. | [render-contracts.md, Name every coordinate space](../../skills/games/game-2d-rendering/references/render-contracts.md#name-every-coordinate-space) | Not yet measured |
| R4 | game-2d-rendering places every sprite from an authored logical pivot such as feet or a contact point, never from the bitmap center or trimmed rectangle, and uses that same metadata for culling, picking and dirty expansion. | [Place and order by meaning](../../skills/games/game-2d-rendering/SKILL.md#place-and-order-by-meaning), [render-contracts.md, Place from a logical pivot](../../skills/games/game-2d-rendering/references/render-contracts.md#place-from-a-logical-pivot) | Not yet measured |
| R5 | game-2d-rendering orders draws by explicit passes and a stable semantic key ending in a stable ID, preserves a dependency order the projection supplies, and batches only adjacent compatible commands after ordering, never sorting by atlas, material, creation order or sprite center. | [Place and order by meaning](../../skills/games/game-2d-rendering/SKILL.md#place-and-order-by-meaning), [render-contracts.md, Order by semantic relationships](../../skills/games/game-2d-rendering/references/render-contracts.md#order-by-semantic-relationships), [scaling-and-updates.md, Batch after ordering](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#batch-after-ordering) | Not yet measured |
| R6 | game-2d-rendering culls by conservative visual bounds expanded from declared content facts before allocating render work, counts visible, culled, live, emitted and pooled items, and pools only after churn is proven, resetting every visible property on reuse. | [Bound work without breaking the picture](../../skills/games/game-2d-rendering/SKILL.md#bound-work-without-breaking-the-picture), [scaling-and-updates.md, Cull before materializing work](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#cull-before-materializing-work), [scaling-and-updates.md, Pool only expensive churn](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#pool-only-expensive-churn) | Not yet measured |
| R7 | game-2d-rendering derives each command and page ceiling from the index format and backend limits, asserts capacity before every append, and rolls over to another ordered page, never relying on a zoom floor or one developer's window. | [Bound work without breaking the picture](../../skills/games/game-2d-rendering/SKILL.md#bound-work-without-breaking-the-picture), [scaling-and-updates.md, Derive every page ceiling](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#derive-every-page-ceiling), [scaling-and-updates.md, Change representation at scale](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#change-representation-at-scale) | Not yet measured |
| R8 | game-2d-rendering expands the semantic closure the tile rules emit only for render dependencies such as overhang, filters and effects, rebuilds only dirty visible chunks, and gives each shared chunk edge one owner. | [Bound work without breaking the picture](../../skills/games/game-2d-rendering/SKILL.md#bound-work-without-breaking-the-picture), [scaling-and-updates.md, Invalidate dependency footprints](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#invalidate-dependency-footprints) | Not yet measured |
| R9 | game-2d-rendering switches foundational coverage such as terrain to another complete representation at each level-of-detail boundary, never into holes, with hysteresis or discrete zoom bands, kept render-only unless gameplay defines different information, and backed by an independent capacity guard. | [scaling-and-updates.md, Change representation at scale](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#change-representation-at-scale) | Not yet measured |
| R10 | game-2d-rendering chooses a sampling policy per asset family and one alpha representation that the importer, texture, tint, shader, intermediate targets and blend state all share, and keeps ordinary translucency in painter order. | [Make sampling and compositing explicit](../../skills/games/game-2d-rendering/SKILL.md#make-sampling-and-compositing-explicit), [pixels-shaders-and-proof.md, Choose a sampling policy per asset family](../../skills/games/game-2d-rendering/references/pixels-shaders-and-proof.md#choose-a-sampling-policy-per-asset-family), [pixels-shaders-and-proof.md, Keep alpha and color math consistent](../../skills/games/game-2d-rendering/references/pixels-shaders-and-proof.md#keep-alpha-and-color-math-consistent) | Not yet measured |
| R11 | game-2d-rendering proves the renderer in layers through production code: headless contract cases, captures through the shipped shaders and submission path, the live target, and a capacity guard at the largest viewport, never an offline compositor that repeats the logic or an auto-approved golden image. | [Prove the renderer in layers](../../skills/games/game-2d-rendering/SKILL.md#prove-the-renderer-in-layers), [pixels-shaders-and-proof.md, Build an honest proof stack](../../skills/games/game-2d-rendering/references/pixels-shaders-and-proof.md#build-an-honest-proof-stack) | Not yet measured |
| R12 | game-2d-rendering loads for a 2D renderer or render seam, from snapshots to shaders and visual proof, and stays out of asset creation, isometric projection math, tile simulation, engine APIs, profiling methodology and camera feel alone. | [SKILL.md description](../../skills/games/game-2d-rendering/SKILL.md) | Not yet measured |

## Protected requirements

game-2d-rendering protects three requirements: a guard against crashing the renderer and two traps
the skill teaches.

- **R7, capacity asserted before append.** scaling-and-updates.md's section
  [Change representation at scale](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#change-representation-at-scale)
  gives the reason: a misconfiguration
  or a new viewport must fail safely rather than overrun a command buffer.
- **R5, order before batching.** SKILL.md's section
  [Bound work without breaking the picture](../../skills/games/game-2d-rendering/SKILL.md#bound-work-without-breaking-the-picture)
  gives the reason: a larger
  batch is not a win if it changes overlap or crashes at an extreme viewport.
- **R11, proof through production code.** SKILL.md's section
  [Prove the renderer in layers](../../skills/games/game-2d-rendering/SKILL.md#prove-the-renderer-in-layers) gives the reason: an offline
  compositor that independently repeats placement or blend logic can reproduce the same mistake and
  return a false green.

## Benchmark history

game-2d-rendering's results are listed in [Benchmark history](../reports/benchmarks.md#game-2d-rendering); no benchmark has
been recorded for game-2d-rendering.[^no-result]

## Known gaps

game-2d-rendering has no benchmark cases, so every requirement, R1 to R12, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-2d-rendering/SKILL.md) loads the skill
    for a 2D renderer or render seam, supplies contracts that keep pixels faithful to state and work
    bounded, and declines asset creation, isometric projection math, tile simulation, engine APIs,
    profiling methodology and camera feel alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-2d-rendering/SKILL.md#engineer-2d-rendering)
    makes the renderer a bounded, read-only projection of authoritative state, orders before
    optimizing, and proves pixels through the shipped pipeline.
[^order]: [SKILL.md, Place and order by meaning](../../skills/games/game-2d-rendering/SKILL.md#place-and-order-by-meaning)
    has the renderer consume the projection's dependency-ordered stream when its rules establish
    pairwise occlusion.
[^bound]: [SKILL.md, Bound work without breaking the picture](../../skills/games/game-2d-rendering/SKILL.md#bound-work-without-breaking-the-picture)
    leaves adjacency, autotile, footprint and cross-chunk invalidation to the tile rules.
[^snapshot]: [render-contracts.md, Extract a coherent render snapshot](../../skills/games/game-2d-rendering/references/render-contracts.md#extract-a-coherent-render-snapshot)
    gives fixed-step snapshot timing and the interpolation clock to the gameplay runtime.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D
    game art, its metadata and atlases, and declines renderer implementation.
[^iso]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md) loads for
    isometric projection, picking, depth and occlusion order, and declines general renderer
    architecture.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for tile
    maps, autotiling, footprints and incremental tile-world updates, and declines generic rendering.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for game
    loops, fixed-step simulation and update ordering.
[^cameras]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md)
    loads for a game's camera, viewpoint, controls and motion comfort.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, benchmarking and proving an optimization.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for building and
    debugging a Godot 4 game, its engine behavior included.
[^proof]: [SKILL.md, Prove the renderer in layers](../../skills/games/game-2d-rendering/SKILL.md#prove-the-renderer-in-layers)
    makes production code the test surface, because an offline compositor that repeats placement or
    blend logic can return a false green.
[^capacity]: [scaling-and-updates.md, Change representation at scale](../../skills/games/game-2d-rendering/references/scaling-and-updates.md#change-representation-at-scale)
    keeps an independent capacity guard so a misconfiguration or a new viewport fails safely rather
    than overrunning a command buffer.
[^no-cases]: [`bench/`](../../bench/) holds no `game-2d-rendering` folder, so game-2d-rendering has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-2d-rendering as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-2d-rendering` folder.
