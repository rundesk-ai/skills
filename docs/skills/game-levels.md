---
title: game-levels
subtitle: game levels derived from measured movement, camera and challenge metrics, with beat maps, graybox blockouts, encounter state machines and validation before and after art
intent: |
  game-levels exists so that a level's space delivers the game's intended decisions and rhythm, and is
  proven playable in a cheap blockout before art makes changes expensive.
---

**`game-levels`** is the catalog's skill for planning, blocking out, implementing, critiquing and
iterating a game's levels.[^description] A level is not a decorated container: its dimensions, routes,
visibility, encounter state, resources and recovery rules shape what the player can perceive, choose,
execute and learn.[^opening] game-levels derives geometry and content from player, camera, movement,
challenge and progression metrics, then validates the space before art polish.[^description]
Procedural generation belongs to [game-world-generation](game-world-generation.md), and gameplay rules
with no spatial delivery to [game-design](game-design.md).[^worldgen][^design]

## Scope

game-levels covers levels, maps, spaces, routes, encounters, puzzles, checkpoints, wayfinding, gating
and spatial pacing.[^description] Its engine-neutral workflow runs from the spatial
contract through a beat map, a metrics-driven graybox and encounter state machines to validation at
final fidelity.[^description]

## Neighboring work

game-levels builds space for mechanics, views and assets that other skills define.[^description][^contract]

| Work | Owner |
|---|---|
| Procedural-generation algorithms for terrain, regions and settlements | [game-world-generation](game-world-generation.md), whose description declines authored level design[^worldgen] |
| Gameplay rules, loops, challenge and economy with no spatial delivery | [game-design](game-design.md), whose description declines level layout alone[^design] |
| The camera, viewpoint and controls a level is measured against | [game-cameras-and-controls](game-cameras-and-controls.md)[^cameras] |
| Sprites, tiles, props and 3D models that dress the space | [game-2d-art](game-2d-art.md) and [game-3d-models](game-3d-models.md)[^art][^models] |
| Onboarding, tutorials and HUD feedback | [game-player-experience](game-player-experience.md), whose description declines level geometry[^px] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-levels establishes the spatial contract from measured or prototype-derived metrics before building: collision dimensions and traversal distances, movement envelopes, camera framing and sightlines, enemy, hazard and resource ranges, checkpoint and reset behavior, and performance and accessibility constraints. | [Establish the spatial contract](../../skills/games/game-levels/SKILL.md#establish-the-spatial-contract) | Not yet measured |
| R2 | game-levels settles an unresolved view, input contract, rule or intended challenge before building space for it. | [Establish the spatial contract](../../skills/games/game-levels/SKILL.md#establish-the-spatial-contract) | Not yet measured |
| R3 | game-levels keeps unknown dimensions as relationships to measured envelopes, and labels any number a graybox needs before evidence exists as a disposable assumption with the traversal or playtest that will replace it. | [Establish the spatial contract](../../skills/games/game-levels/SKILL.md#establish-the-spatial-contract) | Not yet measured |
| R4 | game-levels writes a beat map before geometry, marks critical, optional, secret, return, escape and inaccessible paths with the reason for each branch, and does not make a critical route depend on one fragile cue or on color alone. | [Map intent before geometry](../../skills/games/game-levels/SKILL.md#map-intent-before-geometry) | Not yet measured |
| R5 | game-levels paces a level through meaningful changes in decision density, pressure, traversal, information, reward, safety and spectacle, not empty distance or constant escalation, and gives players room to apply a new concept before combining it. | [Map intent before geometry](../../skills/games/game-levels/SKILL.md#map-intent-before-geometry) | Not yet measured |
| R6 | game-levels builds the cheapest playable graybox with art modular or absent, exercises movement extremes, alternate routes, camera collision and assists, and verifies spawn and checkpoint state beyond the first clean traversal. | [Block out with gameplay metrics](../../skills/games/game-levels/SKILL.md#block-out-with-gameplay-metrics) | Not yet measured |
| R7 | game-levels defines every encounter and puzzle as a state machine of initial state, information, approaches, pressures, escalation, success, partial progress, failure, recovery, reset and exit, and places content to create decisions rather than fill space. | [Build encounters and puzzles as state machines](../../skills/games/game-levels/SKILL.md#build-encounters-and-puzzles-as-state-machines) | Not yet measured |
| R8 | game-levels teaches, practices and tests a concept by observing what players perceive rather than following a fixed three-room formula, keeps failures attributable, and places checkpoints so players do not repeat mastered low-risk work before retrying. | [Build encounters and puzzles as state machines](../../skills/games/game-levels/SKILL.md#build-encounters-and-puzzles-as-state-machines) | Not yet measured |
| R9 | game-levels validates with designer walkthroughs, automated traversals and representative playtests, treats a heatmap or completion rate as a location rather than a cause, and retests after art, lighting, audio, effects, collision, optimization and narrative dressing. | [Validate before decoration and at final fidelity](../../skills/games/game-levels/SKILL.md#validate-before-decoration-and-at-final-fidelity) | Not yet measured |
| R10 | game-levels loads for planning, blocking out, critiquing or iterating levels, routes, encounters, puzzles, checkpoints and wayfinding, and stays out of procedural-generation algorithms, asset production, world lore alone and gameplay rules with no spatial delivery. | [SKILL.md description](../../skills/games/game-levels/SKILL.md) | Not yet measured |

## Protected requirements

game-levels protects three requirements: an accessibility rule and two traps the skill teaches.

- **R4, no route on one cue.** SKILL.md's section
  [Map intent before geometry](../../skills/games/game-levels/SKILL.md#map-intent-before-geometry) states the rule without a
  separate reason: a critical route should not depend on one fragile cue or on color alone, which
  makes R4 an accessibility rule that AGENTS.md says no change may cut.[^cut]
- **R3, unmeasured numbers labeled.** SKILL.md's section
  [Establish the spatial contract](../../skills/games/game-levels/SKILL.md#establish-the-spatial-contract) gives the reason: false precision
  makes an arbitrary layout look validated.
- **R9, a retest at final fidelity.** SKILL.md's section
  [Validate before decoration and at final fidelity](../../skills/games/game-levels/SKILL.md#validate-before-decoration-and-at-final-fidelity)
  gives the reason: final presentation can
  hide affordances, change scale, block sightlines, or alter performance and timing.

## Benchmark history

game-levels's results are listed in [Benchmark history](../reports/benchmarks.md#game-levels); no benchmark has
been recorded for game-levels.[^no-result]

## Known gaps

game-levels has no benchmark cases, so every requirement, R1 to R10, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-levels/SKILL.md) loads the skill for a
    game's levels, maps, routes, encounters, puzzles, checkpoints, wayfinding, gating and spatial
    pacing, supplies a metrics-first workflow validated before art polish, and declines
    procedural-generation algorithms, asset production, world lore alone and gameplay rules with no
    spatial delivery.
[^opening]: [SKILL.md, opening](../../skills/games/game-levels/SKILL.md#design-game-levels) makes space
    deliver the game's intended decisions and rhythm.
[^contract]: [SKILL.md, Establish the spatial contract](../../skills/games/game-levels/SKILL.md#establish-the-spatial-contract)
    starts from the audience, pillars, verbs, camera, controls, movement model and progression the
    game already defines.
[^worldgen]: [game-world-generation's SKILL.md](../../skills/games/game-world-generation/SKILL.md)
    loads for procedural generation of terrain, regions, districts and settlements, and declines
    authored level design.
[^design]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) loads for a game's
    experience, rules, mechanics, loops and challenge, and declines level layout alone.
[^cameras]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md)
    loads for a game's camera, viewpoint and movement controls.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for sprites, tiles,
    props and modular environment kits.
[^models]: [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) loads for 3D models
    and their reusable parts.
[^px]: [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md) loads
    for onboarding, tutorials, HUD and feedback, and declines level geometry.
[^cut]: [AGENTS.md, Before you work](../../AGENTS.md#before-you-work) says never to cut a safety
    rule, a data-loss guard, a security or accessibility rule, or a trap a skill teaches.
[^no-cases]: [`bench/`](../../bench/) holds no `game-levels` folder, so game-levels has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-levels as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-levels` folder.
