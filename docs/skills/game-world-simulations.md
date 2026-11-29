---
title: game-world-simulations
subtitle: world simulations with one home per fact, fidelity chosen from consequences, phase and cadence contracts, local invalidation and causal traces
intent: |
  game-world-simulations exists so that a systemic game world reproduces its causes, rebuilds its
  derived state exactly, and shows presentation only facts the simulation has committed.
---

**`game-world-simulations`** is the catalog's skill for engine-agnostic world simulations in a city
builder, colony sim, management game, factory game, ecosystem or other systemic world.[^description]
When a truck's arrival animation increments inventory while a logistics system also transfers it, one
stock has two owners and the world stops reproducing its causes.[^decomposition] game-world-simulations
models a world as authoritative semantic state plus explicit transformations, so causes are
reproducible, derived state is rebuildable and presentation observes committed facts.[^opening] Its
authority, phase, cadence, fidelity and invalidation contracts work inside the simulation tick, with
proof that incremental results equal a full recomputation.[^description] What a management game should simulate sits with
[game-management-sims](game-management-sims.md), and the host loop and replay harness with
[game-runtimes](game-runtimes.md).[^description][^management][^runtimes]

## Scope

game-world-simulations covers semantic state layers, fields, networks, stocks, agents, simulation
fidelity, system cadences, deterministic phase order, local invalidation, snapshots, causal traces and
full-versus-incremental correctness.[^description] The work ends in a delivered set:
the semantic layer inventory, authority map, dependency graph, phase and cadence table, fidelity
policy, reproducibility envelope, invalidation footprints, snapshot and explanation schemas,
invariants, reference-versus-incremental evidence and unresolved limits.[^prove]

## Neighboring work

game-world-simulations owns what happens inside the tick and leaves the work below to its
owners.[^description]

| Work | Owner |
|---|---|
| Deciding what a management game should simulate and let the player control | [game-management-sims](game-management-sims.md)[^management] |
| Tile storage, autotiling, placement and map edits | [game-tile-worlds](game-tile-worlds.md)[^tiles] |
| The host runtime loop, fixed steps, input commands and the replay harness | [game-runtimes](game-runtimes.md)[^runtimes] |
| Pathfinding and agent movement | [game-pathfinding](game-pathfinding.md)[^pathfinding] |
| Road vehicles, lanes, junctions and congestion | [game-traffic](game-traffic.md)[^traffic] |
| How agents decide what to do | [game-agent-behavior](game-agent-behavior.md)[^behavior] |
| Rendering the world | [game-2d-rendering](game-2d-rendering.md)[^rendering] |
| Benchmark method and proving a performance budget | [engineering-performance](engineering-performance.md)[^performance] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-world-simulations records the simulation contract before choosing containers: the player-visible questions, omitted fidelity, entities and identities, every state layer as primary or derived, the dependency graph, phase order, cadence, randomness and reproducibility envelope, and maximum workloads. | [Establish the simulation contract](../../skills/games/game-world-simulations/SKILL.md#establish-the-simulation-contract) | Not yet measured |
| R2 | game-world-simulations stores each fact in one authoritative home, with units, capacity and legal ranges declared there, and makes every sprite, cache, total and animation state derived. | [Separate world concerns without disconnecting them](../../skills/games/game-world-simulations/SKILL.md#separate-world-concerns-without-disconnecting-them) | Not yet measured |
| R3 | game-world-simulations draws the causal dependency graph before coding, rejects cycles that rely on accidental system order, and resolves intended feedback with a previous and current buffer, a staged solver or an explicit iteration policy. | [Separate world concerns without disconnecting them](../../skills/games/game-world-simulations/SKILL.md#separate-world-concerns-without-disconnecting-them) | Not yet measured |
| R4 | game-world-simulations chooses aggregate, agent or hybrid fidelity per concern from observable consequences, never ties fidelity to camera visibility, and keeps conserved totals, identities and commitments through promotion and demotion. | [Choose fidelity from observable consequences](../../skills/games/game-world-simulations/SKILL.md#choose-fidelity-from-observable-consequences) | Not yet measured |
| R5 | game-world-simulations gives every system a phase contract that reads committed state, writes next-state or result buffers, installs changes at a named boundary, and queues structural changes for a structural commit. | [Schedule world systems explicitly](../../skills/games/game-world-simulations/SKILL.md#schedule-world-systems-explicitly) | Not yet measured |
| R6 | game-world-simulations draws randomness from stable semantic streams or keyed decisions, fixes iteration and tie rules, and installs parallel results in canonical order rather than arrival order. | [Schedule world systems explicitly](../../skills/games/game-world-simulations/SKILL.md#schedule-world-systems-explicitly) | Not yet measured |
| R7 | game-world-simulations declares each cadence as semantics, whether a slower system samples, accumulates, integrates or consumes queued changes, with its first-fire phase and overload behavior, and never infers elapsed time from callback frequency. | [Schedule world systems explicitly](../../skills/games/game-world-simulations/SKILL.md#schedule-world-systems-explicitly) | Not yet measured |
| R8 | game-world-simulations expands one change set through registered dependency footprints, publishes only a complete derived generation, and keeps a full recomputation as the correctness oracle for every incremental path. | [Make derived work local and auditable](../../skills/games/game-world-simulations/SKILL.md#make-derived-work-local-and-auditable) | Not yet measured |
| R9 | game-world-simulations publishes coherent snapshots at a committed boundary, with stable identity and explicit unknown or stale status and no engine objects, and keeps bounded causal traces with stable reason codes. | [Expose meaning without leaking ownership](../../skills/games/game-world-simulations/SKILL.md#expose-meaning-without-leaking-ownership) | Not yet measured |
| R10 | game-world-simulations proves the model with cross-boundary fixtures: invariants at every commit, replays varying render rate and worker count, incremental against full recomputation, reversed traversal, repeated promotion and demotion, followed agents and save and reload at phase boundaries. | [Prove the model before scaling it](../../skills/games/game-world-simulations/SKILL.md#prove-the-model-before-scaling-it) | Not yet measured |
| R11 | game-world-simulations loads for world-simulation state, fidelity, cadence, phase order, invalidation, snapshots and traces, and stays out of what a management game should simulate, tile storage, the host runtime loop, pathfinding, rendering, engine APIs and profiling alone. | [SKILL.md description](../../skills/games/game-world-simulations/SKILL.md) | Not yet measured |

## Protected requirements

game-world-simulations protects three requirements, each a trap the skill teaches.

- **R4, fidelity never tied to the camera.** SKILL.md's section
  [Choose fidelity from observable consequences](../../skills/games/game-world-simulations/SKILL.md#choose-fidelity-from-observable-consequences)
  gives the reason: moving the camera
  must not create money, erase people, reroll outcomes or change a reachable result.
- **R6, results in canonical order.** SKILL.md's section
  [Schedule world systems explicitly](../../skills/games/game-world-simulations/SKILL.md#schedule-world-systems-explicitly) gives the
  reason: a mutex can prevent a
  data race without making arrival order reproducible.
- **R2, one authoritative home per fact.** The paired example in SKILL.md's section
  [Separate world concerns without disconnecting them](../../skills/games/game-world-simulations/SKILL.md#separate-world-concerns-without-disconnecting-them)
  gives the reason:
  a truck's arrival animation that increments inventory while a logistics system also transfers it
  makes two owners of one stock.

## Benchmark history

game-world-simulations' results are listed in
[Benchmark history](../reports/benchmarks.md#game-world-simulations); no benchmark has been recorded
for game-world-simulations.[^no-result]

## Known gaps

game-world-simulations has no benchmark cases, so every requirement, R1 to R11, is Not yet
measured.[^no-cases] No case tests the boundaries with game-runtimes and game-tile-worlds, whose
descriptions also name ordering, determinism and incremental updates.[^runtimes][^tiles][^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-world-simulations/SKILL.md) loads the
    skill for engine-agnostic world simulations, from state layers to full-versus-incremental
    correctness, and declines what a management game should simulate, tile storage and map edits, the
    host runtime loop or replay harness, pathfinding, rendering, engine APIs and profiling alone.
[^opening]: [SKILL.md, opening](../../skills/games/game-world-simulations/SKILL.md#engineer-world-simulations)
    models a world as authoritative semantic state plus explicit transformations, with presentation an
    observer of committed facts.
[^prove]: [SKILL.md, Prove the model before scaling it](../../skills/games/game-world-simulations/SKILL.md#prove-the-model-before-scaling-it)
    closes with the list of deliverables, from the semantic layer inventory to unresolved limits.
[^management]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) loads
    for what a management game should simulate, and declines simulation implementation and runtime
    scheduling.
[^tiles]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) loads for tile
    maps, placement, occupancy, map-edit commands and incremental tile-world updates.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for the
    technical loop, fixed-step simulation, input commands, update ordering, deterministic replays and
    save boundaries, and declines the phase order and cadence inside a world simulation's tick.
[^pathfinding]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) loads for
    pathfinding and agent movement.
[^traffic]: [game-traffic's SKILL.md](../../skills/games/game-traffic/SKILL.md) loads for road traffic
    in a city builder or transport game.
[^behavior]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) loads
    for how colonists, citizens, workers and other agents decide what to do.
[^rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) loads for a
    2D renderer that keeps pixels faithful to authoritative state.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for benchmarking, performance budgets and proving an optimization.
[^decomposition]: [SKILL.md, Separate world concerns without disconnecting them](../../skills/games/game-world-simulations/SKILL.md#separate-world-concerns-without-disconnecting-them)
    gives as its bad example a truck arrival animation that increments inventory while a logistics
    system also transfers it.
[^no-cases]: [`bench/`](../../bench/) holds no `game-world-simulations` folder, so
    game-world-simulations has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-world-simulations as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-world-simulations` folder.
