---
title: game-agent-behavior
subtitle: game and simulation agent decisions, with the think/act split, claims released on every exit, staggered decision budgets, decision traces and proof fixtures
intent: |
  game-agent-behavior exists so that colonists, workers and other agents pick sensible work without
  dithering, stampeding one job, idling beside work or starving under load, and so that any choice an
  agent made can be explained afterwards.
---

**`game-agent-behavior`** is the catalog's skill for how game and simulation agents decide what to
do: colonists, citizens, workers, animals and NPCs.[^description] Agent decision bugs are rarely about
the architecture's name; they come from deciding too often, from two agents believing they own the
same thing, from claims that are never released, and from choices nobody can explain
afterwards.[^opening] game-agent-behavior builds the skeleton that prevents those first and chooses how
options are scored after.[^opening] Route search and movement belong to
[game-pathfinding](game-pathfinding.md), and what a management game lets the player control to
[game-management-sims](game-management-sims.md).[^pathfinding][^mgmt]

## Scope

game-agent-behavior covers designing, implementing, tuning, reviewing and debugging agent decisions:
state machines, behavior trees, utility AI, goal planners and task networks, needs, daily schedules,
job assignment, reservations, interruptions and decision cadence.[^description] Its scope also takes
in the symptoms those produce, such as agents that dither, stampede one job, idle beside
work, starve under load or spike the frame by the thousand.[^description]

## Neighboring work

game-agent-behavior decides where an agent wants to go and what it does there, and leaves moving it
and running the world around it to the owners below.[^description]

| Work | Owner |
|---|---|
| Route search, path following, local avoidance and crowds | [game-pathfinding](game-pathfinding.md), whose description declines deciding where an agent wants to go[^pathfinding] |
| Deciding what a management game should let the player control | [game-management-sims](game-management-sims.md)[^mgmt] |
| Lane-level road traffic and vehicle routing | [game-traffic](game-traffic.md)[^traffic] |
| Phase order, cadence and invalidation of the world simulation's tick | [game-world-simulations](game-world-simulations.md)[^worldsim] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-agent-behavior splits thinking from acting: one arbitration point per agent emits a bounded task or short action queue, an executor runs each action with an abort that always cleans up, and the agent decides again only when the queue empties, an interrupt fires or a slow periodic check comes due. | [Split thinking from acting](../../skills/games/game-agent-behavior/SKILL.md#split-thinking-from-acting), [patterns.md, Action lifecycle on the executor side](../../skills/games/game-agent-behavior/references/patterns.md#action-lifecycle-on-the-executor-side) | [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.1 |
| R2 | game-agent-behavior chooses the architecture from the decision's shape, starting from an ordered list of threshold-gated options and an action queue when unsure, and gives scarce targets and exclusive claims to a coordinator that claims atomically. | [Choose the architecture from the decision's shape](../../skills/games/game-agent-behavior/SKILL.md#choose-the-architecture-from-the-decisions-shape), [Decide what agents choose and what a coordinator owns](../../skills/games/game-agent-behavior/SKILL.md#decide-what-agents-choose-and-what-a-coordinator-owns) | Not yet measured |
| R3 | game-agent-behavior scores options so they compare: inputs normalized to 0–1 before a response curve, considerations multiplied with zero as a veto and compensated for their count, need relief rather than need level, rank before distance, and ties broken by stable ids. | [Score options so they compare](../../skills/games/game-agent-behavior/SKILL.md#score-options-so-they-compare), [patterns.md, Utility selector: bounds, curves, compensation, rank and hysteresis](../../skills/games/game-agent-behavior/references/patterns.md#utility-selector-bounds-curves-compensation-rank-and-hysteresis) | Not yet measured |
| R4 | game-agent-behavior stops dithering with a separating consideration, an expiring commitment bonus, a cooldown or deciding only on an empty queue, gives every threshold a deadband and re-entry lockout, and stores memory such as a flee deadline explicitly. | [Stop dithering with hysteresis and memory](../../skills/games/game-agent-behavior/SKILL.md#stop-dithering-with-hysteresis-and-memory) | Not yet measured |
| R5 | game-agent-behavior reserves a target when the job is chosen, before travel, with the claimant's id, reserving counts rather than whole objects and capping claimants for shared work. | [Claim at selection; release on every exit](../../skills/games/game-agent-behavior/SKILL.md#claim-at-selection-release-on-every-exit), [patterns.md, Job board with tiers and count reservations](../../skills/games/game-agent-behavior/references/patterns.md#job-board-with-tiers-and-count-reservations) | [q01-easy](../../bench/game-agent-behavior/cases/q01-easy.md) result.1, [q02-medium](../../bench/game-agent-behavior/cases/q02-medium.md) result.2, [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.3 |
| R6 | game-agent-behavior releases a claim in the action's cleanup path for every outcome, and releases everything a claimant holds when it dies, despawns or changes side. | [Claim at selection; release on every exit](../../skills/games/game-agent-behavior/SKILL.md#claim-at-selection-release-on-every-exit), [patterns.md, Behavior-tree tick with running and abort semantics](../../skills/games/game-agent-behavior/references/patterns.md#behavior-tree-tick-with-running-and-abort-semantics) | [q01-easy](../../bench/game-agent-behavior/cases/q01-easy.md) result.2, [q02-medium](../../bench/game-agent-behavior/cases/q02-medium.md) result.1, [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.3 |
| R7 | game-agent-behavior checks reachability by comparing component ids before a job is posted or claimed, and generates jobs from events backed by a slow rotating sweep. | [Claim at selection; release on every exit](../../skills/games/game-agent-behavior/SKILL.md#claim-at-selection-release-on-every-exit) | Not yet measured |
| R8 | game-agent-behavior schedules thinking with a phase hashed from each agent's id, event wakes and timed wakes in a min-heap, counts the budget in decisions per tick rather than milliseconds, and lets an agent crossing into a lethal band bypass the budget. | [Schedule thinking; never think everyone every tick](../../skills/games/game-agent-behavior/SKILL.md#schedule-thinking-never-think-everyone-every-tick), [patterns.md, Staggered cadence, event wakes and a count budget](../../skills/games/game-agent-behavior/references/patterns.md#staggered-cadence-event-wakes-and-a-count-budget) | [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.1 and result.2 |
| R9 | game-agent-behavior keeps a bounded per-agent decision trace holding the trigger, the chosen option and its components, the runners-up and each rejected option's stable reason code, and generates explanations from those codes. | [Make every decision explainable](../../skills/games/game-agent-behavior/SKILL.md#make-every-decision-explainable), [patterns.md, Decision trace](../../skills/games/game-agent-behavior/references/patterns.md#decision-trace) | [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.4 |
| R10 | game-agent-behavior keeps decisions deterministic: randomness from a seeded per-agent stream, total-order ties, and identical per-tick hashes of the job board and claim table under a different iteration order, camera position or thread count. | [Score options so they compare](../../skills/games/game-agent-behavior/SKILL.md#score-options-so-they-compare), [Prove the behavior](../../skills/games/game-agent-behavior/SKILL.md#prove-the-behavior) | [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.5 |
| R11 | game-agent-behavior proves behavior with headless fixtures that fail on a tick timeout: contention with fewer jobs than agents, random kills and interrupts that leave no stale claim, and a maximum-population soak with no deaths beside an unclaimed source. | [Prove the behavior](../../skills/games/game-agent-behavior/SKILL.md#prove-the-behavior), [scale-and-proof.md, Proof fixtures](../../skills/games/game-agent-behavior/references/scale-and-proof.md#proof-fixtures) | [q01-easy](../../bench/game-agent-behavior/cases/q01-easy.md) result.3, [q02-medium](../../bench/game-agent-behavior/cases/q02-medium.md) result.3, [q03-complex](../../bench/game-agent-behavior/cases/q03-complex.md) result.2 |
| R12 | game-agent-behavior loads for agent decision logic, including requests that only describe the symptom, and stays out of route search and movement. | [SKILL.md description](../../skills/games/game-agent-behavior/SKILL.md) | [r01-direct](../../bench/game-agent-behavior/cases/r01-direct.md), [r02-indirect](../../bench/game-agent-behavior/cases/r02-indirect.md), [r03-near-miss](../../bench/game-agent-behavior/cases/r03-near-miss.md) |

## Protected requirements

game-agent-behavior protects three requirements, each a trap the skill teaches.

- **R5, claim at selection.** SKILL.md's section
  [Claim at selection; release on every exit](../../skills/games/game-agent-behavior/SKILL.md#claim-at-selection-release-on-every-exit)
  gives the reason: setting a flag on arrival sends
  five workers to one tree and four of them back.
- **R6, release on every exit.** SKILL.md's section
  [Claim at selection; release on every exit](../../skills/games/game-agent-behavior/SKILL.md#claim-at-selection-release-on-every-exit)
  gives the reason: releasing only on success leaks
  claims, and agents then idle beside available work.
- **R8, the lethal-band bypass.** SKILL.md's section
  [Schedule thinking; never think everyone every tick](../../skills/games/game-agent-behavior/SKILL.md#schedule-thinking-never-think-everyone-every-tick)
  gives the reason: one colony sim's animals
  died of thirst beside water because the AI slicer could not keep up.

## Benchmark history

game-agent-behavior's results are listed in
[Benchmark history](../reports/benchmarks.md#game-agent-behavior); no benchmark has been recorded for
game-agent-behavior, though its cases exist.[^no-result][^cases]

## Known gaps

game-agent-behavior has never been benchmarked: q01-easy, q02-medium, q03-complex and the routing
cases r01-direct, r02-indirect and r03-near-miss exist, but no result under `bench/results/` records a
run of them.[^no-result][^cases] R2, R3, R4 and R7 read Not yet measured, because no rubric item grades
the architecture choice, scoring, dithering or reachability. q03-complex result.1 grades only when R1's
decisions happen, not the executor's abort cleanup, and q03-complex result.6 and q02-medium result.4,
which grade before-and-after measurement, and the conduct.1 items, which grade reproducing a symptom
before fixing it, test no requirement on this page.[^cases] q03-complex result.5 grades only a
same-seed rerun, not R10's identical hashes under another iteration order, camera position or thread
count, so R10 is partly measured. No item grades R8's min-heap timed wakes, or R5's count reservations
and claimant cap.[^cases] q03-complex result.4 grades a bounded trace with reason codes, not R9's
trigger, score components or runners-up, and no item grades R11's tick-timeout failure.[^cases]

[^description]: [SKILL.md, description](../../skills/games/game-agent-behavior/SKILL.md) loads the
    skill for agent decisions and their symptoms, supplies the architecture choice, think/act split,
    claim and release rules, staggered budgets and decision traces, and declines route search and
    movement and deciding what a management game should let the player control.
[^opening]: [SKILL.md, opening](../../skills/games/game-agent-behavior/SKILL.md#engineer-agent-behavior)
    names deciding too often, shared ownership, unreleased claims and unexplained choices as the
    usual causes, and builds the skeleton against them before scoring.
[^pathfinding]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) loads for
    pathfinding and agent movement, and declines lane-level road traffic and deciding where an agent
    wants to go.
[^mgmt]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) loads for
    designing a systemic management game, including indirect control and what deserves simulation.
[^traffic]: [game-traffic's SKILL.md](../../skills/games/game-traffic/SKILL.md) loads for road traffic
    in a game or simulation, including vehicle routing under congestion.
[^worldsim]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md)
    loads for a world simulation's state layers, system cadences and deterministic phase order.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-agent-behavior
    as `never` measured, because [`bench/results/`](../../bench/results/) holds no
    `game-agent-behavior` folder.
[^cases]: [q03-complex.md](../../bench/game-agent-behavior/cases/q03-complex.md) holds `result.` items
    1 to 6 and conduct.1 for a 5,000-worker settlement, beside q01-easy, q02-medium and the routing
    cases r01 to r03 in the same folder, all on the `settlement` fixture.
