---
title: game-2d-art
subtitle: production 2D game art held to a runtime contract of scale, base points, stable IDs, metadata and validation in the shipped path
intent: |
  game-2d-art exists so that a sprite, tile or animation sheet reads correctly in the game at its real
  size and survives import and packing, instead of looking finished only in an editor.
---

**`game-2d-art`** is the catalog's skill for production 2D game art: sprites, tiles, props,
characters, modular environment kits, animation sheets and atlases.[^description] A polished source
image with the wrong scale, base point, alpha or state vocabulary is not production-ready art, so
game-2d-art counts an asset complete only when it communicates its gameplay state in the target scene
and survives the runtime pipeline.[^opening] Drawing the sprites on screen belongs to
[game-2d-rendering](game-2d-rendering.md), and general visual assets with no game contract to
[designing-assets](designing-assets.md).[^rendering][^assets]

## Scope

game-2d-art covers defining, creating, generating, reviewing and integrating 2D game art, and supplies
an engine-neutral workflow for art direction, native-scale readability, pivots and footprints,
variants, export metadata and in-game validation.[^description] The work runs in a fixed order, from a
runtime brief and one representative asset through a locked visual grammar, spatial metadata and a
reusable family, to frozen masters and validation of the packed result.[^order] game-2d-art owns the
game-facing asset contract; choosing a medium, prompting an image model and rights provenance in
general are design-asset work.[^opening]

## Neighboring work

game-2d-art hands every runtime and world concern beside the asset to the skill that owns it.[^description][^opening]

| Work | Owner |
|---|---|
| A renderer or render seam: placement, draw order, culling, batching, sampling and shaders | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Isometric projection, depth order and quarter-turn views | [game-isometric-worlds](game-isometric-worlds.md)[^iso] |
| Grid occupancy, autotiling and footprints on a tile map | [game-tile-worlds](game-tile-worlds.md)[^tiles] |
| Runtime animation states, transitions, layers and event consumption | [game-animation](game-animation.md)[^animation] |
| Logos, icons, illustrations, textures and image prompting with no game contract | [designing-assets](designing-assets.md), whose description declines game sprites, tiles, animation sheets and atlases[^assets] |
| 3D models and the parts they are built from | [game-3d-models](game-3d-models.md), whose description declines 2D art[^models] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-2d-art writes a runtime brief before producing art: camera and view, target displays, reference resolution, on-screen size, sampler and scaling, lighting responsibility, interaction states, animation needs and memory or atlas limits, and it separates pixel art, filtered raster and vector-derived raster. | [Work in this order, step 1](../../skills/games/game-2d-art/SKILL.md#work-in-this-order), [runtime-art-contract.md, Brief one family before drawing volume](../../skills/games/game-2d-art/references/runtime-art-contract.md#brief-one-family-before-drawing-volume), [runtime-art-contract.md, Choose a raster contract deliberately](../../skills/games/game-2d-art/references/runtime-art-contract.md#choose-a-raster-contract-deliberately) | Not yet measured |
| R2 | game-2d-art proves one representative asset at native gameplay size in a representative scene before producing a family. | [Work in this order, step 2](../../skills/games/game-2d-art/SKILL.md#work-in-this-order), [Make asset families reproducible](../../skills/games/game-2d-art/SKILL.md#make-asset-families-reproducible) | Not yet measured |
| R3 | game-2d-art judges readability at gameplay scale against quiet, bright, dark and busy backgrounds, carries every critical distinction by more than color alone, and checks color-vision and high-contrast modes for gameplay-critical cues. | [Make readability a gameplay requirement](../../skills/games/game-2d-art/SKILL.md#make-readability-a-gameplay-requirement) | Not yet measured |
| R4 | game-2d-art gives every gameplay sprite a named base or pivot derived from its logical contact point, and explicit collision, selection and footprint shapes that do not follow the image's alpha. | [Work in this order, step 4](../../skills/games/game-2d-art/SKILL.md#work-in-this-order), [Keep art and gameplay geometry related but separate](../../skills/games/game-2d-art/SKILL.md#keep-art-and-gameplay-geometry-related-but-separate), [runtime-art-contract.md, Store placement independently of packed rectangles](../../skills/games/game-2d-art/references/runtime-art-contract.md#store-placement-independently-of-packed-rectangles) | Not yet measured |
| R5 | game-2d-art builds tile and modular kits from a placement matrix of runs, corners, ends, transitions, elevation and occlusion cases, and keeps dynamic neighbors, transient selection and global lighting out of reusable base sprites. | [Design kits around composition, not isolated beauty](../../skills/games/game-2d-art/SKILL.md#design-kits-around-composition-not-isolated-beauty), [runtime-art-contract.md, Build modular kits from a coverage matrix](../../skills/games/game-2d-art/references/runtime-art-contract.md#build-modular-kits-from-a-coverage-matrix) | Not yet measured |
| R6 | game-2d-art keeps a family manifest of stable semantic IDs that no filename, prompt, output order or atlas coordinate decides, and preserves each accepted master, because a seed alone does not reproduce the pixels. | [Make asset families reproducible](../../skills/games/game-2d-art/SKILL.md#make-asset-families-reproducible), [runtime-art-contract.md, Brief one family before drawing volume](../../skills/games/game-2d-art/references/runtime-art-contract.md#brief-one-family-before-drawing-volume) | Not yet measured |
| R7 | game-2d-art names animation states by gameplay meaning, exports their frame order and per-frame timing with a stable base point, and leaves gameplay authority in the simulation. | [Keep animation semantics stable](../../skills/games/game-2d-art/SKILL.md#keep-animation-semantics-stable), [runtime-art-contract.md, Validate animation sheets as data](../../skills/games/game-2d-art/references/runtime-art-contract.md#validate-animation-sheets-as-data) | Not yet measured |
| R8 | game-2d-art treats generated art as untrusted source material: it keeps the provenance record, inspects every output for drift, broken transparency, near duplicates and rights constraints, rebuilds pivots and metadata explicitly, and selects a coherent family before upscaling, slicing or packing. | [Treat generated art as untrusted source material](../../skills/games/game-2d-art/SKILL.md#treat-generated-art-as-untrusted-source-material), [runtime-art-contract.md, Review generated or outsourced art](../../skills/games/game-2d-art/references/runtime-art-contract.md#review-generated-or-outsourced-art) | Not yet measured |
| R9 | game-2d-art declares atlas trim, rotation, padding, alpha treatment, sampling and scale variants as settings the loader consumes, so repacking changes page and UV data and never a semantic ID or placement. | [Work in this order, step 6](../../skills/games/game-2d-art/SKILL.md#work-in-this-order), [runtime-art-contract.md, Pack without losing meaning](../../skills/games/game-2d-art/references/runtime-art-contract.md#pack-without-losing-meaning), [runtime-art-contract.md, Store placement independently of packed rectangles](../../skills/games/game-2d-art/references/runtime-art-contract.md#store-placement-independently-of-packed-rectangles) | Not yet measured |
| R10 | game-2d-art validates the imported, packed result rather than a loose source image, and records each failure as an art-contract defect without manual runtime offsets or silent rewrites of the source art. | [Work in this order, step 7](../../skills/games/game-2d-art/SKILL.md#work-in-this-order), [Prove completion](../../skills/games/game-2d-art/SKILL.md#prove-completion), [runtime-art-contract.md, Review generated or outsourced art](../../skills/games/game-2d-art/references/runtime-art-contract.md#review-generated-or-outsourced-art) | Not yet measured |
| R11 | game-2d-art loads for production 2D game art such as sprites, tiles, kits, animation sheets and atlases, and stays out of renderer implementation, projection math and general image prompting alone. | [SKILL.md description](../../skills/games/game-2d-art/SKILL.md) | Not yet measured |
| R12 | game-2d-art locks the visual grammar before producing a family, covering perspective, detail density, palette roles, outline, light direction and shadow ownership, and states which rules are authored into pixels and which the renderer adds. | [Work in this order, step 3](../../skills/games/game-2d-art/SKILL.md#work-in-this-order) | Not yet measured |

## Protected requirements

game-2d-art protects three requirements: an accessibility rule and two traps the skill teaches.

- **R3, more than color alone.** SKILL.md's [Common traps](../../skills/games/game-2d-art/SKILL.md#common-traps) table gives the
  reason: when one color carries a
  critical state, the state disappears for some players and on some backgrounds.
- **R4, explicit gameplay shapes.** SKILL.md's [Common traps](../../skills/games/game-2d-art/SKILL.md#common-traps) table gives
  the reason: when collision follows
  alpha automatically, a cosmetic edit changes gameplay.
- **R6, the accepted master kept.** SKILL.md's [Common traps](../../skills/games/game-2d-art/SKILL.md#common-traps) table gives
  the reason: when a seed or prompt is
  treated as the master, a later rerun silently changes shipped pixels.

## Benchmark history

game-2d-art's results are listed in [Benchmark history](../reports/benchmarks.md#game-2d-art); no benchmark has
been recorded for game-2d-art.[^no-result]

## Known gaps

game-2d-art has no benchmark cases, so every requirement, R1 to R12, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-2d-art/SKILL.md) loads the skill for
    production 2D game art, supplies the engine-neutral workflow from art direction to in-game
    validation, and declines renderer implementation, projection math and general-purpose image
    prompting alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-2d-art/SKILL.md#creating-2d-game-art) counts an
    asset complete only when it communicates its gameplay state in the target scene and survives the
    runtime pipeline, and leaves medium, image prompting, visual grammar in general and rights
    provenance to design-asset work.
[^order]: [SKILL.md, Work in this order](../../skills/games/game-2d-art/SKILL.md#work-in-this-order)
    lists the seven steps from runtime brief to validating the shipped path.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for
    a 2D renderer or render seam, including sprite placement, draw order, culling, batching, sampling
    and shaders, and declines asset creation.
[^iso]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md) loads for
    isometric projection, sprite footpoints, depth and occlusion order, and quarter-turn rotation.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for tile
    maps, autotiling, multi-cell placement and occupancy.
[^animation]: [game-animation's SKILL.md](../../skills/games/game-animation/SKILL.md) loads for runtime
    state and clip contracts, transitions, layers and animation events, and declines drawing animation
    assets.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    logos, icons, illustrations, textures and prompting image models, and declines game sprites,
    tiles, animation sheets and atlases.
[^models]: [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) loads for 3D models
    and their reusable parts, and declines 2D art.
[^no-cases]: [`bench/`](../../bench/) holds no `game-2d-art` folder, so game-2d-art has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-2d-art as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-2d-art` folder.
