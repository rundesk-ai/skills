---
title: using-axmol
subtitle: Axmol games against a pinned engine version, engine-object ownership, coordinates, shaders, atlases and platform builds
intent: |
  using-axmol exists so that an agent changing an Axmol game works against the engine version the
  project pins, keeps engine objects owned, and proves a fix on the target that failed rather than on
  a compile.
---

**`using-axmol`** is the catalog's skill for Axmol games: their engine version, engine-object
lifetime, scenes, input, UI, rendering, shaders, atlases, extensions, CMake integration and platform
builds.[^description] Axmol v2 is a C++20 LTS line and v3 an active-development line with
incompatible input and rendering changes, so using-axmol treats the pinned engine as the
contract.[^opening] using-axmol has an agent record the pinned engine first, trace every stored engine
pointer to an owner, and validate on the failing backend and live window.[^order] General C++ belongs
to [using-cpp](using-cpp.md).[^description][^cpp]

## Scope

using-axmol covers building, reviewing, debugging, configuring and migrating an Axmol game, from the
pinned engine version to platform builds.[^description] The rules were checked against Axmol tag
`v2.11.4`, and v3 roadmap items count as intent until the pinned source or a tagged release proves
them.[^line] Each finding is reported as symptom, cause, replacement and proof.[^report]

## Neighboring work

using-axmol declines general C++ with no Axmol and Cocos2d-x or any other fork of it.[^description]
The nearby work has one owner each:

| Work | Owner |
|---|---|
| C++ ownership, undefined behavior, headers and CMake with no Axmol boundary | [using-cpp](using-cpp.md)[^cpp] |
| Engine-agnostic game loops, fixed-step simulation, replays and save boundaries | [game-runtimes](game-runtimes.md)[^runtimes] |
| An engine-agnostic 2D renderer: draw order, culling, batching and pixel snapping | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Creating sprites, tiles, animation sheets and atlases | [game-2d-art](game-2d-art.md)[^art] |
| A Cocos2d-x project that is not Axmol | no skill in the catalog; using-axmol states the fork boundary[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-axmol records the engine tag or commit before changing code, checks GitHub Releases before recommending an upgrade, and treats v3 roadmap items as intent until the pinned source or a tagged release proves them. | [Establish the line before changing code](../../skills/stacks/using-axmol/SKILL.md#establish-the-line-before-changing-code), [Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order), [migration.md, Roadmap intent is mistaken for a contract](../../skills/stacks/using-axmol/references/migration.md#roadmap-intent-is-mistaken-for-a-contract) | [validation](../../bench/using-axmol/validation.md) AXM-W03, AXM-W04 and AXM-W07 |
| R2 | using-axmol rules out a stale or partial build before changing code: reconfigure, rebuild the affected target, and confirm the binary postdates the edit. | [Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order), [setup-and-build.md, A new source file never compiles](../../skills/stacks/using-axmol/references/setup-and-build.md#a-new-source-file-never-compiles) | Not yet measured |
| R3 | using-axmol replaces `new` and `delete` on engine objects with `create()`, scene ownership or `ax::RefPtr`, and an owning `std::vector` of engine pointers with `ax::Vector` or `RefPtr` elements. | [Defaults that prevent common failures](../../skills/stacks/using-axmol/SKILL.md#defaults-that-prevent-common-failures), [memory.md, A child leaks after scene teardown](../../skills/stacks/using-axmol/references/memory.md#a-child-leaks-after-scene-teardown), [memory.md, A stored pointer crashes on a later frame](../../skills/stacks/using-axmol/references/memory.md#a-stored-pointer-crashes-on-a-later-frame), [memory.md, A collection contains dead engine pointers](../../skills/stacks/using-axmol/references/memory.md#a-collection-contains-dead-engine-pointers) | [validation](../../bench/using-axmol/validation.md) AXM-W01 |
| R4 | using-axmol keeps Axmol headers out of domain and simulation code, so the core and its tests build and run without the engine or a graphics context. | [Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order), [architecture.md, Keep Axmol at the presentation edge](../../skills/stacks/using-axmol/references/architecture.md#keep-axmol-at-the-presentation-edge), [architecture.md, Enforce the boundary with a target](../../skills/stacks/using-axmol/references/architecture.md#enforce-the-boundary-with-a-target) | [validation](../../bench/using-axmol/validation.md) AXM-W02 |
| R5 | using-axmol validates a rendering or input change on the failing backend and live window, and never accepts a compile or an offline image as proof. | [Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order), [anti-patterns.md, Prove the finding](../../skills/stacks/using-axmol/references/anti-patterns.md#prove-the-finding) | [validation](../../bench/using-axmol/validation.md) AXM-W05 and AXM-W06 |
| R6 | using-axmol places HUD, camera and hit tests in one `getVisibleRect()`-based scene space and converts input into that space. | [Defaults that prevent common failures](../../skills/stacks/using-axmol/SKILL.md#defaults-that-prevent-common-failures), [scene-and-ui.md, HUD, camera, and hit tests disagree](../../skills/stacks/using-axmol/references/scene-and-ui.md#hud-camera-and-hit-tests-disagree) | Not yet measured |
| R7 | using-axmol ties listeners and schedules to the node they capture, or removes them at exit, and takes input callback signatures from the pinned header. | [scene-and-ui.md, Input or scheduled work reaches a departed node](../../skills/stacks/using-axmol/references/scene-and-ui.md#input-or-scheduled-work-reaches-a-departed-node) | Not yet measured |
| R8 | using-axmol writes an Axmol 2 shader stage with one non-sampler uniform block, and keeps a custom-shader batching change only when measured draw calls confirm it. | [Defaults that prevent common failures](../../skills/stacks/using-axmol/SKILL.md#defaults-that-prevent-common-failures), [graphics.md, Shader compiles on one backend and fails on another](../../skills/stacks/using-axmol/references/graphics.md#shader-compiles-on-one-backend-and-fails-on-another), [graphics.md, A visual effect multiplies draw calls](../../skills/stacks/using-axmol/references/graphics.md#a-visual-effect-multiplies-draw-calls) | Not yet measured |
| R9 | using-axmol keeps the engine submodule clean, putting project flags, packaging and extension choices in the project's own CMake files. | [setup-and-build.md, An engine update becomes patch reconciliation](../../skills/stacks/using-axmol/references/setup-and-build.md#an-engine-update-becomes-patch-reconciliation) | Not yet measured |
| R10 | using-axmol ports a Cocos2d-x project into a fresh Axmol template rather than reusing Cocos project files, and inventories every input seam before estimating a v2-to-v3 move. | [Defaults that prevent common failures](../../skills/stacks/using-axmol/SKILL.md#defaults-that-prevent-common-failures), [migration.md, A Cocos2d-x port inherits a broken build](../../skills/stacks/using-axmol/references/migration.md#a-cocos2d-x-port-inherits-a-broken-build), [migration.md, A v2-to-v3 estimate misses most input work](../../skills/stacks/using-axmol/references/migration.md#a-v2-to-v3-estimate-misses-most-input-work) | Not yet measured |
| R11 | using-axmol reports each finding as symptom, cause, replacement and proof, naming the smallest check that falsifies the diagnosis. | [Read only the reference the task needs](../../skills/stacks/using-axmol/SKILL.md#read-only-the-reference-the-task-needs), [anti-patterns.md, Prove the finding](../../skills/stacks/using-axmol/references/anti-patterns.md#prove-the-finding) | Not yet measured |
| R12 | using-axmol loads for Axmol engine behavior, and stays out of general C++ with no Axmol and of Cocos2d-x or another fork of it, which AXM-T03 and AXM-T04 test. | [SKILL.md description](../../skills/stacks/using-axmol/SKILL.md) | [validation](../../bench/using-axmol/validation.md) AXM-T01, AXM-T02, AXM-T03, AXM-T04, AXM-T05, AXM-T06 and AXM-T07 |

## Protected requirements

using-axmol protects three requirements, each a trap the skill teaches.

- **R3, engine objects owned.** using-axmol's
  [memory.md, A stored pointer crashes on a later frame](../../skills/stacks/using-axmol/references/memory.md#a-stored-pointer-crashes-on-a-later-frame)
  gives the reason: calling `delete` on a live engine object
  leaves every other reference holder dangling, because the holders are not notified.
- **R5, proof on the failing target.**
  [Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order) gives the reason: a successful compile or an
  offline image does not prove runtime rendering, input coordinates or batching.
- **R8, one uniform block per shader stage.**
  [Defaults that prevent common failures](../../skills/stacks/using-axmol/SKILL.md#defaults-that-prevent-common-failures)
  gives the reason: more than one
  non-sampler block in a v2 stage fails only on Metal.

## Benchmark history

using-axmol has no recorded benchmark: [Benchmark history](../reports/benchmarks.md#using-axmol) lists
none, and `bench/results/` holds no folder for using-axmol.[^validation]

## Known gaps

using-axmol's validation record lists trigger and workflow cases but marks none passed: the Claude Code
sample of AXM-T01, AXM-T03, AXM-W06 and AXM-T07 is pending, and Codex has not been run.[^validation]
No validation case builds or runs an Axmol project, so the cases behind R1, R3, R4 and R5 grade the
decision and the proof demanded rather than observed output.[^validation] R2 and R6 to R11 are not yet
measured. AXM-W06 grades rejecting a fluent assurance that the scene works now, which goes beyond
R5's rule on a compile or an offline image.[^validation][^order] AXM-W08 asks that a claim drawn only
from an undocumented project observation not be taught as an engine rule, and no section of
[SKILL.md](../../skills/stacks/using-axmol/SKILL.md) instructs that.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-axmol/SKILL.md) loads the skill for
    building, reviewing, debugging, configuring or migrating an Axmol game, and declines general C++
    without Axmol and Cocos2d-x or another fork of it.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-axmol/SKILL.md#use-axmol) treats the pinned
    engine as the contract and names v2 as C++20 LTS and v3 as active development with incompatible
    input and rendering changes.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-axmol/SKILL.md#work-in-this-order)
    records the engine, rules out a stale build, keeps the engine boundary, traces engine pointers to
    an owner and validates on the failing backend and live window.
[^line]: [SKILL.md, Establish the line before changing code](../../skills/stacks/using-axmol/SKILL.md#establish-the-line-before-changing-code)
    names tag `v2.11.4` as the version the rules were checked against.
[^report]: [SKILL.md, Read only the reference the task needs](../../skills/stacks/using-axmol/SKILL.md#read-only-the-reference-the-task-needs)
    reports findings as symptom, cause, replacement and proof.
[^cpp]: [using-cpp's SKILL.md](../../skills/stacks/using-cpp/SKILL.md) loads for C++ ownership,
    undefined behavior, organization and builds.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for
    engine-agnostic game loops, fixed-step simulation, replays and save boundaries.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for an
    engine-agnostic 2D renderer and declines engine APIs.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for creating sprites,
    tiles, animation sheets and atlases.
[^validation]: [validation.md](../../bench/using-axmol/validation.md) lists cases AXM-T01 to AXM-T07 and
    AXM-W01 to AXM-W08, records the last verification as not yet run against a live provider matrix,
    marks no case passed, and notes under Limits that no case builds or runs an Axmol project.
