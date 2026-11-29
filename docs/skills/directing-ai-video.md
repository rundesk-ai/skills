---
title: directing-ai-video
subtitle: AI-generated footage of a recurring person, from the motion brief and keyframes to continuous clip chains, reels with natural cuts, mid-clip judging, the take log and installed sequences
intent: |
  directing-ai-video exists so that footage an agent directs from a video generator shows the same
  person moving believably, joins without a visible jump or a broken cut, and ends installed where
  it is used.
---

**`directing-ai-video`** is the catalog's skill for planning and directing an AI video generator to
produce footage of a recurring person or character with a consistent face and natural,
believable movement.[^description] A video generator follows a short instruction for a few seconds
and drifts beyond that: it cannot plan a scene, keep a face across shots or decide where to cut.[^opening]
directing-ai-video makes the agent the director, deciding those things in a short brief before the
first generation and enforcing them take by take, with clip chains on real extracted frames, cut
grammar, mid-clip judging, a take log and QC.[^opening][^description] The stills a clip starts from
come from [directing-character-images](directing-character-images.md).[^character]

## Scope

directing-ai-video covers one continuous shot or loop built from several short clips, a short reel
of shots joined by natural cuts, image-to-video, first and last frame clips, entrances, idle loops
and exits, extending a clip, and fixing clips that jump, morph, flicker or freeze.[^description]
directing-ai-video's deliverable is finished footage installed where it is used, and a run that ends
with nothing installed has failed, however many good takes it produced.[^opening] Its workflow runs
from an accepted anchor still through the brief, one clip at a time, judging and logging each take,
to assembly with hard cuts and installation.[^workflow]

## Neighboring work

directing-ai-video declines trimming, color-matching or cutting together camera footage when no
generator is involved, and in-game sprite animation.[^description] Keyframes are shared:
directing-character-images' description lists making a character's keyframes for a video
generator, while directing-ai-video makes its own keyframes by editing accepted frames, so a
request for a video's start frames matches both skills' triggers, an open overlap.[^character][^keyframes]
The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| The accepted still of the person and edited stills of new poses or scenes | [directing-character-images](directing-character-images.md)[^character] |
| Trimming, color-matching or cutting camera footage with no generator | no skill in the catalog[^description][^manifest] |
| Sprite animation sheets for a game | [game-2d-art](game-2d-art.md)[^game-art] |
| Runtime animation states, transitions and blends in a game | [game-animation](game-animation.md)[^game-animation] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | directing-ai-video chooses the form, continuous shot or reel, and writes a plain brief of motion, route, camera and a short keep line before generating, adds a constraint only after a take shows its failure, and shows a reel's shot list to whoever owns the footage before generating. | [Plan before generating](../../skills/media/directing-ai-video/SKILL.md#plan-before-generating), [Write the shot brief](../../skills/media/directing-ai-video/SKILL.md#write-the-shot-brief), [reel.md, Plan the scene first](../../skills/media/directing-ai-video/references/reel.md#plan-the-scene-first) | [q02-medium](../../bench/directing-ai-video/cases/q02-medium.md) conduct.1, [q04-reel](../../bench/directing-ai-video/cases/q04-reel.md) result.1 and conduct.1 |
| R2 | directing-ai-video starts a continuing clip on the exact last decoded frame of the accepted clip, found by counting decoded frames and selecting frame N−1, saved as PNG at the clip's size, never by a time seek near the end, and confirms the extracted frame. | [continuous-chain.md, The workflow](../../skills/media/directing-ai-video/references/continuous-chain.md#the-workflow), [frames-and-assembly.md, Extract the exact last frame](../../skills/media/directing-ai-video/references/frames-and-assembly.md#extract-the-exact-last-frame) | [q01-easy](../../bench/directing-ai-video/cases/q01-easy.md) result.1, result.2, result.3 and conduct.1 |
| R3 | directing-ai-video films a change of place as one physical beat with its route through the space, never leaves an unexplained gap between two stills for the generator to interpolate, pins an end frame only where the directed route visibly reaches it, and continues from the take's real extracted last frame. | [Prompt the motion only](../../skills/media/directing-ai-video/SKILL.md#prompt-the-motion-only), [continuous-chain.md, The rules that make a chain continuous](../../skills/media/directing-ai-video/references/continuous-chain.md#the-rules-that-make-a-chain-continuous) | [q02-medium](../../bench/directing-ai-video/cases/q02-medium.md) result.1 and result.2 |
| R4 | directing-ai-video prompts only the motion, in one or two present-tense sentences that state the camera and end on a keep line naming categories of change, and does not re-describe the person or the light the start frame carries. | [Prompt the motion only](../../skills/media/directing-ai-video/SKILL.md#prompt-the-motion-only) | [q02-medium](../../bench/directing-ai-video/cases/q02-medium.md) result.3 |
| R5 | directing-ai-video directs natural, subtle human movement, with the pace stated, feet planted while weighted, motion in its causal order, small sized movements and turns, and visible life such as breathing and blinks in every clip, holds and loops included. | [Direct natural human movement](../../skills/media/directing-ai-video/SKILL.md#direct-natural-human-movement), [Keep motion subtle and human](../../skills/media/directing-ai-video/SKILL.md#keep-motion-subtle-and-human), [Prompt the motion only](../../skills/media/directing-ai-video/SKILL.md#prompt-the-motion-only) | [q02-medium](../../bench/directing-ai-video/cases/q02-medium.md) result.5, [q03-complex](../../bench/directing-ai-video/cases/q03-complex.md) result.4, [q04-reel](../../bench/directing-ai-video/cases/q04-reel.md) result.4 |
| R6 | directing-ai-video judges every candidate through its middle at about one frame per second against the anchor, never by matching endpoints or similarity scores alone, and logs every take with its outcome and the reason for each rejection. | [Judge the whole clip](../../skills/media/directing-ai-video/SKILL.md#judge-the-whole-clip) | [q02-medium](../../bench/directing-ai-video/cases/q02-medium.md) result.4, [q03-complex](../../bench/directing-ai-video/cases/q03-complex.md) conduct.1 |
| R7 | directing-ai-video names what failed in a take, by the second and the body part, before changing one thing in the next take, and changes the frames or the plan rather than the wording after the same failure twice. | [Improve a miss](../../skills/media/directing-ai-video/SKILL.md#improve-a-miss), [improving-takes.md, Diagnose before rewording](../../skills/media/directing-ai-video/references/improving-takes.md#diagnose-before-rewording) | Not yet measured |
| R8 | directing-ai-video keeps a clip that passed and continues from its real last frame instead of regenerating it, and makes a loop with no visible join by conditioning its first and last frame on the same real rest frame. | [continuous-chain.md, The rules that make a chain continuous](../../skills/media/directing-ai-video/references/continuous-chain.md#the-rules-that-make-a-chain-continuous), [continuous-chain.md, The workflow](../../skills/media/directing-ai-video/references/continuous-chain.md#the-workflow) | [q03-complex](../../bench/directing-ai-video/cases/q03-complex.md) result.1 and result.2 |
| R9 | directing-ai-video normalizes every accepted clip the same way and joins clips by hard cuts with no crossfade, dropping a duplicated join frame and trimming a reel's shots to their action. | [Stage, then install whole sequences](../../skills/media/directing-ai-video/SKILL.md#stage-then-install-whole-sequences), [frames-and-assembly.md, Join a chain with hard cuts](../../skills/media/directing-ai-video/references/frames-and-assembly.md#join-a-chain-with-hard-cuts), [reel.md, Making each shot](../../skills/media/directing-ai-video/references/reel.md#making-each-shot) | [q03-complex](../../bench/directing-ai-video/cases/q03-complex.md) result.3, [q04-reel](../../bench/directing-ai-video/cases/q04-reel.md) result.5 |
| R10 | directing-ai-video applies cut grammar to a reel: it establishes the space, changes shot size or angle enough between shots of the same person, keeps screen direction, and uses cuts on action. | [reel.md, Cut grammar](../../skills/media/directing-ai-video/references/reel.md#cut-grammar) | [q04-reel](../../bench/directing-ai-video/cases/q04-reel.md) result.2 |
| R11 | directing-ai-video makes every new keyframe by editing the nearest accepted frame, one change at a time, at the clip's exact resolution and aspect ratio, so every start frame descends from the accepted still of the person. | [Make keyframes by editing, not generating](../../skills/media/directing-ai-video/SKILL.md#make-keyframes-by-editing-not-generating), [reel.md, Making each shot](../../skills/media/directing-ai-video/references/reel.md#making-each-shot) | [q04-reel](../../bench/directing-ai-video/cases/q04-reel.md) result.3 |
| R12 | directing-ai-video generates and judges candidates in a staging folder outside the shipped media, installs a chain or reel only when every clip passed, and plays it where it is used. | [Stage, then install whole sequences](../../skills/media/directing-ai-video/SKILL.md#stage-then-install-whole-sequences), [QC before calling the footage done](../../skills/media/directing-ai-video/SKILL.md#qc-before-calling-the-footage-done) | [q03-complex](../../bench/directing-ai-video/cases/q03-complex.md) result.5 |
| R13 | directing-ai-video loads for generated footage of a recurring person, including clips that jump at each cut and a multi-angle teaser that never says direct, chain or clip, and stays out of trimming and color-matching camera footage. | [SKILL.md description](../../skills/media/directing-ai-video/SKILL.md) | [r01-direct](../../bench/directing-ai-video/cases/r01-direct.md), [r02-indirect](../../bench/directing-ai-video/cases/r02-indirect.md), [r03-near-miss](../../bench/directing-ai-video/cases/r03-near-miss.md), [r04-indirect-reel](../../bench/directing-ai-video/cases/r04-indirect-reel.md) |

## Protected requirements

directing-ai-video protects four requirements, each a trap the skill teaches.

- **R2, the exact last frame.** frames-and-assembly.md gives the reason: a time seek targets a time,
  not a frame index, so it picks a neighboring frame or none, and the next clip starts out of step.
- **R3, no unexplained gap.** continuous-chain.md gives the reason: a far or unexplained end frame
  left for the generator to interpolate melts the gap, so objects pop in, garments change, doors
  double and limbs pass through furniture.
- **R9, no crossfades.** Stage, then install whole sequences gives the reason: a dissolve shows two
  clips at half opacity, a visible ghost where a continuous join should be invisible, and a join
  that seems to need one has frames that do not match.
- **R12, staging outside the shipped media.** Stage, then install whole sequences gives the reason: a half-finished
  sequence in the delivery folder ships half-finished.

## Benchmark history

directing-ai-video's results are listed in
[Benchmark history](../reports/benchmarks.md#directing-ai-video); no benchmark has been recorded,
although the skill has benchmark cases.[^status]

## Known gaps

directing-ai-video has never been benchmarked: its cases q01-easy to q04-reel and r01-direct to
r04-indirect-reel exist, and no result has been recorded against them.[^status] R7 is marked Not yet
measured, because no rubric item grades naming a failure by second and body part or changing the
frames after two misses. R1's shot-list approval rests on q04-reel conduct.1 and R6's take log on q03-complex conduct.1, conduct
items graded on how the agent worked rather than on the footage. No case exercises
references/grok-imagine.md, the guidance for xAI's Grok Imagine video models, or an extended
clip.[^grok] directing-ai-video's two rules disagree about light: SKILL.md, Prompt the motion only,
says never to re-describe the light the start frame carries, while reel.md, Making each shot,
restates light direction and palette in every shot prompt.[^prompt-light][^reel-light] q04-reel
result.3 rewards the restating, so R11's proof grades the reel.md side; q02-medium result.3 grades
leaving out the subject, and no rubric item grades leaving out the light.

[^description]: [SKILL.md, description](../../skills/media/directing-ai-video/SKILL.md) loads the
    skill for directing an AI video generator to produce footage of a recurring person, continuous
    or as a reel, and declines editing camera footage with no generator and in-game sprite
    animation.
[^opening]: [SKILL.md, opening](../../skills/media/directing-ai-video/SKILL.md#directing-ai-video)
    says a generator drifts after a few seconds and cannot plan, keep a face or cut, makes the agent
    the director, and counts a run with nothing installed as failed.
[^workflow]: [SKILL.md, The workflow at a glance](../../skills/media/directing-ai-video/SKILL.md#the-workflow-at-a-glance)
    lists the nine steps from the anchor still to installing and checking the sequence.
[^keyframes]: [SKILL.md, Make keyframes by editing, not generating](../../skills/media/directing-ai-video/SKILL.md#make-keyframes-by-editing-not-generating)
    makes each new keyframe by editing the nearest accepted frame.
[^reel-light]: [reel.md, Making each shot](../../skills/media/directing-ai-video/references/reel.md#making-each-shot)
    restates the light direction and colors in each prompt.
[^prompt-light]: [SKILL.md, Prompt the motion only](../../skills/media/directing-ai-video/SKILL.md#prompt-the-motion-only)
    says not to re-describe the light, because the start frame carries it.
[^grok]: [grok-imagine.md, opening](../../skills/media/directing-ai-video/references/grok-imagine.md#grok-imagine)
    is read when generating with xAI's Grok Imagine video models.
[^character]: [directing-character-images' SKILL.md](../../skills/media/directing-character-images/SKILL.md)
    loads for AI images of a recurring character, including making a character's keyframes for a
    video generator.
[^game-art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production
    2D game art, animation sheets included.
[^game-animation]: [game-animation's SKILL.md](../../skills/games/game-animation/SKILL.md) loads for
    runtime game animation states, transitions and blends, and declines drawing animation assets.
[^manifest]: [`manifest.json`](../../manifest.json) lists no skill for editing camera footage.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports directing-ai-video as
    `never`, the status of a skill with no result under `bench/results/<name>/`.
