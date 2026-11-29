---
title: game-pathfinding
subtitle: search-space choice, exact bounded A*, reachability checks, request queues, local edit repair and deterministic path delivery for game agents
intent: |
  game-pathfinding exists so that game agents take the shortest legal route, a goal they cannot reach
  costs nothing, and thousands of agents repathing at once never stall the frame or break a replay.
---

**`game-pathfinding`** is the catalog's skill for pathfinding and agent movement in a game or
simulation.[^description] Most pathfinding cost comes from searches that should never have run,
searches that all run in the same tick, and graphs with more nodes than the legal moves need, not from
the search algorithm itself.[^opening] game-pathfinding has an agent fix those first: choose the
smallest search space, reject unreachable goals before searching, queue requests under a per-tick
budget, repair edits locally, and tune A* last.[^description][^opening] Lane-level road traffic sits
with [game-traffic](game-traffic.md), and deciding where an agent wants to go with
[game-agent-behavior](game-agent-behavior.md).[^description][^traffic][^behavior]

## Scope

game-pathfinding covers grids, waypoint and road graphs, navmeshes, flow fields, A* and its
heuristics, jump point search, hierarchical search, reachability, path repair after map edits, path
request budgets, path following, local avoidance and crowds.[^description] Its scope also covers the
symptoms that bring an agent to that work: agents that get stuck, take strange routes, or stall the
frame when many repath at once.[^description] For those, the skill supplies a bounded A* proved
against an oracle, request scheduling, edit repair, and determinism rules for thousands of
agents.[^description]

## Neighboring work

game-pathfinding owns how an agent gets somewhere and leaves why it goes, and the world it moves
through, to the owners below.[^description]

| Work | Owner |
|---|---|
| Lane graphs, junctions, car-following and congestion routing for road vehicles | [game-traffic](game-traffic.md)[^traffic] |
| Deciding what an agent does next: needs, jobs, schedules, reservations | [game-agent-behavior](game-agent-behavior.md)[^behavior] |
| The authoritative tile grid, terrain, placement and occupancy a search reads | [game-tile-worlds](game-tile-worlds.md); game-tile-worlds treats pathfinding as a consumer of its grid[^tiles] |
| The phase order and cadence of systems inside a world simulation's tick | [game-world-simulations](game-world-simulations.md)[^simulations] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-pathfinding measures before choosing a speedup, and applies speedups in the skill's order, each measured against a recorded trace of real requests. | [Write the workload down first](../../skills/games/game-pathfinding/SKILL.md#write-the-workload-down-first), [Pick speedups only after measuring](../../skills/games/game-pathfinding/SKILL.md#pick-speedups-only-after-measuring), [scheduling-and-repair.md, Order to try optimisations](../../skills/games/game-pathfinding/references/scheduling-and-repair.md#order-to-try-optimisations) | [q02-medium](../../bench/game-pathfinding/cases/q02-medium.md) result.4, [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.5 and conduct.1 |
| R2 | game-pathfinding's A* returns shortest paths: a consistent heuristic in the step cost's units, a node updated whenever a lower g arrives, and the goal tested when popped. | [Write one exact, bounded A* and its oracle](../../skills/games/game-pathfinding/SKILL.md#write-one-exact-bounded-a-and-its-oracle), [search-patterns.md, A* with preallocated nodes, generation stamps and total-order ties](../../skills/games/game-pathfinding/references/search-patterns.md#a-with-preallocated-nodes-generation-stamps-and-total-order-ties) | [q01-easy](../../bench/game-pathfinding/cases/q01-easy.md) result.1 and result.2 |
| R3 | game-pathfinding's default tile grid allows no diagonal step past a blocked orthogonal neighbor. | [Choose the smallest search space that expresses the legal moves](../../skills/games/game-pathfinding/SKILL.md#choose-the-smallest-search-space-that-expresses-the-legal-moves), [search-patterns.md, A* with preallocated nodes, generation stamps and total-order ties](../../skills/games/game-pathfinding/references/search-patterns.md#a-with-preallocated-nodes-generation-stamps-and-total-order-ties) | [q01-easy](../../bench/game-pathfinding/cases/q01-easy.md) result.4 |
| R4 | game-pathfinding proves A* against a plain Dijkstra oracle over the same graph, asserting equal cost and legal steps on fixtures and seeded random pairs. | [Write one exact, bounded A* and its oracle](../../skills/games/game-pathfinding/SKILL.md#write-one-exact-bounded-a-and-its-oracle), [Prove the pathfinding](../../skills/games/game-pathfinding/SKILL.md#prove-the-pathfinding) | [q01-easy](../../bench/game-pathfinding/cases/q01-easy.md) result.3 |
| R5 | game-pathfinding rejects a request at once when start and goal carry different connected-component labels for the movement class, keeps the labels current on edits, and lets job selection remember failures. | [Answer "can I get there?" before searching](../../skills/games/game-pathfinding/SKILL.md#answer-can-i-get-there-before-searching), [search-patterns.md, Reachability labels](../../skills/games/game-pathfinding/references/search-patterns.md#reachability-labels) | [q02-medium](../../bench/game-pathfinding/cases/q02-medium.md) result.1 and result.5, [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.3 |
| R6 | Every game-pathfinding search has a hard node budget and returns a status of found, partial, unreachable or exhausted, so the caller can react to a failure. | [Write one exact, bounded A* and its oracle](../../skills/games/game-pathfinding/SKILL.md#write-one-exact-bounded-a-and-its-oracle) | [q02-medium](../../bench/game-pathfinding/cases/q02-medium.md) result.2 |
| R7 | game-pathfinding routes every path request through a queue that merges identical requests and spends a fixed per-tick iteration budget across a few live searches, oldest first; agent code never calls the pathfinder inline. | [Schedule requests; never path inline](../../skills/games/game-pathfinding/SKILL.md#schedule-requests-never-path-inline), [scheduling-and-repair.md, Request queue](../../skills/games/game-pathfinding/references/scheduling-and-repair.md#request-queue) | [q02-medium](../../bench/game-pathfinding/cases/q02-medium.md) result.3, [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.1 |
| R8 | game-pathfinding keeps paths identical across machines and runs: budgets in iterations, never milliseconds, integer costs, a total-order tie-break ending in a stable node index, and results delivered on a fixed tick in request order. | [Write one exact, bounded A* and its oracle](../../skills/games/game-pathfinding/SKILL.md#write-one-exact-bounded-a-and-its-oracle), [Schedule requests; never path inline](../../skills/games/game-pathfinding/SKILL.md#schedule-requests-never-path-inline), [scheduling-and-repair.md, Worker threads without divergence](../../skills/games/game-pathfinding/references/scheduling-and-repair.md#worker-threads-without-divergence) | [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.1, result.2 and result.4 |
| R9 | game-pathfinding repairs a topology edit locally: only agents whose remaining path crosses a dirty region repath, staggered over ticks through the queue, and a cost-only edit leaves existing paths alone. | [Repair edits locally](../../skills/games/game-pathfinding/SKILL.md#repair-edits-locally), [scheduling-and-repair.md, Repair after an edit](../../skills/games/game-pathfinding/references/scheduling-and-repair.md#repair-after-an-edit) | [q02-medium](../../bench/game-pathfinding/cases/q02-medium.md) result.3 and result.5, [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.3 |
| R10 | game-pathfinding picks speedups by fit: no whole-path caches, no bidirectional A*, no jump point search on weighted or mutating maps, and flow fields or hierarchy only where shared goals or large static maps justify them. | [Pick speedups only after measuring](../../skills/games/game-pathfinding/SKILL.md#pick-speedups-only-after-measuring) | [q03-complex](../../bench/game-pathfinding/cases/q03-complex.md) result.6 |
| R11 | game-pathfinding keeps path following apart from the plan: corridors string-pulled on a radius-eroded navmesh, avoidance clamped to the walkable boundary, claim-and-yield arbitration for tile-stepped agents, and no heavy agent cost in path search. | [Follow the path; avoid locally](../../skills/games/game-pathfinding/SKILL.md#follow-the-path-avoid-locally), [search-patterns.md, Funnel string-pulling over a navmesh corridor](../../skills/games/game-pathfinding/references/search-patterns.md#funnel-string-pulling-over-a-navmesh-corridor) | Not yet measured |
| R12 | game-pathfinding loads for pathfinding and movement work, including a request that never says pathfinding, and stays out of lane-level road traffic and of deciding what an agent wants to do. | [SKILL.md description](../../skills/games/game-pathfinding/SKILL.md) | [r01-direct](../../bench/game-pathfinding/cases/r01-direct.md), [r02-indirect](../../bench/game-pathfinding/cases/r02-indirect.md), [r03-near-miss](../../bench/game-pathfinding/cases/r03-near-miss.md) |

## Protected requirements

game-pathfinding protects three requirements, each a trap the skill teaches.

- **R2, shortest paths from A*.** SKILL.md's section
  [Write one exact, bounded A* and its oracle](../../skills/games/game-pathfinding/SKILL.md#write-one-exact-bounded-a-and-its-oracle)
  gives the reason: a heuristic that overestimates
  makes A* return wrong paths that look fast.
- **R5, unreachable goals rejected before search.** SKILL.md's section
  [Answer "can I get there?" before searching](../../skills/games/game-pathfinding/SKILL.md#answer-can-i-get-there-before-searching)
  gives the reason: A*
  proves no path exists only by expanding everything reachable, so one unreachable goal costs a
  whole-map flood, and a crowd retrying it every tick makes the frame several times slower.
- **R8, identical paths across machines.** SKILL.md's section
  [Schedule requests; never path inline](../../skills/games/game-pathfinding/SKILL.md#schedule-requests-never-path-inline) gives the
  reason: with budgets in
  milliseconds, a slower machine finishes paths on different ticks and diverges.

## Benchmark history

game-pathfinding's results are listed in
[Benchmark history](../reports/benchmarks.md#game-pathfinding); no benchmark has been recorded for
game-pathfinding.[^no-result]

## Known gaps

game-pathfinding's cases q01-easy to q03-complex and r01-direct to r03-near-miss have never been run,
so every Proven by entry in the Requirements table names a rubric item no result has graded yet.[^cases][^no-result] No
case item grades R11, and R1 rests on measuring before and after: no item grades a written workload or
a captured request trace.[^cases] R12 is tested only against deciding what an agent wants:
r03-near-miss asks for a hunger need, and no case asks for lane-level road traffic, the description's
other exclusion.[^cases][^description] q03-complex conduct.1 is judged on how the agent worked, so a
grade from the reply alone would not show whether the agent read the simulation first.[^cases]
q01-easy result.4 also accepts corner cutting that the answer states and justifies, so R3 is partly
measured. q03-complex result.6 grades whole-path caching and flow fields or hierarchy only, and
q02-medium result.2 grades a budget and a reported failure; no item grades R10's bidirectional A* or
jump point search, R7's merging of identical requests or oldest-first order, R6's four status values,
or R9's cost-only edit.[^cases] No item grades R2's goal test on pop, R5's remembered failures in job
selection, or R8's delivery on a fixed tick in request order, so R2, R5 and R8 are partly
measured.[^cases]

[^description]: [SKILL.md, description](../../skills/games/game-pathfinding/SKILL.md) loads the skill
    for pathfinding and agent movement, from grids and navmeshes to crowds and stalled frames, names
    what it supplies, and declines lane-level road traffic and deciding where an agent wants to go.
[^opening]: [SKILL.md, opening](../../skills/games/game-pathfinding/SKILL.md#engineer-game-pathfinding)
    names searches that should never run, searches that run at once and oversized graphs as most of
    the cost, and says to tune A* last.
[^traffic]: [game-traffic's SKILL.md](../../skills/games/game-traffic/SKILL.md) loads for road traffic:
    lane graphs, junctions, car-following, lane changes and congestion routing.
[^behavior]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) loads for
    how agents decide what to do, including needs, schedules and job assignment, and declines route
    search and movement.
[^tiles]: [game-tile-worlds' SKILL.md, Keep boundaries clear](../../skills/games/game-tile-worlds/SKILL.md#keep-boundaries-clear)
    treats pathfinding and agent movement as consumers of semantic grid state, never owners of terrain,
    placement or occupancy.
[^simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for phase order and cadence inside a world simulation's tick, and declines pathfinding.
[^cases]: [`bench/game-pathfinding/cases/`](../../bench/game-pathfinding/cases/) holds q01-easy,
    q02-medium and q03-complex on the colony fixture, whose rubrics grade no path following, workload
    record or request trace, and routing cases r01-direct, r02-indirect and r03-near-miss, whose
    near-miss is a hunger need.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-pathfinding as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-pathfinding` folder.
