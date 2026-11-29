---
title: designing-assets
subtitle: logos, icon families, SVGs, illustrations, backgrounds, textures and patterns, from the asset contract and visual grammar to prompting, construction, export and rights
intent: |
  designing-assets exists so that a visual asset an agent makes serves a known purpose, belongs to
  one coherent family, survives every size and surface it ships to, and stays editable and cleared
  for the team that owns it.
---

**`designing-assets`** is the catalog's skill for creating, prompting, refining and reviewing visual
design assets: logos, brand marks, icon families, SVGs, illustrations, backgrounds, textures,
patterns and custom shapes.[^description] An image model returns a candidate that can look finished
while it has the wrong meaning, drifts from its family, breaks at a small size or carries generated
lettering, so designing-assets treats a generated image as a candidate, never a deliverable.[^opening][^build]
designing-assets gives an agent a provider-neutral workflow: choose the medium, define one visual
grammar, prompt for decisions, construct the production asset, and verify it at every size, theme
and export.[^description] The page, flow or interaction that uses an asset belongs to
[designing-ui-ux](designing-ui-ux.md).[^opening][^ui-ux]

## Scope

designing-assets owns the asset brief, the concept, the construction, the consistency of a family,
the export and the proof at the level of the asset.[^opening] Its work starts by grounding the asset
in the existing brand and target surfaces, writing an asset contract and one visual grammar, then
choosing raster generation, vector construction or a hybrid for the job.[^ground][^medium] It ends
by validating the master and every required export and recording the source, references, rights and
edits behind them.[^validate]

## Neighboring work

designing-assets declines page layout and interaction design, and game sprites, tiles, animation
sheets and atlases.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| The page, flow, responsive placement or interaction that uses an asset | [designing-ui-ux](designing-ui-ux.md)[^opening][^ui-ux] |
| Game sprites, tiles, animation sheets and atlases | [game-2d-art](game-2d-art.md)[^game-art] |
| Images of a recurring character who must keep the same face and body | [directing-character-images](directing-character-images.md)[^character] |
| The exact sanitizer and content policy for uploaded SVG | the consuming stack's own guidance; designing-assets names the risk[^svg-trust] |
| Legal clearance of a name or mark | an accountable human or legal reviewer; designing-assets is not legal advice[^rights] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-assets inspects the product, existing brand, approved assets, tokens and target surfaces before making an asset, and reuses the established visual language rather than inferring a new brand from one screenshot. | [Ground the asset before making it](../../skills/design/designing-assets/SKILL.md#ground-the-asset-before-making-it) | Not yet measured |
| R2 | designing-assets writes the asset contract and one visual grammar before making the asset, and when a meaning, variant, size, existing system or destination contract is missing, names the missing decision and continues only with a labeled, reversible proposal. | [Ground the asset before making it](../../skills/design/designing-assets/SKILL.md#ground-the-asset-before-making-it) | Not yet measured |
| R3 | designing-assets chooses the medium before the tool: raster generation for exploration and organic imagery, deliberate vector geometry for logos, interface icons, exact typography and small-size assets, and a reconstructed production asset after a generated concept, never an auto-trace taken as clean geometry. | [Choose the medium before the tool](../../skills/design/designing-assets/SKILL.md#choose-the-medium-before-the-tool) | Not yet measured |
| R4 | designing-assets prompts with the deliverable, subject, composition, grammar, constraints and output, gives each reference one role, and changes one axis per iteration while restating what stays, with no adjective piles, named-artist imitation or seeds used as a saved style. | [Prompt for decisions, not magic](../../skills/design/designing-assets/SKILL.md#prompt-for-decisions-not-magic), [prompting-and-iteration.md, Give references one job each](../../skills/design/designing-assets/references/prompting-and-iteration.md#give-references-one-job-each), [prompting-and-iteration.md, Control iteration](../../skills/design/designing-assets/references/prompting-and-iteration.md#control-iteration) | Not yet measured |
| R5 | designing-assets approves an anchor asset and its written grammar before extending a family, and reviews the family together, at actual sizes, for stroke, corner, perspective, padding, detail and optical weight drift. | [Build systems, not isolated samples](../../skills/design/designing-assets/SKILL.md#build-systems-not-isolated-samples), [icons-and-svg.md, Define the family before its members](../../skills/design/designing-assets/references/icons-and-svg.md#define-the-family-before-its-members) | Not yet measured |
| R6 | designing-assets constructs wordmarks and required copy with controlled typography and never ships generated lettering. | [Build systems, not isolated samples](../../skills/design/designing-assets/SKILL.md#build-systems-not-isolated-samples), [logos-and-brand-systems.md, Start with recognition, not decoration](../../skills/design/designing-assets/references/logos-and-brand-systems.md#start-with-recognition-not-decoration) | Not yet measured |
| R7 | designing-assets validates the master and every required export against the brief, at every target size, crop, background, theme and one-color variant, with alpha edges inspected on light and dark surfaces, a repeat previewed across several copies, and a background tested behind real content. | [Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable), [patterns-and-backgrounds.md, Prove the repeat, not the tile](../../skills/design/designing-assets/references/patterns-and-backgrounds.md#prove-the-repeat-not-the-tile), [patterns-and-backgrounds.md, Verify transparency and formats](../../skills/design/designing-assets/references/patterns-and-backgrounds.md#verify-transparency-and-formats) | Not yet measured |
| R8 | designing-assets tests meaningful graphics and functional icons for contrast, text alternatives and recognition, gives decoration an empty alternative, and leaves the accessible name of a functional icon to the control that holds it. | [Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable), [icons-and-svg.md, Handle accessibility and trust at the consumer boundary](../../skills/design/designing-assets/references/icons-and-svg.md#handle-accessibility-and-trust-at-the-consumer-boundary) | Not yet measured |
| R9 | designing-assets renders each SVG in its destination, checks its `viewBox`, geometry, theming and IDs for unwanted raster content and active external behavior, and treats uploaded or third-party SVG as active content. | [Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable), [icons-and-svg.md, Construct and inspect SVG deliberately](../../skills/design/designing-assets/references/icons-and-svg.md#construct-and-inspect-svg-deliberately), [icons-and-svg.md, Handle accessibility and trust at the consumer boundary](../../skills/design/designing-assets/references/icons-and-svg.md#handle-accessibility-and-trust-at-the-consumer-boundary) | Not yet measured |
| R10 | designing-assets records the source, prompt or construction decisions, references and their rights, model and version, human edits, editable master, exports and usage constraints, and delivers the editable master apart from the optimized exports. | [Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable), [patterns-and-backgrounds.md, Package the handoff](../../skills/design/designing-assets/references/patterns-and-backgrounds.md#package-the-handoff) | Not yet measured |
| R11 | designing-assets searches similar names and designs in the relevant markets and gets accountable human or legal clearance before consequential brand adoption. | [Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable), [logos-and-brand-systems.md, Clear rights before adoption](../../skills/design/designing-assets/references/logos-and-brand-systems.md#clear-rights-before-adoption) | Not yet measured |
| R12 | designing-assets loads for logos, brand marks, icon families, SVGs, illustrations, backgrounds, textures, patterns and custom shapes, and stays out of page layout, interaction design and game sprites, tiles, animation sheets and atlases. | [SKILL.md description](../../skills/design/designing-assets/SKILL.md) | Not yet measured |

## Protected requirements

designing-assets protects four requirements: an accessibility rule, a security rule, a rights guard
and a trap the skill teaches.

- **R8, accessible graphics.** The Validate section requires contrast, text alternatives and
  recognition for meaningful graphics, and icons-and-svg.md gives the rule that the button or link
  owns a functional icon's accessible name.
- **R9, untrusted SVG.** icons-and-svg.md gives the rule: uploaded or third-party SVG is active
  content, so its file type and size are validated, unsupported constructs are sanitized or
  rejected, and an inert image context is preferred.
- **R11, clearance before adoption.** Validate the actual deliverable gives the reason: "Original" in a
  prompt is not evidence of ownership, copyrightability or trademark availability.
- **R6, no generated lettering.** prompting-and-iteration.md gives the reason: generated pixels are
  not controlled typography, so exact copy comes back misspelled or unstable.

## Benchmark history

designing-assets' results are listed in
[Benchmark history](../reports/benchmarks.md#designing-assets); no benchmark has been recorded, and
the catalog holds no benchmark cases for the skill.[^status]

## Known gaps

designing-assets has never been measured: every requirement, R1 to R12, is marked Not yet
measured, because the catalog holds no benchmark cases and no result for the skill.[^status]

[^description]: [SKILL.md, description](../../skills/design/designing-assets/SKILL.md) loads the skill
    for logos, brand marks, icon families, SVGs, illustrations, backgrounds, textures, patterns and
    custom shapes, and declines page layout, interaction design and game sprites, tiles, animation
    sheets and atlases.
[^opening]: [SKILL.md, opening](../../skills/design/designing-assets/SKILL.md#creating-design-assets)
    treats a generated image as a candidate, gives the consuming page and interaction to UI design,
    and keeps the brief, concept, construction, family, export and proof.
[^build]: [SKILL.md, Build systems, not isolated samples](../../skills/design/designing-assets/SKILL.md#build-systems-not-isolated-samples)
    warns that a locally attractive icon can be globally inconsistent, that SVG preserves geometry
    and not legibility, and that generated lettering must never ship.
[^ground]: [SKILL.md, Ground the asset before making it](../../skills/design/designing-assets/SKILL.md#ground-the-asset-before-making-it)
    inspects the existing brand and surfaces, then writes the asset contract and the visual grammar.
[^medium]: [SKILL.md, Choose the medium before the tool](../../skills/design/designing-assets/SKILL.md#choose-the-medium-before-the-tool)
    assigns raster, vector or a hybrid by the asset's job.
[^validate]: [SKILL.md, Validate the actual deliverable](../../skills/design/designing-assets/SKILL.md#validate-the-actual-deliverable)
    inspects the master and every export and records sources, rights, edits and exports.
[^svg-trust]: [icons-and-svg.md, Handle accessibility and trust at the consumer boundary](../../skills/design/designing-assets/references/icons-and-svg.md#handle-accessibility-and-trust-at-the-consumer-boundary)
    leaves the exact sanitizer and content policy to the consuming stack's security guidance.
[^rights]: [logos-and-brand-systems.md, Clear rights before adoption](../../skills/design/designing-assets/references/logos-and-brand-systems.md#clear-rights-before-adoption)
    escalates consequential identity decisions to an accountable human or qualified legal reviewer
    and says the workflow is not legal advice.
[^ui-ux]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for web UI
    and UX, including pages, components and interaction states, and declines standalone image and
    asset production.
[^game-art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) loads for production
    2D game art such as sprites, tiles, animation sheets and atlases.
[^character]: [directing-character-images' SKILL.md](../../skills/media/directing-character-images/SKILL.md)
    loads for AI images of a recurring character and declines logos, icons, illustrations and
    textures.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports designing-assets as
    `never`, the status of a skill with no result under `bench/results/<name>/`, and the catalog has
    no `bench/designing-assets/` folder of cases.
