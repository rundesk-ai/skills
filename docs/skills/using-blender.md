---
title: using-blender
subtitle: Blender geometry built and exported from a script, the headless determinism contract, modifier orders, UVs and normals, and the assertions before an export
intent: |
  using-blender exists so that a model built in Blender can be rebuilt from its script on another
  machine, in a build with no display, and leaves Blender with geometry its consumer accepts.
---

**`using-blender`** is the catalog's skill for building and driving Blender: blocking out geometry with
primitives and modifiers, cleaning up non-manifold or boolean output, setting origins, UVs and
normals, running Blender headless from Python and exporting to glTF or FBX.[^description] Blender run
interactively behaves differently from Blender headless, and a script that worked in the interface
produces different or empty geometry in a background run.[^opening][^operators] using-blender holds
one property above the rest: the same inputs produce the same geometry on another machine, in a build
with no display, next month.[^opening] Deciding what a model should look like belongs to
[game-3d-models](game-3d-models.md).[^description][^models]

## Scope

using-blender covers running Blender and getting geometry out of it correctly: the invocation, the
data API that replaces operators, the modifier stack, UVs, normals, material slots and the
export.[^description][^opening] using-blender also covers working out why a script that behaved in the
interface produces different or empty geometry in a background run.[^description]

## Neighboring work

using-blender declines deciding what a model should look like or how it is decomposed, engine-side
import settings, material graphs and texture painting.[^description] The nearby work has one owner
each:

| Work | Owner |
|---|---|
| What a model should look like, its references, and which parts deserve independent authoring | [game-3d-models](game-3d-models.md)[^models] |
| Importing a Blender, glTF or FBX mesh into Unreal Engine | [using-unreal-engine](using-unreal-engine.md)[^unreal] |
| Resources and the import cache in a Godot 4 project | [using-godot](using-godot.md)[^godot] |
| Production 2D sprites, tiles and atlases | [game-2d-art](game-2d-art.md)[^art] |
| Material graphs and texture painting | no skill in the catalog; using-blender declines both[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-blender confirms the installed Blender version and reads that build's own API documentation before writing against the API, rather than recalling an API that changed between releases. | [Confirm the version before using the API](../../skills/stacks/using-blender/SKILL.md#confirm-the-version-before-using-the-api), [shading-uvs-and-materials.md, The normals migration](../../skills/stacks/using-blender/references/shading-uvs-and-materials.md#the-normals-migration) | Not yet measured |
| R2 | using-blender runs Blender headless with `--factory-startup` and with `--python-exit-code 1` placed before `--python`, so a crashed script does not report success. | [The determinism contract](../../skills/stacks/using-blender/SKILL.md#the-determinism-contract), [headless-and-determinism.md, The invocation, flag by flag](../../skills/stacks/using-blender/references/headless-and-determinism.md#the-invocation-flag-by-flag) | Not yet measured |
| R3 | using-blender seeds every random draw from stable inputs, never iterates a Python `set` of bmesh elements or datablocks unsorted, and hashes the geometry rather than the exported file. | [The determinism contract](../../skills/stacks/using-blender/SKILL.md#the-determinism-contract), [headless-and-determinism.md, Ordering hazards](../../skills/stacks/using-blender/references/headless-and-determinism.md#ordering-hazards) | Not yet measured |
| R4 | using-blender builds with `bpy.data`, `bmesh` and `from_pydata` instead of `bpy.ops`, and wraps an unavoidable operator in `temp_override` with a comment saying why no data-API path exists. | [Build with data, never operators](../../skills/stacks/using-blender/SKILL.md#build-with-data-never-operators), [headless-and-determinism.md, Why operators misbehave headlessly](../../skills/stacks/using-blender/references/headless-and-determinism.md#why-operators-misbehave-headlessly) | Not yet measured |
| R5 | using-blender calls `depsgraph.update()` before reading evaluated geometry, and holds datablock references rather than looking them up by a name Blender may have suffixed. | [Build with data, never operators](../../skills/stacks/using-blender/SKILL.md#build-with-data-never-operators), [headless-and-determinism.md, Datablock name collisions](../../skills/stacks/using-blender/references/headless-and-determinism.md#datablock-name-collisions), [headless-and-determinism.md, Depsgraph: evaluate before you read](../../skills/stacks/using-blender/references/headless-and-determinism.md#depsgraph-evaluate-before-you-read) | Not yet measured |
| R6 | using-blender blocks out masses as primitives at real scale, one Blender unit to one meter, adds structure through the modifier stack in an order that gives the intended result, and applies scale before Bevel, Solidify or Array. | [Build with primitives and modifiers, not with placed vertices](../../skills/stacks/using-blender/SKILL.md#build-with-primitives-and-modifiers-not-with-placed-vertices), [modeling-in-blender.md, The modifier stack is the model, until you apply it](../../skills/stacks/using-blender/references/modeling-in-blender.md#the-modifier-stack-is-the-model-until-you-apply-it) | Not yet measured |
| R7 | using-blender projects UVs on procedural geometry instead of unwrapping, authors normals explicitly, and exports FBX with `mesh_smooth_type='FACE'`. | [UVs and normals](../../skills/stacks/using-blender/SKILL.md#uvs-and-normals), [shading-uvs-and-materials.md, Procedural geometry has no UVs, and nothing will tell you](../../skills/stacks/using-blender/references/shading-uvs-and-materials.md#procedural-geometry-has-no-uvs-and-nothing-will-tell-you), [shading-uvs-and-materials.md, FBX must carry smoothing](../../skills/stacks/using-blender/references/shading-uvs-and-materials.md#fbx-must-carry-smoothing) | Not yet measured |
| R8 | using-blender picks the export format from what consumes it, applies transforms before export, declares and asserts the axis convention, unit scale and pivot, and calibrates the export flags on one asymmetric piece of known dimensions before authoring content. | [Export](../../skills/stacks/using-blender/SKILL.md#export) | Not yet measured |
| R9 | Before exporting, using-blender asserts against the evaluated mesh: bounds, pivot, no degenerate faces, no loose geometry, a UV layer on every loop, every `material_index` in range and every declared slot used. | [Assert before the export](../../skills/stacks/using-blender/SKILL.md#assert-before-the-export), [modeling-in-blender.md, Before the model leaves Blender](../../skills/stacks/using-blender/references/modeling-in-blender.md#before-the-model-leaves-blender), [headless-and-determinism.md, Depsgraph: evaluate before you read](../../skills/stacks/using-blender/references/headless-and-determinism.md#depsgraph-evaluate-before-you-read) | Not yet measured |
| R10 | using-blender commits nothing a connected Blender MCP produces: the script is the source. | [Confirm the version before using the API](../../skills/stacks/using-blender/SKILL.md#confirm-the-version-before-using-the-api), [headless-and-determinism.md, Where a connected Blender MCP fits](../../skills/stacks/using-blender/references/headless-and-determinism.md#where-a-connected-blender-mcp-fits) | Not yet measured |
| R11 | using-blender loads for building, driving, cleaning up and exporting Blender geometry, and for a script that misbehaves headlessly, and stays out of model design, engine-side import, material graphs and texture painting. | [SKILL.md description](../../skills/stacks/using-blender/SKILL.md) | Not yet measured |

## Protected requirements

using-blender protects four requirements, each a trap the skill teaches.

- **R2, a crash that reports failure.** [The determinism contract](../../skills/stacks/using-blender/SKILL.md#the-determinism-contract)
  gives the reason: Blender exits 0 on
  an uncaught traceback, so without `--python-exit-code 1` a crashed script reports success.
- **R4, data instead of operators.**
  [Build with data, never operators](../../skills/stacks/using-blender/SKILL.md#build-with-data-never-operators) gives the reason: a script built from operators
  works in the interface and produces different or empty geometry headlessly.
- **R6, scale applied before Bevel, Solidify or Array.**
  [Build with primitives and modifiers, not with placed vertices](../../skills/stacks/using-blender/SKILL.md#build-with-primitives-and-modifiers-not-with-placed-vertices)
  gives the reason: those
  modifiers work in local space, so a non-uniform scale makes the result uneven.
- **R9, assertions on the evaluated mesh.** using-blender's
  [headless-and-determinism.md, Depsgraph: evaluate before you read](../../skills/stacks/using-blender/references/headless-and-determinism.md#depsgraph-evaluate-before-you-read)
  gives the reason: an
  assertion on the unevaluated mesh passes while the exported geometry is broken.

## Benchmark history

using-blender has no recorded benchmark: [Benchmark history](../reports/benchmarks.md#using-blender)
lists none, and `./scripts/bench-status.sh --due` lists using-blender as never benchmarked, with no
result recorded.[^bench]

## Known gaps

using-blender has no benchmark case, validation record or result, so R1 to R11 are all not yet
measured: [`bench/`](../../bench/) holds no using-blender folder.[^bench] using-blender's sources file records the determinism contract, ordering hazards,
name-collision traps and assertion list as practice recorded after each failure was met, not as
measured results.[^sources]

[^description]: [SKILL.md, description](../../skills/stacks/using-blender/SKILL.md) loads the skill for
    building or driving Blender, cleanup, origins, UVs, normals, headless Python, glTF and FBX export,
    and a script that misbehaves in a background run, and declines model design, engine-side import
    settings, material graphs and texture painting.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-blender/SKILL.md#drive-blender-from-a-script)
    names the one property every rule serves, the same geometry from the same inputs on another
    machine, and leaves what a model should look like to design work.
[^operators]: [SKILL.md, Build with data, never operators](../../skills/stacks/using-blender/SKILL.md#build-with-data-never-operators)
    says `bpy.ops` resolves against a context that background mode lacks, producing different or
    empty geometry headlessly.
[^models]: [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) loads for planning
    what a 3D model should look like and which parts deserve independent authoring, and declines the
    mechanics of one modeling tool.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal Engine work including mesh import from Blender, glTF or FBX.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for Godot 4 engine
    work including resources and the import cache.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D game
    art such as sprites, tiles and atlases.
[^bench]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) run with `--due` lists
    using-blender as `never` with `no result recorded`, the status it gives a skill with no file under
    `bench/results/using-blender/`.
[^sources]: [sources.md, Recorded practice](../../skills/stacks/using-blender/references/sources.md#recorded-practice)
    calls the determinism contract, ordering hazards, name-collision traps and assertion list practice
    recorded after each failure was met, not measured results.
