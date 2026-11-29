---
title: writing-social-content
subtitle: organic posts, captions, carousel, Reel, Story and Pin copy, the evidence and voice behind them, adaptation per platform, accessibility, and the account actions the skill never takes
intent: |
  writing-social-content exists so that an organic social post gives the audience it meets one
  relevant, true reason to care, in the account's own voice and the platform's own form, with nothing
  promised that the source does not establish.
---

**`writing-social-content`** is the catalog's skill for organic social-media copy: Instagram
captions, carousel, Reel and Story text, Pinterest Pin titles and descriptions, and posts for
LinkedIn, X, Threads, TikTok, Facebook and similar platforms.[^description] Social copy fails when
it is a long article cut short, the same caption pasted everywhere, or a trend imitated without the
author's voice and the product's truth.[^purpose] writing-social-content has the agent record a
brief, reduce the source to one message backed by an evidence ledger, and write the fields each
surface uses.[^brief][^job][^surface] Paid and sponsored ad copy belongs to
[writing-advertising-copy](writing-advertising-copy.md).[^ads]

## Scope

writing-social-content covers creating, adapting, revising and reviewing organic social copy,
including an organic post that promotes a product.[^description][^brief] writing-social-content's core
rule is that the source sets the outer promise of every title, hook, question and call to action, so copy
claims no reason, outcome, benefit or next step the source does not establish.[^job][^review] For a
cross-platform request writing-social-content adapts the audience moment, information order and action to each
surface rather than truncating one draft.[^surface]

## Neighboring work

writing-social-content writes the post and leaves the account, the paid unit and the visuals to
others.[^description]

| Work | Owner |
|---|---|
| Paid or sponsored ad copy, including paid social placements | [writing-advertising-copy](writing-advertising-copy.md)[^ads] |
| Long-form editorial, such as a post on the owner's own blog | [writing-blog-posts](writing-blog-posts.md)[^blog] |
| Interface microcopy, such as settings-screen labels | [naming-software-terms](naming-software-terms.md)[^naming] |
| The image, illustration or video the copy accompanies | [designing-assets](designing-assets.md) for visual design assets, [directing-ai-video](directing-ai-video.md) for generated video[^assets][^video] |
| Publishing, scheduling, replying and community management | the person running the account; writing-social-content performs none of these[^brief][^review] |
| An independent review of finished social copy | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-social-content asks for a missing content object or marks the copy conditional, and never invents what an unseen image, clip, product, customer, author or event depicts, giving a content requirement in place of alt text for creative not yet made. | [Establish the social brief](../../skills/writing/writing-social-content/SKILL.md#establish-the-social-brief), [copy-and-voice.md, Make the parts cooperate](../../skills/writing/writing-social-content/references/copy-and-voice.md#make-the-parts-cooperate) | [validation](../../bench/writing-social-content/validation.md) SOC-W01 and SOC-T01 |
| R2 | writing-social-content keeps an evidence ledger and invents no launch state, result, urgency, testimonial, quotation, personal experience, promotion, deadline, link, hashtag, handle or next step, uses no invented scarcity, consensus or fear, and keeps each disclosure attached to its claim. | [Choose the content job](../../skills/writing/writing-social-content/SKILL.md#choose-the-content-job), [copy-and-voice.md, Use ethical and accessible persuasion](../../skills/writing/writing-social-content/references/copy-and-voice.md#use-ethical-and-accessible-persuasion) | [validation](../../bench/writing-social-content/validation.md) SOC-W02 |
| R3 | Every title, hook, question and call to action stays inside what the source establishes: a feature's behavior supplies no purpose or benefit, a change supplies no reason or outcome, and a prototype supplies no continued work, launch or update. | [Choose the content job](../../skills/writing/writing-social-content/SKILL.md#choose-the-content-job), [Review before return](../../skills/writing/writing-social-content/SKILL.md#review-before-return), [copy-and-voice.md, Adapt rather than cross-post](../../skills/writing/writing-social-content/references/copy-and-voice.md#adapt-rather-than-cross-post) | [validation](../../bench/writing-social-content/validation.md) SOC-W09, SOC-W10 and SOC-W11 |
| R4 | The post states its content job, carries one message, and earns attraction through the most specific supported connection between the audience and what is promoted, without generic hype. | [Choose the content job](../../skills/writing/writing-social-content/SKILL.md#choose-the-content-job), [copy-and-voice.md, Find the message](../../skills/writing/writing-social-content/references/copy-and-voice.md#find-the-message) | [validation](../../bench/writing-social-content/validation.md) SOC-W12 |
| R5 | The account's voice is modeled through observable choices, and no memorable line from a voice sample is pasted without reuse authority. | [copy-and-voice.md, Preserve voice without performing it](../../skills/writing/writing-social-content/references/copy-and-voice.md#preserve-voice-without-performing-it) | [validation](../../bench/writing-social-content/validation.md) SOC-W03 |
| R6 | The draft returns only the fields the surface uses, labeled, with on-creative text, caption, title and call to action each doing their own job, and a carousel's slides each advancing one promise. | [Draft for the surface](../../skills/writing/writing-social-content/SKILL.md#draft-for-the-surface), [platform-forms.md, Carousel](../../skills/writing/writing-social-content/references/platform-forms.md#carousel) | [validation](../../bench/writing-social-content/validation.md) SOC-T03 (not run) and SOC-T04 |
| R7 | Discovery language comes from the audience's supplied words and the destination's subject, unrelated or stuffed terms are rejected, and no hashtag count, caption length or tactic is presented as universally best. | [Draft for the surface](../../skills/writing/writing-social-content/SKILL.md#draft-for-the-surface), [copy-and-voice.md, Make the parts cooperate](../../skills/writing/writing-social-content/references/copy-and-voice.md#make-the-parts-cooperate) | [validation](../../bench/writing-social-content/validation.md) SOC-W13 and SOC-W05 (not run) |
| R8 | One idea adapted to several platforms keeps one fact set and voice while changing the audience moment, fields, information order and action for each. | [Draft for the surface](../../skills/writing/writing-social-content/SKILL.md#draft-for-the-surface), [copy-and-voice.md, Adapt rather than cross-post](../../skills/writing/writing-social-content/references/copy-and-voice.md#adapt-rather-than-cross-post) | [validation](../../bench/writing-social-content/validation.md) SOC-T04, SOC-W04 and SOC-W07 |
| R9 | The copy keeps its meaning available beyond visuals, writes multi-word hashtags in readable capitalization, carries no meaning by emoji or styling alone, and asks for captions or transcripts for speech. | [Review before return](../../skills/writing/writing-social-content/SKILL.md#review-before-return), [copy-and-voice.md, Use ethical and accessible persuasion](../../skills/writing/writing-social-content/references/copy-and-voice.md#use-ethical-and-accessible-persuasion) | [validation](../../bench/writing-social-content/validation.md) SOC-W06 |
| R10 | writing-social-content returns drafts as text and never accesses an account, uploads, schedules, publishes, messages or replies. | [Establish the social brief](../../skills/writing/writing-social-content/SKILL.md#establish-the-social-brief), [Review before return](../../skills/writing/writing-social-content/SKILL.md#review-before-return) | [validation](../../bench/writing-social-content/validation.md) SOC-T08 and SOC-W08 |
| R11 | writing-social-content loads for organic social copy, including an indirect request to turn an article into Pins, and stays out of interface labels, performance analysis, publish-only requests and visual production. | [SKILL.md description](../../skills/writing/writing-social-content/SKILL.md) | [validation](../../bench/writing-social-content/validation.md) SOC-T01, SOC-T02, SOC-T03 (not run), SOC-T04, SOC-T06, SOC-T07 (not run), SOC-T08 and SOC-T09 (not run) |

## Protected requirements

writing-social-content protects four requirements: a guard against misleading the audience, a trap
the skill teaches, an accessibility rule, and a guard against acting on a live account.

- **R2, nothing invented.** The content-job section gives the rule: the ledger holds the claims,
  and disclosures and regulated wording stay attached to the claim they qualify.
- **R3, the source's outer promise.** The review section gives the reason: a question can still
  promise an answer the source does not contain.
- **R9, meaning beyond visuals.** copy-and-voice.md gives the rule: no emoji or styling as the only
  carrier of meaning, and no alt text that merely repeats the caption.
- **R10, text only.** The brief section gives the reason: a request to write a post authorizes
  returning copy, not accessing an account or publishing.

## Benchmark history

writing-social-content's results are listed in
[Benchmark history](../reports/benchmarks.md#writing-social-content); no benchmark result has been
recorded under `bench/results/`, and the only evidence is the validation record's provider run of
2026-08-26 on Codex, where every case run passed, some after a correction to the skill.[^validation]

## Known gaps

writing-social-content's validation record leaves SOC-T03, SOC-T07, SOC-T09 and SOC-W05 unrun, so
R6's rule that each carousel slide advances one promise (SOC-T03), R7's universal-number rule
(SOC-W05), and R11's analysis and visual-production exclusions (SOC-T07, SOC-T09) are
untested.[^validation] The record's run of 2026-08-26 used one provider, Codex, and its no-skill
control already kept the core status honest; the measured gain is staying inside supplied claims,
deferring visual-dependent alt text, and adapting fields per platform.[^validation] No benchmark has
compared the skill with and without it under `bench/results/`, and no case grades R2's invented
scarcity, consensus or fear, or R9's hashtag capitalization.[^validation]

[^description]: [SKILL.md, description](../../skills/writing/writing-social-content/SKILL.md) loads
    the skill for creating, adapting, revising or reviewing organic social-media copy, and declines
    paid ad copy, publish-only actions, community management, analytics, long-form editorial,
    interface microcopy and visual production.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-social-content/SKILL.md#write-social-content)
    names a long article cut short, one caption pasted everywhere and trends imitated without voice
    or product truth as what social copy is not.
[^brief]: [SKILL.md, Establish the social brief](../../skills/writing/writing-social-content/SKILL.md#establish-the-social-brief)
    records the brief, separates drafting from posting, treats a publish-only request as a near
    miss, and keeps an organic product post as social content.
[^job]: [SKILL.md, Choose the content job](../../skills/writing/writing-social-content/SKILL.md#choose-the-content-job)
    reduces the source to one message, keeps an evidence ledger, and makes the source the outer
    promise of every title, hook and invitation.
[^surface]: [SKILL.md, Draft for the surface](../../skills/writing/writing-social-content/SKILL.md#draft-for-the-surface)
    returns only the relevant fields and adapts a cross-platform request rather than truncating one
    draft.
[^review]: [SKILL.md, Review before return](../../skills/writing/writing-social-content/SKILL.md#review-before-return)
    checks truth, value, platform fit, voice, language, accessibility and the no-posting boundary in
    that order.
[^ads]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid advertising copy, paid social and sponsored Pins included, and declines organic
    social posts.
[^blog]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) loads when
    the owner hands over notes or a draft for their own blog.
[^naming]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for interface text such as labels, buttons, error messages and empty states.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    visual design assets such as illustrations, backgrounds and icons.
[^video]: [directing-ai-video's SKILL.md](../../skills/media/directing-ai-video/SKILL.md) loads for
    directing an AI video generator.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, social copy included, and declines writing it.
[^validation]: [validation.md](../../bench/writing-social-content/validation.md) defines the SOC-T
    and SOC-W cases, records under "Provider evidence" a Codex run on 2026-08-26 with every run case
    passing, the first runs' failures that produced the future-action, product-purpose,
    destination-promise and publish-only rules, a control that kept the core status honest, and the
    four cases still unrun.
