---
title: game-animation
subtitle: engine-agnostic runtime animation as a presentation of committed game meaning, with clip and transition contracts, one movement authority, safe events and a transition proof matrix
intent: |
  game-animation exists so that animation shows what the game has already decided, can be interrupted
  at any point, and never becomes the hidden owner of movement or of a gameplay outcome.
---

**`game-animation`** is the catalog's skill for engine-agnostic runtime game animation.[^description]
When both the controller and the animation's root motion advance an actor, the two drift apart and a
corrective snap hides the drift.[^movement] game-animation makes animation a faithful, interruptible presentation of committed game meaning: one
owner holds world movement and durable outcomes, and the animation graph realizes poses, timing and
emphasis.[^opening] Drawing the animation frames belongs to [game-2d-art](game-2d-art.md), and what a
character decides to do to [game-agent-behavior](game-agent-behavior.md).[^art][^agents]

## Scope

game-animation covers semantic state and clip contracts, state machines, transitions, blend spaces,
layers and masks, one-shots, interruptions, synchronization, in-place versus root-motion authority,
animation events, snapshot interpolation, stable pivots or footpoints, and 2D or isometric directional
animation.[^description] Its workflow supplies semantic clip and transition contracts, one movement
authority, event-safety rules and a transition proof matrix.[^description]

## Neighboring work

game-animation realizes what other systems commit, and leaves each of those systems to its
owner.[^description]

| Work | Owner |
|---|---|
| Drawing animation frames, sheets and their export metadata | [game-2d-art](game-2d-art.md)[^art] |
| What a character decides to do: needs, jobs, behavior trees and utility AI | [game-agent-behavior](game-agent-behavior.md)[^agents] |
| Simulation truth, fixed-step ticks and snapshots | [game-runtimes](game-runtimes.md) and [game-world-simulations](game-world-simulations.md)[^runtimes][^worldsim] |
| Isometric projection, depth and quarter-turn view math | [game-isometric-worlds](game-isometric-worlds.md); game-animation consumes the view rotation for facing[^iso][^direction] |
| Renderer architecture: draw order, culling and batching | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Engine-specific animation APIs | the engine's own skill, such as [using-unreal-engine](using-unreal-engine.md) or [using-godot](using-godot.md)[^unreal][^godot] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-animation records the authority and vocabulary before building a graph: observable semantic states, which system owns world displacement for each action, the presentation clock and discontinuities, clip identities, allowed transitions, layer ownership and target views and frame rates. | [Establish authority and vocabulary](../../skills/games/game-animation/SKILL.md#establish-authority-and-vocabulary) | Not yet measured |
| R2 | game-animation names semantic intent apart from asset names and maps state to animation through one adapter, so the graph never infers durable gameplay state from the visible frame, pose, blend weight or an engine callback. | [Establish authority and vocabulary](../../skills/games/game-animation/SKILL.md#establish-authority-and-vocabulary) | Not yet measured |
| R3 | game-animation declares a contract for every clip or directional family, validates it at import, rejects or visibly substitutes a missing clip, incompatible rig, missing direction or unstable base, and never repairs source mistakes with per-character runtime offsets. | [Define clips as runtime contracts](../../skills/games/game-animation/SKILL.md#define-clips-as-runtime-contracts) | Not yet measured |
| R4 | game-animation builds the least complex graph that expresses the contract, defines every transition's source, destination, condition, priority, blend, reset or resume and interruptibility, keeps any-state transitions for true high-priority reactions, and declares precedence where two layers author the same joint or component. | [Build graphs around behavior](../../skills/games/game-animation/SKILL.md#build-graphs-around-behavior) | Not yet measured |
| R5 | game-animation gives world movement one authority: in-place animation by default when gameplay, navigation or physics owns position, root motion applied once through the movement and collision contract when chosen, and an explicit handoff when an action changes authority. | [Choose one movement authority](../../skills/games/game-animation/SKILL.md#choose-one-movement-authority) | Not yet measured |
| R6 | game-animation commits damage, item transfer, resource use, cooldowns, spawns and objective state through the authoritative action timeline, uses clip markers only for presentation, and makes presentation events idempotent or gives them occurrence identity. | [Keep event semantics safe](../../skills/games/game-animation/SKILL.md#keep-event-semantics-safe) | Not yet measured |
| R7 | game-animation interpolates visual transforms between coherent snapshots on the presentation clock, never feeds the interpolated pose back into simulation, and marks teleports, spawns and corrections so interpolation snaps. | [Handle interpolation, direction, and isometric views](../../skills/games/game-animation/SKILL.md#handle-interpolation-direction-and-isometric-views) | Not yet measured |
| R8 | game-animation keeps facing authoritative in world space, converts it through the active view rotation into an authored direction family, places every frame from the same contact footpoint, mirrors only when asymmetry stays correct, and remaps facing, attachments, effects and selection together on rotation. | [Handle interpolation, direction, and isometric views](../../skills/games/game-animation/SKILL.md#handle-interpolation-direction-and-isometric-views) | Not yet measured |
| R9 | game-animation proves transitions through the shipped path: every state and transition enumerated, one-shots interrupted at start, middle, marker boundaries and end, inputs swept to their extremes, missing clips and reduced LOD forced, and the live target inspected at gameplay scale. | [Prove transitions through the shipped path](../../skills/games/game-animation/SKILL.md#prove-transitions-through-the-shipped-path) | Not yet measured |
| R10 | game-animation loads for engine-agnostic runtime animation, from clip contracts to root motion and directional sprites, and stays out of drawing animation assets, simulation truth, character AI, isometric projection, renderer architecture and engine-specific APIs alone. | [SKILL.md description](../../skills/games/game-animation/SKILL.md) | Not yet measured |

## Protected requirements

game-animation protects two requirements, each a trap the skill teaches.

- **R6, durable facts outside animation events.** SKILL.md's section
  [Keep event semantics safe](../../skills/games/game-animation/SKILL.md#keep-event-semantics-safe) gives the reason: marker
  delivery may be filtered, blended, skipped by a seek, repeated after a correction or suppressed at an
  LOD.
- **R5, one movement authority.** SKILL.md's section
  [Choose one movement authority](../../skills/games/game-animation/SKILL.md#choose-one-movement-authority) gives the reason: when controller
  displacement and root displacement both advance the actor, a snap ends up hiding the drift.

## Benchmark history

game-animation's results are listed in [Benchmark history](../reports/benchmarks.md#game-animation); no benchmark has
been recorded for game-animation.[^no-result]

## Known gaps

game-animation has no benchmark cases, so every requirement, R1 to R10, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-animation/SKILL.md) loads the skill for
    engine-agnostic runtime animation, supplies clip and transition contracts, one movement authority,
    event-safety rules and a transition proof matrix, and declines drawing animation assets,
    simulation truth, character AI, isometric projection, renderer architecture and engine-specific
    APIs alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-animation/SKILL.md#engineer-game-animation)
    makes animation a presentation of committed game meaning, with one owner for world movement and
    durable outcomes.
[^direction]: [SKILL.md, Handle interpolation, direction, and isometric views](../../skills/games/game-animation/SKILL.md#handle-interpolation-direction-and-isometric-views)
    converts world facing into view facing through the active view rotation.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D
    game art, animation sheets included.
[^agents]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) loads for
    how game agents decide what to do.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for game
    loops, fixed-step simulation, entity mutation and deterministic replays.
[^worldsim]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for a world simulation's authoritative state, phases and snapshots.
[^iso]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md) loads for
    isometric projection, depth order and quarter-turn view rotation.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for a
    2D renderer's draw order, culling and batching.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal Engine code and tooling.
[^godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) loads for a Godot 4 game.
[^movement]: [SKILL.md, Choose one movement authority](../../skills/games/game-animation/SKILL.md#choose-one-movement-authority)
    gives as its bad example controller displacement and root displacement both advancing the actor,
    then a snap hiding the drift.
[^no-cases]: [`bench/`](../../bench/) holds no `game-animation` folder, so game-animation has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-animation as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-animation` folder.
