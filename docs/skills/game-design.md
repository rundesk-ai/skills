---
title: game-design
subtitle: a game's experience contract traced into mechanics, nested player loops, legible choices, challenge and fairness, economies, and player agency
intent: |
  game-design exists so that every mechanic in a game serves a named player experience and reaches
  the team as a hypothesis that play can confirm or refute, instead of a promise that the game will be
  fun.
---

**`game-design`** is the catalog's skill for defining, designing, balancing and critiquing a
game.[^description] game-design designs for a named player experience rather than an abstract promise
of fun, and treats every mechanic as a hypothesis about behavior that only representative play can
confirm.[^opening] Systemic management games have their own skill,
[game-management-sims](game-management-sims.md), and level layout belongs to
[game-levels](game-levels.md).[^mgmt][^levels]

## Scope

game-design covers a game's intended player experience, rules, mechanics, meaningful choices, core and
nested player loops, challenge, fairness, progression, rewards and in-game economy.[^description]
Its workflow translates an audience-specific experience hypothesis into
testable gameplay systems.[^description]

## Neighboring work

game-design decides what the game asks of the player and leaves the build, the space and the study of
players to the owners below.[^description]

| Work | Owner |
|---|---|
| The technical frame and update loop | [game-runtimes](game-runtimes.md)[^runtimes] |
| Level layout: spaces, routes, encounters and pacing in space | [game-levels](game-levels.md), whose description declines gameplay rules with no spatial delivery[^levels] |
| A city-builder, colony sim, factory or tycoon game's management design | [game-management-sims](game-management-sims.md), whose description declines general game design alone[^mgmt] |
| Feedback, onboarding, difficulty and assist settings | [game-player-experience](game-player-experience.md)[^px][^loops] |
| Running a playtest study | no skill in the catalog; [researching-customers](researching-customers.md) also declines playtests of a game build[^research] |
| Legal conclusions on monetization, privacy and age design | current qualified review, outside any skill[^agency] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | game-design writes the experience contract before proposing features: audience and context, player fantasy, a small ranked set of pillars each with a behavior that would support and one that would contradict it, constraints and non-goals, and the smallest evidence that could change the team's belief. | [Write the experience contract](../../skills/games/game-design/SKILL.md#write-the-experience-contract) | Not yet measured |
| R2 | game-design never uses `engaging`, `immersive`, `addictive` or `fun` as an unqualified pillar. | [Write the experience contract](../../skills/games/game-design/SKILL.md#write-the-experience-contract) | Not yet measured |
| R3 | game-design traces from the intended response to the dynamics it needs and the minimum mechanics that could produce them, uses mechanics, dynamics and aesthetics in their MDA senses, and treats a feature with no supported pillar or production purpose as scope. | [Translate experience through the system](../../skills/games/game-design/SKILL.md#translate-experience-through-the-system) | Not yet measured |
| R4 | game-design maps the player loops that exist, from moment to moment through encounter and session to progression, each with entry, goal, decisions, costs, feedback, state change, exit and link to the next, and keeps the player loop apart from the technical runtime loop. | [Design nested player loops](../../skills/games/game-design/SKILL.md#design-nested-player-loops) | Not yet measured |
| R5 | game-design checks every repeated choice for plausible alternatives, a real tradeoff, a result the player can connect to it, a dominant option and a learnable failure, and does not demand strategic choice where the intended experience is contemplation, sensation, performance or authored drama. | [Make decisions consequential and legible](../../skills/games/game-design/SKILL.md#make-decisions-consequential-and-legible) | Not yet measured |
| R6 | game-design defines challenge by what the player must perceive, decide, execute, remember, coordinate or tolerate, defines fairness for the particular game rather than as symmetry, and verifies player perception as well as the math. | [Tune challenge and fairness for the contract](../../skills/games/game-design/SKILL.md#tune-challenge-and-fairness-for-the-contract) | Not yet measured |
| R7 | game-design models a system's relationships before tuning values: every source, sink, converter, cap and exchange, the empty, capped, hoarded and long-idle states, reinforcing and balancing loops, and the streaks and tails of variable rewards. | [systems-progression-and-economies.md, Map relationships before values](../../skills/games/game-design/references/systems-progression-and-economies.md#map-relationships-before-values), [systems-progression-and-economies.md, Inspect feedback and dominant paths](../../skills/games/game-design/references/systems-progression-and-economies.md#inspect-feedback-and-dominant-paths), [systems-progression-and-economies.md, Treat rewards as information and state change](../../skills/games/game-design/references/systems-progression-and-economies.md#treat-rewards-as-information-and-state-change) | Not yet measured |
| R8 | game-design verifies a connected system in layers, using automated agents only to find exploits and never as evidence of player experience, and segmenting telemetry by state and cohort. | [systems-progression-and-economies.md, Verify the whole system](../../skills/games/game-design/references/systems-progression-and-economies.md#verify-the-whole-system) | Not yet measured |
| R9 | game-design refuses manufactured urgency, obscured real-money cost, purchases disguised as play, cancellation or refunds harder than purchase, and variable rewards that exploit players who cannot evaluate the risk; keeps play voluntary and interruptible with costs shown before commitment, deliberate purchase confirmation and a clear exit; measures regret, complaints, unintended purchases and player harm beside commercial outcomes; and for a monetized or child-accessible game names the rules that apply and leaves legal conclusions to qualified review. | [Protect player agency](../../skills/games/game-design/SKILL.md#protect-player-agency) | Not yet measured |
| R10 | game-design delivers a testable design: the contract, the experience-to-mechanics trace, the loop map, the models that matter, known exploits and ethical risks, and prototype hypotheses with observable supporting and contradicting behavior. | [Deliver a testable design](../../skills/games/game-design/SKILL.md#deliver-a-testable-design) | Not yet measured |
| R11 | game-design loads for defining, balancing or critiquing a game's experience, mechanics, loops, challenge, progression or economy, and stays out of the technical update loop, production scheduling, level layout alone and running a playtest study. | [SKILL.md description](../../skills/games/game-design/SKILL.md) | Not yet measured |

## Protected requirements

game-design protects two requirements: a guard against harming players and a trap the skill teaches.

- **R9, player agency.** SKILL.md's section [Protect player agency](../../skills/games/game-design/SKILL.md#protect-player-agency)
  gives the reason: the design optimizes for the promised
  experience and sustainable value to the player, not time spent, return frequency, conversion or
  spending in isolation.
- **R8, agents are not players.** systems-progression-and-economies.md's section
  [Verify the whole system](../../skills/games/game-design/references/systems-progression-and-economies.md#verify-the-whole-system)
  gives the reason: automated agents find
  exploits and reachable states, and their behavior is not player-experience evidence.

## Benchmark history

game-design's results are listed in [Benchmark history](../reports/benchmarks.md#game-design); no benchmark has
been recorded for game-design.[^no-result]

## Known gaps

game-design has no benchmark cases, so every requirement, R1 to R11, is Not yet measured.[^no-cases]

[^description]: [SKILL.md, description](../../skills/games/game-design/SKILL.md) loads the skill for a
    game's experience, rules, mechanics, loops, challenge, fairness, progression, rewards and economy,
    and declines the technical frame/update loop, production scheduling, level layout alone and
    playtest study execution.
[^opening]: [SKILL.md, opening](../../skills/games/game-design/SKILL.md#designing-games) designs for a
    named player experience and treats every mechanic as a hypothesis about behavior.
[^loops]: [SKILL.md, Design nested player loops](../../skills/games/game-design/SKILL.md#design-nested-player-loops)
    and [Tune challenge and fairness for the contract](../../skills/games/game-design/SKILL.md#tune-challenge-and-fairness-for-the-contract)
    call feedback, onboarding, difficulty and assist settings player-experience work.
[^agency]: [SKILL.md, Protect player agency](../../skills/games/game-design/SKILL.md#protect-player-agency)
    gives legal conclusions to current qualified review.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for technical
    game loops and fixed-step simulation, and declines player and core-loop design.
[^levels]: [game-levels' SKILL.md](../../skills/games/game-levels/SKILL.md) loads for levels, routes,
    encounters and spatial pacing, and declines gameplay rules with no spatial delivery.
[^mgmt]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) loads for
    systemic management games, and declines general game design alone.
[^px]: [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md) loads
    for onboarding, tutorials, HUD, feedback, and difficulty and assist options.
[^research]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for primary research about people, and declines playtests of a game build.
[^no-cases]: [`bench/`](../../bench/) holds no `game-design` folder, so game-design has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports game-design as `never`
    measured, because [`bench/results/`](../../bench/results/) holds no `game-design` folder.
