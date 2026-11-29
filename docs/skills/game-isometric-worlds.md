---
title: game-isometric-worlds
subtitle: isometric and dimetric projection, surface picking, footpoints, occlusion order, culling and quarter-turn rotation
intent: |
  game-isometric-worlds exists so that drawing, picking, anchoring, depth and culling in an isometric
  world agree on one set of coordinates, and keep agreeing at elevation, overlap, the viewport's edge
  and every rotation.
---

**`game-isometric-worlds`** is the catalog's skill for a 2D isometric or dimetric world's projection,
picking, depth and rotation.[^description] A scene that looks isometric but uses different assumptions
for drawing, picking, anchors, depth and culling fails first at elevation, overlap, viewport edges or
rotation, so game-isometric-worlds treats the view as one coordinate-and-visibility
contract.[^opening] Tile storage and autotiling belong to [game-tile-worlds](game-tile-worlds.md),
and renderer architecture to [game-2d-rendering](game-2d-rendering.md).[^tiles][^rendering]

## Scope

game-isometric-worlds covers projection, grid-to-screen conversion, elevated or sloped picking, sprite
footpoints, depth and occlusion order, stacked surfaces, viewport culling and quarter-turn view
rotation.[^description] Its contract owns where a world point appears, which surface a
pointer hits, where a sprite touches the ground, which overlapping element is visible, and which world
content may affect the viewport.[^boundary]

## Neighboring work

game-isometric-worlds projects and inspects the accepted output of other systems without owning
them.[^boundary]

| Work | Owner |
|---|---|
| Tile state, autotiling, footprints and map edits | [game-tile-worlds](game-tile-worlds.md), whose description declines isometric projection and depth[^tiles] |
| Renderer architecture: snapshots, batching, sampling and shaders | [game-2d-rendering](game-2d-rendering.md), which consumes the projection's dependency order[^rendering] |
| Player-facing pan, zoom, framing and input feel | [game-cameras-and-controls](game-cameras-and-controls.md)[^cameras][^boundary] |
| Sprite and tile production | [game-2d-art](game-2d-art.md)[^art] |
| World-generation stages and seeds | [game-world-generation](game-world-generation.md)[^worldgen][^boundary] |
| Runtime animation state and directional clip selection | [game-animation](game-animation.md)[^animation][^boundary] |
| Concrete engine APIs | the engine's own skill, such as [using-godot](using-godot.md)[^godot] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-isometric-worlds names every coordinate space before writing conversion code, and records axis directions, origin, tile basis, elevation units and sign, camera transform order, map bounds, rotation convention, what a coordinate denotes, and the floor and exact-edge tie rules. | [Freeze the coordinate contract](../../skills/games/game-isometric-worlds/SKILL.md#freeze-the-coordinate-contract), [coordinate-and-picking.md, Define cell ownership at boundaries](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#define-cell-ownership-at-boundaries) | Not yet measured |
| R2 | game-isometric-worlds expresses the projection once as basis vectors, derives the inverse from that same basis rather than a second hand-tuned formula, and inverts the whole transform chain using the live values that drew the frame. | [Freeze the coordinate contract](../../skills/games/game-isometric-worlds/SKILL.md#freeze-the-coordinate-contract), [coordinate-and-picking.md, Derive the known-height inverse](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#derive-the-known-height-inverse), [coordinate-and-picking.md, Invert the entire transform chain](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#invert-the-entire-transform-chain) | Not yet measured |
| R3 | game-isometric-worlds defaults to an affine parallel projection, treats the 2:1 diamond as dimetric, and chooses true isometric only when the view or asset contract calls for it. | [Freeze the coordinate contract](../../skills/games/game-isometric-worlds/SKILL.md#freeze-the-coordinate-contract), [coordinate-and-picking.md, Choose and name the basis](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#choose-and-name-the-basis) | Not yet measured |
| R4 | game-isometric-worlds resolves a flat-plane pick against the actual surface with a bounded method, chooses the frontmost selectable hit among stacked surfaces, and returns an explicit miss outside the map unless the interaction promises clamping. | [Make draw and pick share one surface](../../skills/games/game-isometric-worlds/SKILL.md#make-draw-and-pick-share-one-surface), [coordinate-and-picking.md, Resolve height according to topology](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#resolve-height-according-to-topology) | Not yet measured |
| R5 | game-isometric-worlds defines slope topology once, as one surface function that drawing, normals, picking, placement and path contact all consume. | [Make draw and pick share one surface](../../skills/games/game-isometric-worlds/SKILL.md#make-draw-and-pick-share-one-surface), [coordinate-and-picking.md, Share slope topology](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#share-slope-topology) | Not yet measured |
| R6 | game-isometric-worlds gives every placeable or moving object an explicit logical footpoint, applies the sprite offset as presentation only, and keeps bitmap rectangle, pivot, collision footprint, occupied cells and sorting footprint as distinct data. | [Anchor at the world contact](../../skills/games/game-isometric-worlds/SKILL.md#anchor-at-the-world-contact), [coordinate-and-picking.md, Separate footpoint from pixels](../../skills/games/game-isometric-worlds/references/coordinate-and-picking.md#separate-footpoint-from-pixels) | Not yet measured |
| R7 | game-isometric-worlds chooses the simplest ordering model whose assumptions the world satisfies, orders tall, multi-cell and stacked content by pairwise dependencies from world extents, splits or clips when dependencies cycle, and never lets a stable id override a known dependency. | [Order occlusion, not filenames](../../skills/games/game-isometric-worlds/SKILL.md#order-occlusion-not-filenames), [depth-visibility-and-rotation.md, State the ordering assumptions](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#state-the-ordering-assumptions), [depth-visibility-and-rotation.md, Build dependencies only where pixels may overlap](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#build-dependencies-only-where-pixels-may-overlap), [depth-visibility-and-rotation.md, Model stacked surfaces explicitly](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#model-stacked-surfaces-explicitly) | Not yet measured |
| R8 | game-isometric-worlds culls from projected visual extent, inverting the viewport at the supported elevation extremes and deriving every margin, and proves the optimized set never omits an item whose pixels reach the viewport. | [Cull from possible pixels](../../skills/games/game-isometric-worlds/SKILL.md#cull-from-possible-pixels), [depth-visibility-and-rotation.md, Derive a conservative cull region](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#derive-a-conservative-cull-region) | Not yet measured |
| R9 | game-isometric-worlds keeps stored coordinates orientation-independent, defines each quarter-turn as a remap with an exact inverse for non-square maps, and rotates projection, picking, depth, culling, footprints, slope directions, directional sprites and overlays together. | [Treat every rotation as a complete view](../../skills/games/game-isometric-worlds/SKILL.md#treat-every-rotation-as-a-complete-view), [depth-visibility-and-rotation.md, Define quarter-turn remaps](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#define-quarter-turn-remaps) | Not yet measured |
| R10 | game-isometric-worlds inspects composed worlds through the player view with overlays resolving stable ids from the drawn snapshot, and fixes a defect in the semantic state at its owning rule rather than with sprite offsets or orientation-specific exceptions. | [Inspect composed worlds through the player view](../../skills/games/game-isometric-worlds/SKILL.md#inspect-composed-worlds-through-the-player-view) | Not yet measured |
| R11 | game-isometric-worlds proves parity with automated round trips, pinned edge cases, pick-versus-draw comparison, an orientation proof matrix and four quarter-turns returning identity, and also inspects the running renderer. | [Prove parity and boundaries](../../skills/games/game-isometric-worlds/SKILL.md#prove-parity-and-boundaries), [depth-visibility-and-rotation.md, Use an orientation proof matrix](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#use-an-orientation-proof-matrix) | Not yet measured |
| R12 | game-isometric-worlds loads for an isometric or dimetric world's projection, picking, footpoints, depth, culling and rotation, and stays out of tile simulation, renderer architecture, camera feel, engine APIs and asset production alone. | [SKILL.md description](../../skills/games/game-isometric-worlds/SKILL.md) | Not yet measured |

## Protected requirements

game-isometric-worlds protects three requirements: a guard against unintended edits and two traps the
skill teaches.

- **R4, an explicit miss off the map.** SKILL.md's section
  [Make draw and pick share one surface](../../skills/games/game-isometric-worlds/SKILL.md#make-draw-and-pick-share-one-surface) gives the
  reason: silent
  clamping turns off-map clicks into edits.
- **R7, dependencies over a stable id.** depth-visibility-and-rotation.md's section
  [State the ordering assumptions](../../skills/games/game-isometric-worlds/references/depth-visibility-and-rotation.md#state-the-ordering-assumptions)
  gives the reason: adding an arbitrary
  multiple of height to a row key can repair one screenshot while reversing another overlap.
- **R8, culling that omits nothing visible.** SKILL.md's section
  [Cull from possible pixels](../../skills/games/game-isometric-worlds/SKILL.md#cull-from-possible-pixels) gives the reason: a guessed
  tile count fails when relief, tile ratio or orientation changes.

## Benchmark history

game-isometric-worlds's results are listed in [Benchmark history](../reports/benchmarks.md#game-isometric-worlds); no benchmark has
been recorded for game-isometric-worlds.[^no-result]

## Known gaps

game-isometric-worlds has no benchmark cases, so every requirement, R1 to R12, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-isometric-worlds/SKILL.md) loads the
    skill for an isometric or dimetric world's projection, picking, footpoints, depth, stacked surfaces,
    culling and quarter-turn rotation, and declines tile simulation or autotiling, general renderer
    architecture, camera feel, engine APIs and asset production alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-isometric-worlds/SKILL.md#build-isometric-worlds)
    treats the view as one coordinate-and-visibility contract and names where mixed assumptions fail.
[^boundary]: [SKILL.md, Keep the boundary narrow](../../skills/games/game-isometric-worlds/SKILL.md#keep-the-boundary-narrow)
    leaves tile state, renderer architecture, sprite production, camera feel, simulation state,
    generation and animation state to their own systems, and keeps the projection, inverse picking,
    depth, culling and directional remap.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for tile
    maps, autotiling, footprints and map edits, and declines isometric projection or depth.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for a
    2D renderer or render seam, and declines isometric projection math.
[^cameras]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md)
    loads for a game's camera, viewpoint, controls and motion comfort.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D
    game art, and declines projection math.
[^worldgen]: [game-world-generation's SKILL.md](../../skills/games/game-world-generation/SKILL.md)
    loads for procedural world generation, its seeds and staged passes.
[^animation]: [game-animation's SKILL.md](../../skills/games/game-animation/SKILL.md) loads for runtime
    animation, including 2D or isometric directional animation, and declines isometric projection.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for a Godot 4 game,
    tile maps and isometric grids included.
[^no-cases]: [`bench/`](../../bench/) holds no `game-isometric-worlds` folder, so game-isometric-worlds has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-isometric-worlds as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-isometric-worlds` folder.
