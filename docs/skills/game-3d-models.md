---
title: game-3d-models
subtitle: 3D models built from the whole toward their parts, the tests that decide a part, kit contracts, and review against references at the target camera
intent: |
  game-3d-models exists so that a model is accepted against its references at the camera it is seen
  from, and so that a shared part such as a window is authored once and stays consistent across every
  asset that uses it.
---

**`game-3d-models`** is the catalog's skill for planning, designing, reviewing and revising 3D models
and the reusable parts they are built from.[^description] Two failures cost the most, and both are
decided before any geometry exists: a second window authored because nobody looked for the first,
which leaves two that drift apart, and parts polished before the assembled proportions work, which
spends effort where nobody sees it.[^opening] game-3d-models establishes the whole, decides the parts,
refines one representative and only then multiplies.[^opening] The mechanics of one modeling tool
belong to [using-blender](using-blender.md), and 2D art to [game-2d-art](game-2d-art.md).[^blender][^art]

## Scope

game-3d-models covers deciding what a model should look like, gathering and judging references,
choosing which pieces deserve independent authoring, keeping a shared part consistent across assets,
and judging the result against its references.[^description] game-3d-models supplies the build order
from the whole model to its parts, the tests that decide what becomes a part, the mating and variant
contracts a kit needs, and a review that separates form defects from surface defects.[^description]

## Neighboring work

game-3d-models decides form and decomposition and leaves tool mechanics, import and painting to their
owners.[^description]

| Work | Owner |
|---|---|
| Driving Blender: modifiers, cleanup, origins, UVs, headless runs and export | [using-blender](using-blender.md), whose description declines deciding what a model should look like[^blender] |
| Engine import settings and mesh import | the engine's own skill, such as [using-unreal-engine](using-unreal-engine.md) or [using-godot](using-godot.md)[^unreal][^godot] |
| Sprites, tiles and other 2D game art | [game-2d-art](game-2d-art.md)[^art] |
| Texture painting as a task of its own | [designing-assets](designing-assets.md), whose description covers textures among the visual assets it creates; using-blender declines texture painting, and game-3d-models records unfinished surface work as pending[^assets][^blender][^surface] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-3d-models records the target before modeling: intended use and camera, named references and what each establishes, scale anchor, proportion goals, material families, edge treatment, detail limits and refusals, kept where the work resumes and updated at every meaningful iteration. | [State the target before modeling](../../skills/games/game-3d-models/SKILL.md#state-the-target-before-modeling), [modeling-workflow.md, Begin with the target and a durable checkpoint](../../skills/games/game-3d-models/references/modeling-workflow.md#begin-with-the-target-and-a-durable-checkpoint) | Not yet measured |
| R2 | game-3d-models says so and asks when the references do not settle a detail, rather than inventing a historical or anatomical fact. | [State the target before modeling](../../skills/games/game-3d-models/SKILL.md#state-the-target-before-modeling) | Not yet measured |
| R3 | game-3d-models names every reference and what it establishes, treats generated imagery as a source candidate and never as production geometry, refuses the listed raster defects on sight, and records the provenance of every reference kept or rejected, with rights as a gate apart from appearance. | [Gather references, and judge them](../../skills/games/game-3d-models/SKILL.md#gather-references-and-judge-them), [reference-imagery.md, Generated imagery is a source candidate](../../skills/games/game-3d-models/references/reference-imagery.md#generated-imagery-is-a-source-candidate), [reference-imagery.md, Refuse on sight](../../skills/games/game-3d-models/references/reference-imagery.md#refuse-on-sight), [reference-imagery.md, Validate a raster before it directs anything](../../skills/games/game-3d-models/references/reference-imagery.md#validate-a-raster-before-it-directs-anything) | Not yet measured |
| R4 | game-3d-models settles silhouette, scale and proportion in a whole-model blockout at the target camera before refining parts, and develops one representative part in its assembly before multiplying production. | [Work from the whole toward the parts, and back](../../skills/games/game-3d-models/SKILL.md#work-from-the-whole-toward-the-parts-and-back), [modular-kits.md, The workflow for a complex asset](../../skills/games/game-3d-models/references/modular-kits.md#the-workflow-for-a-complex-asset) | Not yet measured |
| R5 | game-3d-models iterates by rendering, naming the largest visible defect, changing one coherent cause and rendering the same fixed view again, and revisits the premise when repeated edits do not move the defect. | [Work from the whole toward the parts, and back](../../skills/games/game-3d-models/SKILL.md#work-from-the-whole-toward-the-parts-and-back) | Not yet measured |
| R6 | game-3d-models makes a piece a part only when it repeats, varies independently, has a mating contract, moves independently or reads as its own shape at the target camera, stops when another subdivision buys nothing, and keeps design parts, authoring objects and delivered meshes distinct. | [Decide what becomes a part](../../skills/games/game-3d-models/SKILL.md#decide-what-becomes-a-part) | Not yet measured |
| R7 | game-3d-models searches for an existing part by role before authoring one, parameterizes a near fit instead of forking it, records why a new part differs, and registers every part, one-offs included. | [Look before you author](../../skills/games/game-3d-models/SKILL.md#look-before-you-author), [modular-kits.md, The parts catalog: look before you author](../../skills/games/game-3d-models/references/modular-kits.md#the-parts-catalog-look-before-you-author) | Not yet measured |
| R8 | game-3d-models declares a pivot policy per family and asserts, with the scene in memory before export, every part's origin at its declared mating point and the declared count per role. | [Prove the model](../../skills/games/game-3d-models/SKILL.md#prove-the-model), [modular-kits.md, The part census, asserted where the scene is](../../skills/games/game-3d-models/references/modular-kits.md#the-part-census-asserted-where-the-scene-is), [modular-kits.md, Pivot policy is declared per family and asserted](../../skills/games/game-3d-models/references/modular-kits.md#pivot-policy-is-declared-per-family-and-asserted) | Not yet measured |
| R9 | game-3d-models keeps a kit's contracts checkable: mating dimensions hardcoded in the consumer's test, a manifest that is never hand-edited, mating vertices on exact computed coordinates, and every declared variant combination checked to exist. | [modular-kits.md, The manifest is the mating contract](../../skills/games/game-3d-models/references/modular-kits.md#the-manifest-is-the-mating-contract), [modular-kits.md, Exact arithmetic at mating vertices](../../skills/games/game-3d-models/references/modular-kits.md#exact-arithmetic-at-mating-vertices), [modular-kits.md, Variants are an axis of the kit, not a late addition](../../skills/games/game-3d-models/references/modular-kits.md#variants-are-an-axis-of-the-kit-not-a-late-addition) | Not yet measured |
| R10 | game-3d-models reports the owner's actual verdict on appearance or "not yet given", and reports an unrendered model as prepared, never as visually proven or accepted because a check passed. | [Prove the model](../../skills/games/game-3d-models/SKILL.md#prove-the-model), [modeling-workflow.md, Completion evidence](../../skills/games/game-3d-models/references/modeling-workflow.md#completion-evidence) | Not yet measured |
| R11 | game-3d-models resumes from the recorded checkpoint by reconciling the recorded source with the actual files, never overwriting unexplained changes, and applies an earlier approval only to its recorded source and scope. | [modeling-workflow.md, Resume after compaction or a session change](../../skills/games/game-3d-models/references/modeling-workflow.md#resume-after-compaction-or-a-session-change) | Not yet measured |
| R12 | game-3d-models loads for planning, reviewing or revising 3D models and their reusable parts, and stays out of one modeling tool's mechanics, engine import settings, 2D art and texture painting as a task of its own. | [SKILL.md description](../../skills/games/game-3d-models/SKILL.md) | Not yet measured |
| R13 | game-3d-models reviews clay and material views separately, so a form defect is not mistaken for a surface one, and reviews the family's variants together with the accepted anchor at one physical scale, enlarging no small asset to hide a scale mismatch. | [Work from the whole toward the parts, and back](../../skills/games/game-3d-models/SKILL.md#work-from-the-whole-toward-the-parts-and-back) | Not yet measured |

## Protected requirements

game-3d-models protects four requirements: a guard against invented facts, a guard against claiming an
unseen result, a data-loss guard and a rights rule.

- **R2, no invented detail.** SKILL.md's section
  [State the target before modeling](../../skills/games/game-3d-models/SKILL.md#state-the-target-before-modeling) gives the reason: an invented
  historical or anatomical fact then has to be unpicked from every asset in the family.
- **R10, the owner's verdict.** SKILL.md's section [Prove the model](../../skills/games/game-3d-models/SKILL.md#prove-the-model)
  gives the reason: a passing check is not a look.
- **R11, unexplained changes kept.** modeling-workflow.md's section
  [Resume after compaction or a session change](../../skills/games/game-3d-models/references/modeling-workflow.md#resume-after-compaction-or-a-session-change)
  gives the reason: unexplained edits may not
  belong to the task, so the agent recovers in an isolated location and preserves them.
- **R3, rights as a separate gate.** reference-imagery.md's section
  [Validate a raster before it directs anything](../../skills/games/game-3d-models/references/reference-imagery.md#validate-a-raster-before-it-directs-anything)
  gives the reason: neither visual
  acceptance nor a tool's own label settles whether an image may be used.

## Benchmark history

game-3d-models's results are listed in [Benchmark history](../reports/benchmarks.md#game-3d-models); no benchmark has
been recorded for game-3d-models.[^no-result]

## Known gaps

game-3d-models has no benchmark cases, so every requirement, R1 to R13, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-3d-models/SKILL.md) loads the skill for
    3D models and their reusable parts, supplies the build order, part tests, kit contracts and
    form-versus-surface review, and declines one modeling tool's mechanics, engine import settings,
    2D art and texture painting as a task of its own.
[^opening]: [SKILL.md, opening](../../skills/games/game-3d-models/SKILL.md#design-a-model-and-the-parts-it-is-built-from)
    orders the work whole, parts, one representative, then multiply, and names the two costliest
    failures.
[^surface]: [modeling-workflow.md, Surface treatment is a required handoff](../../skills/games/game-3d-models/references/modeling-workflow.md#surface-treatment-is-a-required-handoff)
    records unimplemented surface work as pending with its next action, even though painting belongs
    to another task.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    visual design assets, textures and patterns among them, and declines game sprites, tiles,
    animation sheets and atlases.
[^blender]: [using-blender's SKILL.md](../../skills/stacks/using-blender/SKILL.md) loads for building
    or driving Blender and exporting from it, and declines deciding what a model should look like or
    how it is decomposed, engine-side import settings, material graphs and texture painting.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads
    for Unreal Engine work, including mesh import from Blender, glTF or FBX.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for a Godot 4
    game, its resources and import cache included.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D
    game art.
[^no-cases]: [`bench/`](../../bench/) holds no `game-3d-models` folder, so game-3d-models has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-3d-models as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-3d-models` folder.
