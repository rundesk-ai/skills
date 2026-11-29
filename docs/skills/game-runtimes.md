---
title: game-runtimes
subtitle: the runtime contract, fixed-step simulation with interpolation, bounded catch-up, pause clocks, tick commands, structural commits, stable handles, events, replay envelopes and save boundaries
intent: |
  game-runtimes exists so that a game keeps one authoritative simulation that plays the same at any
  frame rate, replays within a declared envelope, saves without corruption, and lets rendering observe
  the world rather than change it.
---

**`game-runtimes`** is the catalog's skill for engine-agnostic gameplay runtime architecture: the
technical game loop, fixed-step simulation, input commands, update order, entity identity, events,
deterministic replays and save boundaries.[^description] A loop whose catch-up is unbounded can
spiral, late simulation asking for ever more simulation, and a reused entity slot without a generation
lets an old reference silently target a different entity.[^spiral][^identity] game-runtimes keeps one
authoritative simulation, makes phase order explicit, and lets rendering observe the world rather than
silently change it.[^opening] Its timing and state-flow contracts keep the simulation reproducible and
its presentation responsive.[^description] The player's own loop of decisions and
rewards sits with [game-design](game-design.md), and the order of systems inside a world simulation's
tick with [game-world-simulations](game-world-simulations.md).[^description][^design][^simulations]

## Scope

game-runtimes covers designing, implementing, reviewing and debugging the technical loop, fixed-step
simulation, input commands, update ordering, entity identity and mutation, gameplay events,
deterministic replays and save boundaries, independent of any engine.[^description] Its ownership ends at
the intended timing and state contract: reproduction, causal isolation and fix proof of an
unexplained failure go to a debugging workflow.[^contract] The detailed contracts for clocks,
pause, commands, commits, identity, events, replay and saves live in one reference,
runtime-contracts.md.[^reference]

## Neighboring work

game-runtimes owns the loop and the flow of authoritative state, and leaves the work below to its
owners.[^description]

| Work | Owner |
|---|---|
| The player's core loop of decisions, actions, feedback and progression | [game-design](game-design.md)[^design] |
| The phase order, cadence and invalidation of systems inside a world simulation's tick | [game-world-simulations](game-world-simulations.md), which leaves the host runtime loop and replay harness to game-runtimes[^simulations] |
| General C++ ownership and lifetime | [using-cpp](using-cpp.md)[^cpp] |
| Profiling and proving a frame budget | [engineering-performance](engineering-performance.md)[^performance] |
| Automated-test methodology | [testing-code](testing-code.md)[^testing] |
| Reproducing and isolating an unexplained failure | [debugging-code](debugging-code.md)[^debugging] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-runtimes records the runtime contract before choosing a loop: play modes, the host that owns the loop, every clock with its pause and time-scale policy, the systems that run in strict order, replay or networking needs, and target platforms and lifecycle. | [Establish the runtime contract](../../skills/games/game-runtimes/SKILL.md#establish-the-runtime-contract) | Not yet measured |
| R2 | game-runtimes runs continuous, timestep-sensitive simulation in fixed ticks with a constant dt and renders between the previous and current states, never passing the accumulator's remainder back as an odd-sized step. | [Drive one authoritative simulation](../../skills/games/game-runtimes/SKILL.md#drive-one-authoritative-simulation), [runtime-contracts.md, Clocks and loop ownership](../../skills/games/game-runtimes/references/runtime-contracts.md#clocks-and-loop-ownership) | Not yet measured |
| R3 | game-runtimes caps the wall time admitted after a stall and the ticks run per presentation frame, and documents the overload behavior. | [Drive one authoritative simulation](../../skills/games/game-runtimes/SKILL.md#drive-one-authoritative-simulation), [runtime-contracts.md, Clocks and loop ownership](../../skills/games/game-runtimes/references/runtime-contracts.md#clocks-and-loop-ownership) | Not yet measured |
| R4 | game-runtimes declares each subsystem's clock, and never implements pause by sending an enormous dt on resume or by stopping host event processing. | [runtime-contracts.md, Pause, slow motion, and timers](../../skills/games/game-runtimes/references/runtime-contracts.md#pause-slow-motion-and-timers) | Not yet measured |
| R5 | game-runtimes maps devices to semantic actions at the adapter boundary and feeds the simulation tick-stamped commands; device callbacks never mutate gameplay, and a buffered action is consumed at most once. | [Define authoritative data flow](../../skills/games/game-runtimes/SKILL.md#define-authoritative-data-flow), [runtime-contracts.md, Input command contract](../../skills/games/game-runtimes/references/runtime-contracts.md#input-command-contract) | Not yet measured |
| R6 | game-runtimes collects spawns, destroys and other structural changes during a phase and applies them at an explicit commit in a defined order. | [Define authoritative data flow](../../skills/games/game-runtimes/SKILL.md#define-authoritative-data-flow), [runtime-contracts.md, Ordered updates and structural commits](../../skills/games/game-runtimes/references/runtime-contracts.md#ordered-updates-and-structural-commits) | Not yet measured |
| R7 | game-runtimes gives every reusable slot a generation checked at resolution, and keeps domain IDs apart from engine, physics, audio and renderer handles. | [runtime-contracts.md, Identity and events](../../skills/games/game-runtimes/references/runtime-contracts.md#identity-and-events) | Not yet measured |
| R8 | game-runtimes specifies each event's producer phase, ordering and overflow, and never lets a presentation consumer synchronously re-enter authoritative simulation. | [Define authoritative data flow](../../skills/games/game-runtimes/SKILL.md#define-authoritative-data-flow), [runtime-contracts.md, Identity and events](../../skills/games/game-runtimes/references/runtime-contracts.md#identity-and-events) | Not yet measured |
| R9 | game-runtimes declares the replay envelope before building replay, captures every input that affects authority, hashes in canonical order, and stops at the first mismatch with its tick and subsystem. | [Make reproducibility and persistence bounded claims](../../skills/games/game-runtimes/SKILL.md#make-reproducibility-and-persistence-bounded-claims), [runtime-contracts.md, Deterministic replay](../../skills/games/game-runtimes/references/runtime-contracts.md#deterministic-replay) | Not yet measured |
| R10 | game-runtimes snapshots a save after structural commit with schema and content versions and stable IDs, writes it to a temporary sibling before atomic replacement where the platform supports it, and tests interrupted writes. | [runtime-contracts.md, Save boundary](../../skills/games/game-runtimes/references/runtime-contracts.md#save-boundary) | Not yet measured |
| R11 | game-runtimes proves the architecture with engine-free simulation cases for frame-rate variation, long-frame overload, pause and resume, command replay, stale identities, structural changes during update and save round trips, plus the real engine adapter. | [Make reproducibility and persistence bounded claims](../../skills/games/game-runtimes/SKILL.md#make-reproducibility-and-persistence-bounded-claims) | Not yet measured |
| R12 | game-runtimes loads for loops, fixed steps, commands, update order, identity, events, replays and saves, and stays out of player-loop design, a world simulation's system order, general C++ ownership, profiling and test methodology alone. | [SKILL.md description](../../skills/games/game-runtimes/SKILL.md) | Not yet measured |

## Protected requirements

game-runtimes protects three requirements: a data-loss guard and two traps the skill teaches.

- **R10, saves that survive an interrupted write.** runtime-contracts.md's section
  [Save boundary](../../skills/games/game-runtimes/references/runtime-contracts.md#save-boundary) gives the reason: a plain rename
  is not atomic or durable on every platform, so the save goes to a temporary sibling and the previous
  known-good save is kept when product risk warrants it.
- **R3, bounded catch-up.** SKILL.md's section
  [Drive one authoritative simulation](../../skills/games/game-runtimes/SKILL.md#drive-one-authoritative-simulation) gives the
  reason: unbounded catch-up can create a spiral
  in which late simulation asks for ever more simulation.
- **R7, generation-checked handles.** runtime-contracts.md's section
  [Identity and events](../../skills/games/game-runtimes/references/runtime-contracts.md#identity-and-events) gives the reason: without a generation, an
  old reference can silently target a different entity in a reused slot.

## Benchmark history

game-runtimes' results are listed in [Benchmark history](../reports/benchmarks.md#game-runtimes); no
benchmark has been recorded for game-runtimes.[^no-result]

## Known gaps

game-runtimes has no benchmark cases, so every requirement, R1 to R12, is Not yet
measured.[^no-cases] No case tests the boundary between game-runtimes and game-world-simulations, whose
descriptions both name ordering and determinism.[^simulations][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-runtimes/SKILL.md) loads the skill for
    engine-agnostic runtime architecture, from game loops to save boundaries, and declines player-loop
    design, a world simulation's phase order and cadence, general C++ ownership, profiling and
    test methodology alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-runtimes/SKILL.md#engineer-gameplay-runtimes)
    keeps one authoritative simulation, makes phase order explicit, and lets rendering observe rather
    than change the world.
[^contract]: [SKILL.md, Establish the runtime contract](../../skills/games/game-runtimes/SKILL.md#establish-the-runtime-contract)
    owns the intended timing and state contract, and hands reproduction, causal isolation and fix
    proof to a debugging workflow.
[^reference]: [SKILL.md, Drive one authoritative simulation](../../skills/games/game-runtimes/SKILL.md#drive-one-authoritative-simulation)
    says the detailed contracts live only in runtime-contracts.md.
[^design]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) loads for a game's rules,
    mechanics and core and nested player loops, and declines the technical frame and update loop.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for phase order, cadence and deterministic order inside a world simulation's tick, and
    declines the host runtime loop and replay harness.
[^cpp]: [using-cpp's SKILL.md](../../skills/stacks/using-cpp/SKILL.md) loads for C++ ownership,
    lifetime, undefined behavior and builds.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, benchmarks, performance budgets and proving an optimization.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, repairing and assessing automated tests.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads for
    a crash, hang or wrong result whose cause is not yet proved.
[^spiral]: [SKILL.md, Drive one authoritative simulation](../../skills/games/game-runtimes/SKILL.md#drive-one-authoritative-simulation)
    bounds catch-up, because unbounded catch-up can create a spiral in which late simulation asks for
    ever more simulation.
[^identity]: [runtime-contracts.md, Identity and events](../../skills/games/game-runtimes/references/runtime-contracts.md#identity-and-events)
    gives a reusable slot a generation so an old reference cannot silently target a different entity.
[^no-cases]: [`bench/`](../../bench/) holds no `game-runtimes` folder, so game-runtimes has no
    benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-runtimes as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-runtimes` folder.
