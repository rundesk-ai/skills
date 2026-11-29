---
title: directing-character-images
subtitle: AI images of a recurring character, from the identity lock and edit-first workflow to one change per edit, whole-body inspection, diagnosing failed takes, the record and rights
intent: |
  directing-character-images exists so that every image an agent makes of a recurring character
  shows the same face and a believable body, because each one is an inspected edit of an image
  already accepted.
---

**`directing-character-images`** is the catalog's skill for generating or editing AI images of a
recurring character, above all a realistic person, who must keep the same face and a believable
body across images.[^description] Text alone describes a category, not a person: two prompts with
identical words give two different faces, so a character regenerated from text drifts with every
image.[^opening] directing-character-images gives an agent a provider-neutral, edit-first workflow:
an identity lock, one change per edit, a prompt grammar with worked examples, whole-body inspection,
and a way to diagnose and improve a failed take.[^description] Moving footage made from those images
belongs to [directing-ai-video](directing-ai-video.md).[^video]

## Scope

directing-character-images covers new poses, outfits, expressions, scenes or angles of a character
from a reference picture, fixing a character who drifted or came out wrong, explaining why edits
keep failing, and making a character's keyframes for a video generator.[^description] Its core
decision is to edit an accepted image and never to regenerate the character from text; only an
image with no parent, such as the first anchor of an invented person, is generated from a
description.[^opening][^generating] directing-character-images also keeps the record of accepted
and rejected images and the rights behind each reference.[^record][^rights]

## Neighboring work

directing-character-images declines logos, icons, illustrations or textures, game sprites, and
one-off images with no recurring character.[^description] Keyframes are shared:
directing-ai-video makes a clip's keyframes by editing accepted frames, while
directing-character-images' description lists making a character's keyframes for a video
generator, so a request for a video's start frames matches both skills' triggers, an open
overlap.[^video] The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| Video clips, loops and reels of the character | [directing-ai-video](directing-ai-video.md)[^video] |
| Logos, icons, illustrations, textures and patterns | [designing-assets](designing-assets.md)[^assets] |
| Game sprites, tiles and animation sheets | [game-2d-art](game-2d-art.md)[^game-art] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | directing-character-images makes every new image of the character by editing an accepted image, and generates from a description only an image with no parent. | [Directing character images](../../skills/media/directing-character-images/SKILL.md#directing-character-images), [Generating new: write the prompt like a photograph](../../skills/media/directing-character-images/SKILL.md#generating-new-write-the-prompt-like-a-photograph) | [q01-easy](../../bench/directing-character-images/cases/q01-easy.md) result.1 |
| R2 | directing-character-images locks the identity before building on it: a sharp reference, an inspected anchor, an identity card reused word for word in every prompt, and the identity reference first with one job for every reference. | [Lock the identity first](../../skills/media/directing-character-images/SKILL.md#lock-the-identity-first), [Generating new: write the prompt like a photograph](../../skills/media/directing-character-images/SKILL.md#generating-new-write-the-prompt-like-a-photograph) | [q02-medium](../../bench/directing-character-images/cases/q02-medium.md) result.2 |
| R3 | directing-character-images changes one thing per edit, so a new scene and a new pose are two edits with an inspection between them. | [Editing: hold what exists, describe only the change](../../skills/media/directing-character-images/SKILL.md#editing-hold-what-exists-describe-only-the-change) | [q02-medium](../../bench/directing-character-images/cases/q02-medium.md) result.1 |
| R4 | directing-character-images writes each edit as what stays, the one change as a physical wanted state, and a line holding everything else, holds the light, camera and background by reference rather than description, and sizes expressions small unless asked otherwise. | [Editing: hold what exists, describe only the change](../../skills/media/directing-character-images/SKILL.md#editing-hold-what-exists-describe-only-the-change) | [q01-easy](../../bench/directing-character-images/cases/q01-easy.md) result.2 and result.3 |
| R5 | directing-character-images never names a feature to protect it, and leaves the reference to carry the trait. | [Editing: hold what exists, describe only the change](../../skills/media/directing-character-images/SKILL.md#editing-hold-what-exists-describe-only-the-change), [improving-takes.md, A trait grew stronger](../../skills/media/directing-character-images/references/improving-takes.md#a-trait-grew-stronger) | [q02-medium](../../bench/directing-character-images/cases/q02-medium.md) result.4, [q03-complex](../../bench/directing-character-images/cases/q03-complex.md) result.2 |
| R6 | directing-character-images generates at the resolution and aspect ratio of where the image goes, a video clip's frame size included. | [Editing: hold what exists, describe only the change](../../skills/media/directing-character-images/SKILL.md#editing-hold-what-exists-describe-only-the-change) | [q02-medium](../../bench/directing-character-images/cases/q02-medium.md) result.3 |
| R7 | directing-character-images writes a new image's prompt as a photograph, the person, the action, the setting, then a named camera and a real light source, asking for natural skin rather than "perfect" or "flawless". | [Generating new: write the prompt like a photograph](../../skills/media/directing-character-images/SKILL.md#generating-new-write-the-prompt-like-a-photograph) | Not yet measured |
| R8 | directing-character-images inspects every candidate at full size against the anchor, face, proportions, hands, limbs, feet, posture, outfit, props, light, scene and the one change, and rejects it on any failure. | [Inspect the whole person](../../skills/media/directing-character-images/SKILL.md#inspect-the-whole-person) | [q01-easy](../../bench/directing-character-images/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/directing-character-images/cases/q02-medium.md) conduct.1 |
| R9 | directing-character-images names what failed before changing anything, changes the picture rather than the wording after two misses on the same edit, and returns to the anchor or the last image that matched it when the identity has drifted. | [Improve a miss](../../skills/media/directing-character-images/SKILL.md#improve-a-miss), [improving-takes.md, Identity drifted over many edits](../../skills/media/directing-character-images/references/improving-takes.md#identity-drifted-over-many-edits) | [q03-complex](../../bench/directing-character-images/cases/q03-complex.md) result.1 and result.3 |
| R10 | directing-character-images records every accepted image with its parent, prompt, model and checks, keeps rejected candidates out of delivery with their reasons, preserves accepted images rather than seeds, and checks existing images before generating a new one. | [Keep the record](../../skills/media/directing-character-images/SKILL.md#keep-the-record) | [q03-complex](../../bench/directing-character-images/cases/q03-complex.md) result.4 |
| R11 | directing-character-images uses a real person's likeness only with consent and the right to use the reference, never generates a named real person from text, follows the provider's policy on real people, minors and public figures, and records where each reference came from. | [Rights](../../skills/media/directing-character-images/SKILL.md#rights), [Generating new: write the prompt like a photograph](../../skills/media/directing-character-images/SKILL.md#generating-new-write-the-prompt-like-a-photograph) | Not yet measured |
| R12 | directing-character-images loads for new images of the same person from a reference, including a request about a character who keeps coming out as a different man, and stays out of a flat icon set. | [SKILL.md description](../../skills/media/directing-character-images/SKILL.md) | [r01-direct](../../bench/directing-character-images/cases/r01-direct.md), [r02-indirect](../../bench/directing-character-images/cases/r02-indirect.md), [r03-near-miss](../../bench/directing-character-images/cases/r03-near-miss.md) |

## Protected requirements

directing-character-images protects four requirements: a rights and privacy rule, and three traps
the skill teaches.

- **R11, consent for a real likeness.** The Rights section requires consent and the right to use the
  reference, and the generating rules forbid generating a named real person from text.
- **R1, edit, never regenerate.** directing-character-images' opening gives the reason: two prompts
  with identical words give two different faces.
- **R5, no trait named to protect it.** The editing rules give the reason: words about a trait push
  the model to amplify it on every pass.
- **R8, whole-body inspection.** The inspection section gives the reason: a defect accepted there is
  copied into every image edited from it, and into every frame of a video started from it.

## Benchmark history

directing-character-images' results are listed in
[Benchmark history](../reports/benchmarks.md#directing-character-images); no benchmark has been
recorded, although the skill has benchmark cases.[^status]

## Known gaps

directing-character-images has never been benchmarked: its cases q01-easy to q03-complex and
r01-direct to r03-near-miss exist, and no result has been recorded against them.[^status] R7 and R11
are marked Not yet measured, because no rubric item grades a prompt for a new image or the rights
rules. R8 rests on q01-easy conduct.1 and q02-medium conduct.1, conduct items graded on how the agent
worked rather than on the images. No rubric item grades R4's small expressions or
references/grok-imagine.md, the guidance for xAI's image models.[^grok]

[^grok]: [grok-imagine.md, opening](../../skills/media/directing-character-images/references/grok-imagine.md#grok-imagine)
    is read when making character images with xAI's image models.
[^description]: [SKILL.md, description](../../skills/media/directing-character-images/SKILL.md) loads
    the skill for AI images of a recurring character, including keyframes for a video generator,
    supplies an edit-first workflow, and declines logos, icons, illustrations, textures, game
    sprites and one-off images with no recurring character.
[^opening]: [SKILL.md, opening](../../skills/media/directing-character-images/SKILL.md#directing-character-images)
    says text describes a category rather than a person and makes editing an accepted image the
    default.
[^generating]: [SKILL.md, Generating new](../../skills/media/directing-character-images/SKILL.md#generating-new-write-the-prompt-like-a-photograph)
    generates from a description only an image with no parent.
[^record]: [SKILL.md, Keep the record](../../skills/media/directing-character-images/SKILL.md#keep-the-record)
    keeps each accepted image with its parent and prompt, and each rejection with its reason.
[^rights]: [SKILL.md, Rights](../../skills/media/directing-character-images/SKILL.md#rights) requires
    consent for a real person's likeness and records where each reference came from.
[^video]: [directing-ai-video's SKILL.md](../../skills/media/directing-ai-video/SKILL.md) loads for
    directing a video generator to produce footage of a recurring person, and makes each new
    keyframe by editing the nearest accepted frame.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    logos, icon families, illustrations, textures and patterns.
[^game-art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production
    2D game art such as sprites, tiles and animation sheets.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports
    directing-character-images as `never`, the status of a skill with no result under
    `bench/results/<name>/`.
