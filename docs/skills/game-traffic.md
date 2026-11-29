---
title: game-traffic
subtitle: lane graphs, car-following, early lane choice, junction entry, gridlock exits, congestion routing and the order to buy scale for road vehicles
intent: |
  game-traffic exists so that road traffic in a game spreads over its lanes and routes, never locks a
  junction, and never hides a jam by deleting the vehicles caught in it.
---

**`game-traffic`** is the catalog's skill for road traffic in a game or simulation such as a city
builder or transport game.[^description] Game traffic fails in the same few places: all cars in one
lane, lane changes at the last meter, a car stopped inside a junction, everyone choosing the same road,
and vehicles silently deleted to hide a jam.[^opening] game-traffic builds the model so that each of
those failures is either impossible or counted.[^opening] Pathfinding on grids and navmeshes sits with
[game-pathfinding](game-pathfinding.md), which also owns pedestrian crowds.[^description][^pathfinding]

## Scope

game-traffic covers lane graphs, junctions and signals, car-following, lane changes and merges, highway
ramps, roundabouts, vehicle routing under congestion, parking, gridlock, despawning and traffic
overlays.[^description] Its first decision is how many vehicles to simulate individually rather
than as flow; after that come the lane-and-distance vehicle model, car-following and lane-change rules
with game-ready parameters, junction entry checks, gridlock exits, damped congestion costs and the
order to buy scale.[^description]

## Neighboring work

game-traffic owns road vehicles from lane graph to route, and leaves the work below to its owners.[^description]

| Work | Owner |
|---|---|
| Pathfinding on grids, waypoint graphs and navmeshes, and pedestrian crowds and local avoidance | [game-pathfinding](game-pathfinding.md)[^pathfinding] |
| Deciding what a citizen or worker does, and where a trip should go | [game-agent-behavior](game-agent-behavior.md)[^behavior] |
| Deciding what a city builder should simulate and let the player control | [game-management-sims](game-management-sims.md)[^management] |
| The phase order, cadence and invalidation of systems inside a world simulation's tick | [game-world-simulations](game-world-simulations.md)[^simulations] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-traffic decides first whether individual vehicles are the simulation or a cosmetic readout of volume per link against capacity, keeping agents only where the player must watch causes. | [Decide whether vehicles are the simulation or a readout of it](../../skills/games/game-traffic/SKILL.md#decide-whether-vehicles-are-the-simulation-or-a-readout-of-it) | Not yet measured |
| R2 | game-traffic builds a lane graph apart from the road mesh: one connection per legal movement, conflict and yield bitsets precomputed on edit, overrides re-applied by lane meaning, and lanes left without an outgoing connection flagged. | [Build a lane graph separate from the road mesh](../../skills/games/game-traffic/SKILL.md#build-a-lane-graph-separate-from-the-road-mesh), [patterns.md, Lane graph](../../skills/games/game-traffic/references/patterns.md#lane-graph) | Not yet measured |
| R3 | game-traffic places each vehicle at a lane and a distance in a per-lane list ordered by distance, finds the leader across the lane end, and re-sorts after every insert, removal or transfer. | [Put vehicles at (lane, distance), never in free physics](../../skills/games/game-traffic/SKILL.md#put-vehicles-at-lane-distance-never-in-free-physics), [patterns.md, Leader lookup](../../skills/games/game-traffic/references/patterns.md#leader-lookup) | Not yet measured |
| R4 | game-traffic steps vehicles at a fixed dt of 0.5 s or less, runs more capped steps per frame at higher game speed instead of a larger dt, and computes every acceleration before integrating any. | [Choose a car-following rule](../../skills/games/game-traffic/SKILL.md#choose-a-car-following-rule), [patterns.md, Two-phase IDM step](../../skills/games/game-traffic/references/patterns.md#two-phase-idm-step) | [q01-easy](../../bench/game-traffic/cases/q01-easy.md) result.1, result.2 and result.3, [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.5 |
| R5 | game-traffic follows cars with the Intelligent Driver Model at game-ready parameters, not the reference table's 0.3 m/s² acceleration, with desired speed capped by the curve ahead. | [Choose a car-following rule](../../skills/games/game-traffic/SKILL.md#choose-a-car-following-rule) | Not yet measured |
| R6 | game-traffic chooses a vehicle's lane when it enters a segment, from the next two to four route steps, and allows a discretionary change only when MOBIL's safety and gain criteria pass. | [Choose lanes early; change lanes only when it is safe and worth it](../../skills/games/game-traffic/SKILL.md#choose-lanes-early-change-lanes-only-when-it-is-safe-and-worth-it), [patterns.md, Lane choice and MOBIL](../../skills/games/game-traffic/references/patterns.md#lane-choice-and-mobil) | [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.3 |
| R7 | game-traffic lets a vehicle start a junction connection only after the conflict and signal checks pass and room on the exit lane is reserved for its length plus a gap. | [Let a vehicle into a junction only when it can leave](../../skills/games/game-traffic/SKILL.md#let-a-vehicle-into-a-junction-only-when-it-can-leave), [patterns.md, Junction entry](../../skills/games/game-traffic/references/patterns.md#junction-entry), [traps.md, Traps](../../skills/games/game-traffic/references/traps.md#traps) | [q02-medium](../../bench/game-traffic/cases/q02-medium.md) result.2, [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.4 |
| R8 | game-traffic breaks gridlock with blocked-by cycle detection, times out only a lane's head vehicle as a last resort, counts every removal by reason, asserts spawned equals active plus arrived plus removed, and lets players turn removal off. | [Detect gridlock and give every vehicle a counted exit](../../skills/games/game-traffic/SKILL.md#detect-gridlock-and-give-every-vehicle-a-counted-exit), [patterns.md, Gridlock detection and the exit](../../skills/games/game-traffic/references/patterns.md#gridlock-detection-and-the-exit) | [q02-medium](../../bench/game-traffic/cases/q02-medium.md) result.1, result.3 and result.4, [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.4 |
| R9 | game-traffic prices congestion into route costs with a seeded per-query perturbation, and reroutes on staggered cohorts or a blocked route, switching only when the new route wins by a margin. | [Price congestion into routes, damped and spread](../../skills/games/game-traffic/SKILL.md#price-congestion-into-routes-damped-and-spread), [patterns.md, Congestion cost and reroute policy](../../skills/games/game-traffic/references/patterns.md#congestion-cost-and-reroute-policy) | [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.1 and result.2 |
| R10 | game-traffic buys scale in order: waste removed first, then cadence, route budget, distance detail for physics, queues or flow, and caps and removal last. | [Buy scale in this order](../../skills/games/game-traffic/SKILL.md#buy-scale-in-this-order), [scale-and-tuning.md, Order to try optimisations](../../skills/games/game-traffic/references/scale-and-tuning.md#order-to-try-optimisations) | [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.5 |
| R11 | game-traffic keeps two runs from one save at the same state hash: id order, ordered waiting queues, ties by vehicle id, seeded perturbations and integer route costs. | [Prove the traffic simulation](../../skills/games/game-traffic/SKILL.md#prove-the-traffic-simulation) | [q03-complex](../../bench/game-traffic/cases/q03-complex.md) result.6 |
| R12 | game-traffic loads for road traffic, including a request that names no traffic concept, and stays out of pathfinding on grids or navmeshes and of pedestrian crowds. | [SKILL.md description](../../skills/games/game-traffic/SKILL.md) | [r01-direct](../../bench/game-traffic/cases/r01-direct.md), [r02-indirect](../../bench/game-traffic/cases/r02-indirect.md), [r03-near-miss](../../bench/game-traffic/cases/r03-near-miss.md) |
| R13 | game-traffic claims a destination or parking slot before a vehicle departs, and never reroutes a vehicle inside a committed section such as an on-ramp. | [Price congestion into routes, damped and spread](../../skills/games/game-traffic/SKILL.md#price-congestion-into-routes-damped-and-spread) | Not yet measured |

## Protected requirements

game-traffic protects four requirements, each a trap the skill teaches.

- **R8, every removal counted.** SKILL.md's section
  [Detect gridlock and give every vehicle a counted exit](../../skills/games/game-traffic/SKILL.md#detect-gridlock-and-give-every-vehicle-a-counted-exit)
  gives the reason: removal keeps traffic flowing
  but hides the bottleneck the player needs to fix, and a rising removal rate is a defect signal.
- **R4, a fixed time step.** SKILL.md's section
  [Choose a car-following rule](../../skills/games/game-traffic/SKILL.md#choose-a-car-following-rule) gives the reason: a larger dt overshoots the
  leader, and cars overlap or tunnel at 4×.
- **R7, junction entry only when the vehicle can leave.** [traps.md](../../skills/games/game-traffic/references/traps.md#traps)
  gives the reason: entry
  checked against the junction alone locks the junction with a car sitting inside it.
- **R5, game-ready IDM parameters.** SKILL.md's section
  [Choose a car-following rule](../../skills/games/game-traffic/SKILL.md#choose-a-car-following-rule) gives the reason: the reference table's
  0.3 m/s² provokes stop-and-go waves on purpose, and copied verbatim it makes every road wave and every
  car feel sluggish.

## Benchmark history

game-traffic's results are listed in [Benchmark history](../reports/benchmarks.md#game-traffic); no
benchmark has been recorded for game-traffic.[^no-result]

## Known gaps

game-traffic's cases q01-easy to q03-complex and r01-direct to r03-near-miss have never been run, so
every Proven by entry in the Requirements table names a rubric item no result has graded
yet.[^cases][^no-result] No case item grades R1, R2, R3, R5 or R13. R6 is tested only on lane choice
at road entry, never on MOBIL's safety criterion, and R8 never on the player's toggle for
removal.[^cases] q02-medium result.2 and q03-complex result.4 grade only R7's exit-lane reservation,
not its conflict and signal checks. q03-complex result.5 grades removing per-step scans, a fixed step
and a before-and-after measurement, not R10's order of buying scale.[^cases] q03-complex result.6 grades
seeded perturbation, stable order and a determinism test, not R11's ordered waiting queues,
vehicle-id ties or integer route costs.[^cases] r03-near-miss tests R12's
stay-out only on pedestrian A* over a walkability grid; no case asks for navmesh pathfinding or a
pedestrian crowd.[^cases]

[^description]: [SKILL.md, description](../../skills/games/game-traffic/SKILL.md) loads the skill for
    road traffic in a city builder or transport game, from lane graphs to despawning and overlays,
    names what it supplies, and declines pathfinding on grids or navmeshes and pedestrian crowds.
[^opening]: [SKILL.md, opening](../../skills/games/game-traffic/SKILL.md#engineer-game-traffic) names
    the five places game traffic fails and builds the model so each is impossible or counted.
[^pathfinding]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) loads for
    pathfinding on grids, graphs and navmeshes, local avoidance and crowds, and declines lane-level
    road traffic.
[^behavior]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) loads for
    how citizens, workers and other agents decide what to do, and declines route search and movement.
[^management]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) loads
    for what a city builder or another management game should simulate, and declines simulation
    implementation.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for phases, cadences and invalidation inside a world simulation's tick.
[^cases]: [`bench/game-traffic/cases/`](../../bench/game-traffic/cases/) holds q01-easy, q02-medium and
    q03-complex on the town fixture, whose rubrics grade the time step, junction entry, removals,
    congestion routing, lane choice at entry, hot-loop scans and determinism, and routing cases
    r01-direct, r02-indirect and r03-near-miss, whose near-miss is a pedestrian A* on a grid.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-traffic as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-traffic` folder.
