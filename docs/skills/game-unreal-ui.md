---
title: game-unreal-ui
subtitle: Unreal HUDs and menus, the smallest UI stack, the C++ and Widget Blueprint seam, reversible input transitions, accessible presentation and UI proof
intent: |
  game-unreal-ui exists so that an Unreal game's HUDs and menus show the game's state without owning
  it, route every player action through the boundary that owns it, and stay usable on every supported
  device, culture and ability.
---

**`game-unreal-ui`** is the catalog's skill for player-facing UI in Unreal Engine: HUDs, overlays,
menus, UMG and runtime Slate widgets, CommonUI, UI input and focus, scaling, accessibility and interface
performance.[^description] A screen built without its failure states can leave the player in UI Only
input with no focusable control or escape action.[^failure] game-unreal-ui makes application and game state legible without letting
widgets own it: UI reads a bounded snapshot or view model and emits semantic actions through the
boundary that owns each behavior.[^opening] What a HUD should show, independent of Unreal, sits with
[game-player-experience](game-player-experience.md), and web interfaces with
[designing-ui-ux](designing-ui-ux.md).[^description][^experience][^web]

## Scope

game-unreal-ui covers implementing, reviewing, debugging and testing player-facing Unreal HUDs,
overlays, menus, UMG or runtime Slate widgets, CommonUI, UI input and focus, responsive scaling,
accessibility and interface performance.[^description] Its version-aware workflow routes state to the view and semantic actions back to their owners, checked against
Epic's UE 5.8 documentation and the engine version the host repository declares.[^description][^sources]

## Neighboring work

game-unreal-ui builds the player's interface in Unreal and leaves deciding its content, editor tools
and the rules it displays to the owners below.[^description]

| Work | Owner |
|---|---|
| Deciding what a HUD or menu should show and how prominently, independent of Unreal | [game-player-experience](game-player-experience.md)[^experience] |
| Unreal C++, modules, plugins, editor tooling and Automation outside the player's UI | [using-unreal-engine](using-unreal-engine.md)[^unreal] |
| The simulation rules the UI displays | [game-world-simulations](game-world-simulations.md)[^simulations] |
| Web pages, dashboards and application UI | [designing-ui-ux](designing-ui-ux.md)[^web] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-unreal-ui records the interface contract before building widgets: view data, UI states, actions and their owning boundary, loading, empty, error and disabled states, devices, resolutions, localization, accessibility, focus, Back and Escape, modal behavior and local-player ownership. | [Define the interface contract](../../skills/games/game-unreal-ui/SKILL.md#define-the-interface-contract) | Not yet measured |
| R2 | game-unreal-ui adds no UMG, CommonUI, MVVM, Slate Insights or other plugin or module dependency without the host repository's approval and module update. | [Define the interface contract](../../skills/games/game-unreal-ui/SKILL.md#define-the-interface-contract) | Not yet measured |
| R3 | game-unreal-ui chooses the smallest stack: UMG first, Slate only when UMG cannot meet a named need, CommonUI only for proven complex layered or cross-platform navigation, and UMG MVVM never by default. | [Choose the smallest Unreal UI stack](../../skills/games/game-unreal-ui/SKILL.md#choose-the-smallest-unreal-ui-stack), [commonui.md, Decide whether CommonUI earns its cost](../../skills/games/game-unreal-ui/references/commonui.md#decide-whether-commonui-earns-its-cost) | Not yet measured |
| R4 | game-unreal-ui keeps widgets from querying or changing authoritative state: widgets read a snapshot or view model, emit semantic actions to the owning boundary, and show a rejection with a stable reason and recovery. | [Hold the C++ and Widget Blueprint seam](../../skills/games/game-unreal-ui/SKILL.md#hold-the-c-and-widget-blueprint-seam), [hud-system-design.md, Make data flow one-way and observable](../../skills/games/game-unreal-ui/references/hud-system-design.md#make-data-flow-one-way-and-observable) | Not yet measured |
| R5 | game-unreal-ui uses `NativeOnInitialized` for one-time setup and treats `NativeConstruct` and `NativeDestruct` as repeatable, so subscriptions, timers, animations and cleanup are idempotent. | [Hold the C++ and Widget Blueprint seam](../../skills/games/game-unreal-ui/SKILL.md#hold-the-c-and-widget-blueprint-seam), [architecture-and-lifecycle.md, Match work to the widget lifecycle](../../skills/games/game-unreal-ui/references/architecture-and-lifecycle.md#match-work-to-the-widget-lifecycle) | Not yet measured |
| R6 | game-unreal-ui creates player-facing screens with an explicit owning LocalPlayer or PlayerController, under one player-owned root and layer manager, with `AddToPlayerScreen` where split-screen is possible. | [Hold the C++ and Widget Blueprint seam](../../skills/games/game-unreal-ui/SKILL.md#hold-the-c-and-widget-blueprint-seam), [architecture-and-lifecycle.md, Own each screen explicitly](../../skills/games/game-unreal-ui/references/architecture-and-lifecycle.md#own-each-screen-explicitly) | Not yet measured |
| R7 | game-unreal-ui updates widgets from committed changes, coalesced to one UI update per simulation tick, avoids widget Tick, raw property bindings and polling, and adds invalidation or a Retainer Panel only after measuring. | [Update from events, not every frame](../../skills/games/game-unreal-ui/SKILL.md#update-from-events-not-every-frame), [performance-and-testing.md, Remove recurring work before caching it](../../skills/games/game-unreal-ui/references/performance-and-testing.md#remove-recurring-work-before-caching-it) | Not yet measured |
| R8 | game-unreal-ui applies input mode, cursor, capture, movement and look suppression, mapping contexts, focus and pause as one reversible transition, and closing a screen restores the prior valid state even after rejection, travel or teardown. | [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient), [layout-input-and-accessibility.md, Treat screen entry and exit as input transactions](../../skills/games/game-unreal-ui/references/layout-input-and-accessibility.md#treat-screen-entry-and-exit-as-input-transactions), [hud-system-design.md, Make failure states first-class](../../skills/games/game-unreal-ui/references/hud-system-design.md#make-failure-states-first-class) | Not yet measured |
| R9 | game-unreal-ui puts player-facing text in `FText` with culture-aware formatting and no concatenated fragments, and tests long and localized text, DPI, safe zones, aspect ratios and UI scale. | [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient), [layout-input-and-accessibility.md, Make text localizable and robust](../../skills/games/game-unreal-ui/references/layout-input-and-accessibility.md#make-text-localizable-and-robust) | Not yet measured |
| R10 | game-unreal-ui never carries critical meaning by color, hover, sound or animation alone, keeps focus visible and navigation complete without a mouse, and names every menu item, tab, label and column header so it reads alone. | [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient), [layout-input-and-accessibility.md, Preserve meaning across abilities and preferences](../../skills/games/game-unreal-ui/references/layout-input-and-accessibility.md#preserve-meaning-across-abilities-and-preferences) | Not yet measured |
| R11 | game-unreal-ui proves state-to-view and action-to-result routing without pixels, confirms that test discovery is non-zero, and compares screenshots through the UI-specific rendered path, never `TakeAutomationScreenshot` or NullRHI. | [Prove behavior and hand off visuals](../../skills/games/game-unreal-ui/SKILL.md#prove-behavior-and-hand-off-visuals), [performance-and-testing.md, Test in layers](../../skills/games/game-unreal-ui/references/performance-and-testing.md#test-in-layers) | Not yet measured |
| R12 | game-unreal-ui loads for Unreal HUDs, menus, widgets, CommonUI, UI input, scaling, accessibility and UI performance, and stays out of deciding what a HUD shows independent of Unreal, editor-only tooling, simulation rules and web UI. | [SKILL.md description](../../skills/games/game-unreal-ui/SKILL.md) | Not yet measured |
| R13 | game-unreal-ui honors the interface's reduced-motion policy in animation, implements useful screen-reader labels where the platform supports them, and still tests focus, text scale, contrast and redundant cues. | [Update from events, not every frame](../../skills/games/game-unreal-ui/SKILL.md#update-from-events-not-every-frame), [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient) | Not yet measured |

## Protected requirements

game-unreal-ui protects five requirements: two accessibility rules, a guard on the host project's
dependencies, and two traps the skill teaches.

- **R10, meaning that survives every ability.** SKILL.md's section
  [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient) states the
  accessibility rule without a separate reason: critical meaning cannot rely on color, hover, sound or animation alone, and navigation stays
  complete without a mouse.
- **R13, reduced motion and screen-reader labels.** SKILL.md's sections
  [Update from events, not every frame](../../skills/games/game-unreal-ui/SKILL.md#update-from-events-not-every-frame) and
  [Make input and presentation resilient](../../skills/games/game-unreal-ui/SKILL.md#make-input-and-presentation-resilient) state the
  accessibility rule without a separate reason: animation honors the interface's reduced-motion policy,
  and useful screen-reader labels are implemented where supported.
- **R2, no dependency without approval.** SKILL.md's section
  [Define the interface contract](../../skills/games/game-unreal-ui/SKILL.md#define-the-interface-contract) states the rule without a
  separate reason: no UMG, CommonUI, MVVM, Slate Insights or other plugin or module dependency is
  added without the host repository's approval and module update.
- **R8, reversible input transitions.** hud-system-design.md's section
  [Make failure states first-class](../../skills/games/game-unreal-ui/references/hud-system-design.md#make-failure-states-first-class)
  states the rule without a separate reason: every failure has a stable recovery, and the player is never left in UI Only input with no focusable
  control or escape action.
- **R11, screenshots through the UI path.** SKILL.md's section
  [Prove behavior and hand off visuals](../../skills/games/game-unreal-ui/SKILL.md#prove-behavior-and-hand-off-visuals) gives the
  reason: the ordinary
  `TakeAutomationScreenshot` path excludes UI, and NullRHI cannot prove pixels, clipping, contrast,
  animation or focus visibility.

## Benchmark history

game-unreal-ui's results are listed in [Benchmark history](../reports/benchmarks.md#game-unreal-ui); no
benchmark has been recorded for game-unreal-ui.[^no-result]

## Known gaps

game-unreal-ui has no benchmark cases, so every requirement, R1 to R13, is Not yet
measured.[^no-cases] No case tests the boundary with using-unreal-engine, whose description also names
Blueprint APIs, editor tooling and Automation tests.[^unreal][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-unreal-ui/SKILL.md) loads the skill for
    player-facing Unreal HUDs, menus, widgets, CommonUI, UI input and focus, scaling, accessibility and
    UI performance, and declines deciding what a HUD should show independent of Unreal, editor-only
    tooling, simulation rules and web UI.
[^opening]: [SKILL.md, opening](../../skills/games/game-unreal-ui/SKILL.md#build-game-ui-in-unreal)
    has UI read a bounded snapshot or view model and emit semantic actions to the boundary that owns
    each behavior.
[^sources]: [sources.md](../../skills/games/game-unreal-ui/references/sources.md#unreal-game-ui-source-map)
    maps each version-sensitive rule to Epic's UE 5.8 documentation, and [SKILL.md, Prove behavior and
    hand off visuals](../../skills/games/game-unreal-ui/SKILL.md#prove-behavior-and-hand-off-visuals)
    has those claims confirmed against the host's declared engine version.
[^experience]: [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md)
    loads for a game's HUD, feedback, menus during play, readability and accessibility, independent of
    any engine.
[^unreal]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) loads for
    Unreal C++, modules and plugins, Blueprint APIs, editor tooling and Automation tests.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for the state, rules and phases of a world simulation.
[^web]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for web UI and
    UX: pages, applications, dashboards and forms.
[^failure]: [hud-system-design.md, Make failure states first-class](../../skills/games/game-unreal-ui/references/hud-system-design.md#make-failure-states-first-class)
    designs failure states before the happy path and never leaves the player in UI Only input with no
    focusable control or escape action.
[^no-cases]: [`bench/`](../../bench/) holds no `game-unreal-ui` folder, so game-unreal-ui has no
    benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-unreal-ui as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-unreal-ui` folder.
