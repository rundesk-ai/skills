---
title: game-management-sims
subtitle: management promise, simulation detail budgeted by player value, binding constraints, indirect control, crises and inspectable causes
intent: |
  game-management-sims exists so that a management game's simulated world generates decisions players
  can understand and act on, rather than detail, busywork or failures nobody can trace.
---

**`game-management-sims`** is the catalog's skill for designing and critiquing a city-builder, colony
sim, factory game, tycoon game, settlement game or another systemic management game.[^description]
Depth in such a game comes from understandable relationships that create new tradeoffs, not from the
number of resources, citizens, recipes or background variables, so game-management-sims makes the
simulated world a decision generator and treats every claim about enjoyment as an audience-specific
hypothesis.[^opening] General game design belongs to [game-design](game-design.md), and building the
simulation to [game-world-simulations](game-world-simulations.md).[^design][^worldsim]

## Scope

game-management-sims covers what deserves simulation, binding-constraint and nested management loops,
indirect control, crises and recovery, agent-versus-aggregate representation, explainability, and
automation that removes busywork without removing decisions.[^description] Its workflow is
experience-led and ends in testable hypotheses.[^description]

## Neighboring work

game-management-sims decides what the player manages and why, and leaves building and running it to
the owners below.[^description][^budget]

| Work | Owner |
|---|---|
| General game design: experience contract, mechanics, loops, challenge and economy | [game-design](game-design.md)[^design] |
| Simulation implementation: state layers, fidelity, phase order and invalidation | [game-world-simulations](game-world-simulations.md), whose description declines what a management game should simulate[^worldsim] |
| Runtime scheduling: the game loop, fixed-step ticks and update ordering | [game-runtimes](game-runtimes.md)[^runtimes] |
| How individual agents decide and claim work | [game-agent-behavior](game-agent-behavior.md), whose description declines deciding what a management game lets the player control[^agents] |
| HUD, overlays and feedback design, and their implementation in an engine | [game-player-experience](game-player-experience.md) and [game-unreal-ui](game-unreal-ui.md)[^px][^ui] |
| Running a playtest | no skill in the catalog; [researching-customers](researching-customers.md) also declines playtests of a game build[^research] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-management-sims sets the management promise: the managed subject and what lies outside the player's authority, the role and verbs, experience hypotheses with supporting and contradicting behavior, the time horizons of recurring decisions, and non-goals. | [Set the management promise](../../skills/games/game-management-sims/SKILL.md#set-the-management-promise) | Not yet measured |
| R2 | game-management-sims writes for every proposed system the chain from player-visible state to the decision it changes, its consequence, readable evidence and the next decision, keeps the minimum representation that produces the promised decisions, and adds fidelity only where players perceive it, act on it and trace a consequence to it. | [Budget simulation detail by player value](../../skills/games/game-management-sims/SKILL.md#budget-simulation-detail-by-player-value) | Not yet measured |
| R3 | game-management-sims chooses agent, aggregate or hybrid representation as a player-design decision with its reason, and never promises a simulated individual the player sees only as a counter. | [Budget simulation detail by player value](../../skills/games/game-management-sims/SKILL.md#budget-simulation-detail-by-player-value) | Not yet measured |
| R4 | game-management-sims builds the recurring management loop around a changing binding constraint, with interventions that move pressure rather than erase it and no upgrade that dominates every state. | [Design coupled constraints, not isolated meters](../../skills/games/game-management-sims/SKILL.md#design-coupled-constraints-not-isolated-meters) | Not yet measured |
| R5 | game-management-sims connects operational, management and strategic horizons, so a recurring operational symptom exposes a management cause and repeated management pressure reveals a strategic choice. | [Connect nested management loops](../../skills/games/game-management-sims/SKILL.md#connect-nested-management-loops) | Not yet measured |
| R6 | game-management-sims defines for every command, policy, priority, zone, schedule or placement tool the eligible actors, selection rule, latency, visible execution and completion, refusal, interruption and recovery, explains why an order waits or fails, and gives a safe way to revise intent. | [Make indirect control trustworthy](../../skills/games/game-management-sims/SKILL.md#make-indirect-control-trustworthy) | Not yet measured |
| R7 | game-management-sims designs each crisis with precursor signals and a decision window, containment and recovery options, consequences that change later decisions, and a recovery path or clear terminal outcome, exposing the feedback path of any compounding loss. | [Turn crises into tests and transformations](../../skills/games/game-management-sims/SKILL.md#turn-crises-into-tests-and-transformations) | Not yet measured |
| R8 | game-management-sims gives every material outcome a world signal, current state, causal trace, and forecast with valid interventions, and never conceals information a decision needs and later punishes the player for lacking it. | [Make causes inspectable](../../skills/games/game-management-sims/SKILL.md#make-causes-inspectable) | Not yet measured |
| R9 | game-management-sims automates execution once a choice is routine, keeps a repeated action while context still changes its tradeoff, escalates exceptions, and preserves preview, cost, priority, pause, override and rollback where the action needs them. | [Automate solved execution, not judgment](../../skills/games/game-management-sims/SKILL.md#automate-solved-execution-not-judgment) | Not yet measured |
| R10 | game-management-sims whiteboxes complete causal loops before scaling simulation or art, tests whether intended players notice, explain, predict and recover, and learns why players acted through observation and neutral interviews rather than telemetry alone. | [Validate the experience hypotheses](../../skills/games/game-management-sims/SKILL.md#validate-the-experience-hypotheses)| Not yet measured |
| R11 | game-management-sims loads for designing or critiquing a systemic management game, and stays out of simulation implementation, runtime scheduling, UI implementation, general game design alone and playtest execution. | [SKILL.md description](../../skills/games/game-management-sims/SKILL.md) | Not yet measured |

## Protected requirements

game-management-sims protects two requirements, each a trap the skill teaches.

- **R7, no silent death spiral.** SKILL.md's section
  [Turn crises into tests and transformations](../../skills/games/game-management-sims/SKILL.md#turn-crises-into-tests-and-transformations)
  gives the reason: when loss compounds, the
  feedback path stays exposed and a meaningful intervention stays open until the designed point of no
  return, and even permanent failure needs attributable causes.
- **R8, no hidden decision information.** SKILL.md's section
  [Make causes inspectable](../../skills/games/game-management-sims/SKILL.md#make-causes-inspectable) gives the reason: uncertainty may
  serve the promise, but information a decision needs is never concealed and then punished.

## Benchmark history

game-management-sims's results are listed in [Benchmark history](../reports/benchmarks.md#game-management-sims); no benchmark has
been recorded for game-management-sims.[^no-result]

## Known gaps

game-management-sims has no benchmark cases, so every requirement, R1 to R11, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-management-sims/SKILL.md) loads the
    skill for designing or critiquing a systemic management game, supplies an experience-led workflow
    and testable hypotheses, and declines simulation implementation, runtime scheduling, UI
    implementation, general game design alone and playtest execution.
[^opening]: [SKILL.md, opening](../../skills/games/game-management-sims/SKILL.md#design-systemic-management-games)
    makes the simulated world a decision generator and treats enjoyment claims as audience-specific
    hypotheses.
[^budget]: [SKILL.md, Budget simulation detail by player value](../../skills/games/game-management-sims/SKILL.md#budget-simulation-detail-by-player-value)
    calls authoritative state, scheduling, spatial indexing and simulation levels of detail simulation
    engineering, not design decisions.
[^design]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) loads for defining,
    balancing or critiquing a game's experience, mechanics, loops, challenge and economy.
[^worldsim]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for implementing a world simulation for a city builder, colony sim or management game, and
    declines what a management game should simulate.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for technical
    game loops, fixed-step simulation and update ordering.
[^agents]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) loads for
    how agents decide, claim and release work, and declines deciding what a management game should let
    the player control.
[^px]: [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md) loads
    for a game's HUD, feedback and readability.
[^ui]: [game-unreal-ui's SKILL.md](../../skills/games/game-unreal-ui/SKILL.md) loads for implementing
    player-facing Unreal HUDs, overlays and menus.
[^research]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for primary research about people, and declines playtests of a game build.
[^no-cases]: [`bench/`](../../bench/) holds no `game-management-sims` folder, so game-management-sims has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-management-sims as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-management-sims` folder.
