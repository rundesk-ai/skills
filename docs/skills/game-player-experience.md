---
title: game-player-experience
subtitle: the information contract, onboarding, proportional feedback, task-focused HUD and menus, difficulty and assists, error recovery and accessibility testing with affected players
intent: |
  game-player-experience exists so that a player can perceive the game's state, what caused it, what
  it means and how to recover, without being overwhelmed, manipulated or shut out by a disability.
---

**`game-player-experience`** is the catalog's skill for how a game shows its state to the player:
onboarding, tutorials, the HUD, feedback and game feel, difficulty and assists, error recovery, menus
during play, readability and accessibility.[^description] Polish can clarify what happened, why it
mattered and what the player can do next, but it cannot rescue rules, controls or challenges that do
not support the promised experience.[^opening] game-player-experience makes state, cause, consequence
and recovery perceivable without overwhelming or manipulating the player.[^description] Camera and
control design sits with [game-cameras-and-controls](game-cameras-and-controls.md), and building a HUD
in Unreal with [game-unreal-ui](game-unreal-ui.md).[^description][^cameras][^unreal-ui]

## Scope

game-player-experience covers designing, implementing and reviewing a game's onboarding, tutorials,
HUD, feedback, game feel, difficulty and assist options, error recovery, menus during play, readability,
and sensory and cognitive accessibility.[^description] game-player-experience supplies a workflow,
backed by the evidence in its source map, that ends in a set of deliverables: the information
hierarchy, onboarding sequence, feedback map, HUD and menu state contract, difficulty and assist
matrix, accessibility settings, error and recovery paths, and validation evidence.[^description][^sources]

## Neighboring work

game-player-experience decides what the player perceives and leaves the space, the controls and the
build to the owners below.[^description]

| Work | Owner |
|---|---|
| The camera, viewpoint, aiming, movement controls, rebinding and motion-comfort options | [game-cameras-and-controls](game-cameras-and-controls.md)[^cameras] |
| Level geometry, routes, encounters and wayfinding in a space | [game-levels](game-levels.md)[^levels] |
| Creating sprites, tiles, models and other visual assets | [game-2d-art](game-2d-art.md) and [game-3d-models](game-3d-models.md)[^art] |
| The game's rules, challenge, fairness, progression and economy | [game-design](game-design.md), whose challenge and fairness border game-player-experience's difficulty work[^design] |
| Building the HUD, menus, focus and input routing in Unreal | [game-unreal-ui](game-unreal-ui.md), which declines deciding what a HUD shows independent of Unreal[^unreal-ui] |
| Web pages, dashboards and application UI | [designing-ui-ux](designing-ui-ux.md)[^web] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-player-experience records, for each representative player state, the goal, the information needed now, soon and on request, the action and its consequence, the signal channels, recovery behavior and accessibility options, and ranks information by decision urgency. | [Define the experience and information contract](../../skills/games/game-player-experience/SKILL.md#define-the-experience-and-information-contract) | Not yet measured |
| R2 | game-player-experience invents no precise timing, completion or comfort threshold, and states an initial hypothesis from local baseline or pilot evidence instead. | [Define the experience and information contract](../../skills/games/game-player-experience/SKILL.md#define-the-experience-and-information-contract) | Not yet measured |
| R3 | game-player-experience teaches the minimum prerequisite near the situation that needs it, lets the player attempt it with a low-cost retry, keeps instruction skippable and revisitable, and never measures tutorial success by completion alone. | [Teach through relevant action](../../skills/games/game-player-experience/SKILL.md#teach-through-relevant-action) | Not yet measured |
| R4 | game-player-experience builds functional feedback first and layers effects by event importance, and no animation marker or other presentation is the only owner of damage, inventory or other durable state. | [Make feedback causal and proportional](../../skills/games/game-player-experience/SKILL.md#make-feedback-causal-and-proportional) | Not yet measured |
| R5 | game-player-experience provides intensity controls or alternatives for shake, flashes, repeated motion, loud transients and haptics. | [Make feedback causal and proportional](../../skills/games/game-player-experience/SKILL.md#make-feedback-causal-and-proportional) | Not yet measured |
| R6 | game-player-experience gives every persistent HUD element an owner, update rule, priority and show condition, never carries critical state by color alone, and preserves focus, back and cancel, safe areas, text scaling and localization growth. | [Keep the HUD and menus task-focused](../../skills/games/game-player-experience/SKILL.md#keep-the-hud-and-menus-task-focused) | Not yet measured |
| R7 | game-player-experience explains unavailable actions and destructive consequences before commitment, and an error states what happened, what remains safe and a valid recovery, never blaming the player or silently discarding their work, and preserves progress and settings through interruption where the game's state model permits it. | [Keep the HUD and menus task-focused](../../skills/games/game-player-experience/SKILL.md#keep-the-hud-and-menus-task-focused) | Not yet measured |
| R8 | game-player-experience names what each challenge tests, removes accidental difficulty before tuning enemies, offers changeable assists aimed at the burden and explained without judgment, and never alters difficulty in secret. | [Separate intended difficulty from barriers](../../skills/games/game-player-experience/SKILL.md#separate-intended-difficulty-from-barriers) | Not yet measured |
| R9 | game-player-experience validates comprehension and access with human playtests that include players with relevant disabilities, observing behavior rather than only self-reported liking. | [Validate with affected players](../../skills/games/game-player-experience/SKILL.md#validate-with-affected-players) | Not yet measured |
| R10 | game-player-experience delivers the information hierarchy, onboarding sequence and hypotheses, feedback map, HUD and menu state contract, difficulty and assist matrix, accessibility settings, error and recovery paths, and validation evidence. | [Validate with affected players](../../skills/games/game-player-experience/SKILL.md#validate-with-affected-players) | Not yet measured |
| R11 | game-player-experience loads for onboarding, HUD, feedback, difficulty, error recovery and accessibility work, and stays out of camera and control design, level geometry, visual-asset creation and playtest methodology alone. | [SKILL.md description](../../skills/games/game-player-experience/SKILL.md) | Not yet measured |

## Protected requirements

game-player-experience protects four requirements: three accessibility rules and a guard against
losing the player's work.

- **R5, intensity controls for effects.** SKILL.md's section
  [Make feedback causal and proportional](../../skills/games/game-player-experience/SKILL.md#make-feedback-causal-and-proportional) gives
  the reason: excess layers can mask
  timing, obscure hazards, create fatigue or become an accessibility barrier.
- **R6, critical state never by color alone.** SKILL.md's section
  [Keep the HUD and menus task-focused](../../skills/games/game-player-experience/SKILL.md#keep-the-hud-and-menus-task-focused)
  states the accessibility rule without a separate reason: stable
  placement and redundant cues for critical state, with no dependence on color alone.
- **R7, errors that keep the player's work.** SKILL.md's section
  [Keep the HUD and menus task-focused](../../skills/games/game-player-experience/SKILL.md#keep-the-hud-and-menus-task-focused)
  states the rule without a separate reason: progress and settings survive interruption where the
  state model permits it, and an error states what remains safe and a valid recovery, rather than
  silently discarding the player's work.
- **R9, playtests with affected players.** SKILL.md's section
  [Validate with affected players](../../skills/games/game-player-experience/SKILL.md#validate-with-affected-players) gives the reason: a checklist or a
  nondisabled proxy cannot establish the experience of players with relevant disabilities.

## Benchmark history

game-player-experience's results are listed in
[Benchmark history](../reports/benchmarks.md#game-player-experience); no benchmark has been recorded
for game-player-experience.[^no-result]

## Known gaps

game-player-experience has no benchmark cases, so every requirement, R1 to R11, is Not yet
measured.[^no-cases] No case tests whether the description loads for a request about difficulty that
game-design's challenge and fairness also match.[^design][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-player-experience/SKILL.md) loads the
    skill for onboarding, tutorials, HUD, feedback, game feel, difficulty and assists, error recovery,
    menus during play, readability and accessibility, and declines camera and control design, level
    geometry, visual-asset creation and playtest methodology alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-player-experience/SKILL.md#design-player-experience)
    says polish clarifies what happened, why it mattered and what to do next, and cannot rescue rules,
    controls or challenges that fail the promised experience.
[^sources]: [sources.md](../../skills/games/game-player-experience/references/sources.md#sources) holds
    the research, usability studies and accessibility guidelines behind the workflow, with each
    source's limits.
[^cameras]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md)
    loads for a game's camera, viewpoint, aiming, movement controls, rebinding and motion-comfort
    options.
[^levels]: [game-levels' SKILL.md](../../skills/games/game-levels/SKILL.md) loads for levels, maps,
    routes, encounters, puzzles, checkpoints, wayfinding and spatial pacing.
[^art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production 2D game
    art, and [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) for 3D models and
    their reusable parts.
[^design]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) loads for a game's rules,
    mechanics, challenge, fairness, progression, rewards and economy, and declines playtest study
    execution.
[^unreal-ui]: [game-unreal-ui's SKILL.md](../../skills/games/game-unreal-ui/SKILL.md) loads for
    Unreal HUDs, menus, widgets, focus and UI accessibility, and declines deciding what a HUD should
    show independent of Unreal.
[^web]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for web UI and
    UX: pages, applications, dashboards and forms.
[^no-cases]: [`bench/`](../../bench/) holds no `game-player-experience` folder, so game-player-experience
    has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-player-experience as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-player-experience` folder.
