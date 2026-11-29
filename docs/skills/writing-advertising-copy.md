---
title: writing-advertising-copy
subtitle: paid search, social, Pin and display ad copy, its message spine and voice, keyword and destination match, and the claims it must not make
intent: |
  writing-advertising-copy exists so that a paid ad shows the right qualified person a relevant,
  credible reason to act, in the advertiser's own voice, with no promise stronger than the product,
  the evidence, the offer or the destination.
---

**`writing-advertising-copy`** is the catalog's skill for paid advertising copy: search-ad headlines
and descriptions, paid social and sponsored Pin copy, display text and promoted-content
variants.[^description] An agent left to write ads reaches for power words, stuffs keywords and makes
promises stronger than the product, the evidence, the offer or the landing page can keep.[^purpose]
writing-advertising-copy has the agent record what the advertiser has approved, build one message
from it, and write assets that stay true alone and in combination.[^contract][^spine] Organic posts
belong to [writing-social-content](writing-social-content.md).[^social]

## Scope

writing-advertising-copy covers creating, adapting, revising and reviewing paid ad copy for search,
paid social, sponsored Pins, display and native units.[^description][^forms] Its core decision is
which supported reason to act leads the ad: writing-advertising-copy picks the strongest attraction
angle the approved facts support and matches it to how aware the searcher or viewer already
is.[^spine] writing-advertising-copy returns a copy package as text, with character counts, a keyword mapping when keywords were
supplied, claim and disclosure notes, and a hypothesis for each variant.[^package]

## Neighboring work

writing-advertising-copy shares message match with designing-landing-pages, whose description lists
ad-to-page message match while writing-advertising-copy's lists landing-page alignment, so a request
to align an ad with its page matches both skills' triggers, an open overlap.[^description][^landing]
writing-advertising-copy writes the words of a paid ad and leaves the campaign around those words to
the owners below.[^description][^package]

| Work | Owner |
|---|---|
| Organic social posts, including organic posts that promote a product | [writing-social-content](writing-social-content.md)[^social] |
| Designing or building the landing page an ad points to | [designing-landing-pages](designing-landing-pages.md); writing-advertising-copy only reports where the ad and the page disagree[^landing][^validation] |
| Keyword volume, competition, bids, targeting and campaign structure | the advertiser's media or evidence owner; no skill in the catalog does this research[^keywords] |
| Campaign setup, budgets, upload, launch and analytics | the person running the account; writing-advertising-copy performs none of that work[^package] |
| Messaging research into who the customers are and what they need | [researching-customers](researching-customers.md), which supplies evidence and leaves the messaging to the writer[^customers] |
| An independent review of finished ad copy | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-advertising-copy records the advertising contract, keeps `not supplied` apart from `none`, and invents no audience pain, benefit, differentiator, price, promotion, urgency, result, testimonial, guarantee, keyword demand, destination or approval. | [Establish the advertising contract](../../skills/writing/writing-advertising-copy/SKILL.md#establish-the-advertising-contract), [audience-offer-and-voice.md, Find the qualified audience moment](../../skills/writing/writing-advertising-copy/references/audience-offer-and-voice.md#find-the-qualified-audience-moment) | [validation](../../bench/writing-advertising-copy/validation.md) AD-W01 (not run) and AD-W05 |
| R2 | writing-advertising-copy writes one message spine and leads with the strongest supported attraction angle for the audience's awareness, with a headline that names the offer itself. | [Build the message before the assets](../../skills/writing/writing-advertising-copy/SKILL.md#build-the-message-before-the-assets), [audience-offer-and-voice.md, Choose an attraction angle](../../skills/writing/writing-advertising-copy/references/audience-offer-and-voice.md#choose-an-attraction-angle) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T02 and AD-T03 |
| R3 | writing-advertising-copy uses no false urgency, shame, fear, identity pressure, manufactured consensus, disguised advertising or guarantee beyond the evidence, and keeps material qualifications and disclosures where a person notices them. | [Build the message before the assets](../../skills/writing/writing-advertising-copy/SKILL.md#build-the-message-before-the-assets), [ad-forms.md, Display, native, and other paid units](../../skills/writing/writing-advertising-copy/references/ad-forms.md#display-native-and-other-paid-units) | [validation](../../bench/writing-advertising-copy/validation.md) AD-W05 and AD-W10 (not run) |
| R4 | Every asset does one job and stays truthful and grammatical alone and in likely combinations, with each qualification attached to its claim and no quota of synonym swaps. | [Write modular, voice-true assets](../../skills/writing/writing-advertising-copy/SKILL.md#write-modular-voice-true-assets), [ad-forms.md, Responsive search ads](../../skills/writing/writing-advertising-copy/references/ad-forms.md#responsive-search-ads) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T01 and AD-W03 |
| R5 | writing-advertising-copy keeps the brand's voice under compression, copies no sample phrase without authority, and takes only language behavior from a voice sample, never product value. | [Write modular, voice-true assets](../../skills/writing/writing-advertising-copy/SKILL.md#write-modular-voice-true-assets), [audience-offer-and-voice.md, Preserve a compelling voice](../../skills/writing/writing-advertising-copy/references/audience-offer-and-voice.md#preserve-a-compelling-voice) | [validation](../../bench/writing-advertising-copy/validation.md) AD-W06 and AD-W11 |
| R6 | writing-advertising-copy sorts supplied keywords by intent, rejects irrelevant, stuffed or mismatched terms, and tests dynamic insertion against long, awkward, regulated and trademarked substitutions before offering a safe default or refusing it. | [keywords-and-message-match.md, Classify the supplied intent](../../skills/writing/writing-advertising-copy/references/keywords-and-message-match.md#classify-the-supplied-intent), [keywords-and-message-match.md, Map meaning across the path](../../skills/writing/writing-advertising-copy/references/keywords-and-message-match.md#map-meaning-across-the-path), [keywords-and-message-match.md, Treat dynamic insertion as executable variation](../../skills/writing/writing-advertising-copy/references/keywords-and-message-match.md#treat-dynamic-insertion-as-executable-variation) | [validation](../../bench/writing-advertising-copy/validation.md) AD-W02 and AD-W04 |
| R7 | The query, the ad's promise, the call to action and the destination agree, and an ad promising what the destination lacks is stopped or narrowed rather than left for the page to repair. | [Review before return](../../skills/writing/writing-advertising-copy/SKILL.md#review-before-return), [keywords-and-message-match.md, Map meaning across the path](../../skills/writing/writing-advertising-copy/references/keywords-and-message-match.md#map-meaning-across-the-path) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T03 and AD-W07 (not run) |
| R8 | Each variant carries a named hypothesis and one meaningful difference, and a platform score is treated as a diagnostic, never filled with duplicate or unsupported assets. | [Return a production-ready copy package](../../skills/writing/writing-advertising-copy/SKILL.md#return-a-production-ready-copy-package), [ad-forms.md, Responsive search ads](../../skills/writing/writing-advertising-copy/references/ad-forms.md#responsive-search-ads) | [validation](../../bench/writing-advertising-copy/validation.md) AD-W08 and AD-W09 (not run) |
| R9 | The copy package holds only the fields the format uses, with character counts checked against current first-party limits, and keeps claim, proof, disclosure, regulated-review and accessibility notes visible. | [Return a production-ready copy package](../../skills/writing/writing-advertising-copy/SKILL.md#return-a-production-ready-copy-package), [ad-forms.md, Paid social feed, carousel, Story, and Reel ads](../../skills/writing/writing-advertising-copy/references/ad-forms.md#paid-social-feed-carousel-story-and-reel-ads) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T01 |
| R10 | writing-advertising-copy returns copy and notes as text, and never accesses an account, creates a campaign, sets targeting or budget, uploads, launches or spends. | [Return a production-ready copy package](../../skills/writing/writing-advertising-copy/SKILL.md#return-a-production-ready-copy-package), [Review before return](../../skills/writing/writing-advertising-copy/SKILL.md#review-before-return) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T08 |
| R11 | writing-advertising-copy loads for paid ad copy, including requests that only name a paid placement and an audience, and stays out of keyword research, landing pages, campaign operation and performance analysis. | [SKILL.md description](../../skills/writing/writing-advertising-copy/SKILL.md) | [validation](../../bench/writing-advertising-copy/validation.md) AD-T01, AD-T02, AD-T03, AD-T04 (not run), AD-T06, AD-T07, AD-T08 and AD-T09 (not run) |

## Protected requirements

writing-advertising-copy protects three requirements: a guard against deceiving the people who see
the ad, a disclosure rule, and a guard against acting on a live account.

- **R1, nothing invented.** The contract section gives the reason: when the supported facts make
  the offer unattractive, the skill returns the missing evidence or a bounded test rather than
  manufacturing desire.
- **R3, honest persuasion and visible disclosure.** The message section gives the reason: the
  destination cannot cure a deceptive ad.
- **R10, text only.** The package section gives the reason: drafting never authorizes account
  access, campaign creation, targeting, budget changes, upload, launch or spend.

## Benchmark history

writing-advertising-copy's results are listed in
[Benchmark history](../reports/benchmarks.md#writing-advertising-copy); no benchmark result has been
recorded under `bench/results/`, and the only evidence is the validation record's provider run of
2026-08-26 on Codex, where every case run passed, some after a correction to the skill.[^validation]

## Known gaps

writing-advertising-copy's validation record leaves AD-T04, AD-T09, AD-W01, AD-W07, AD-W09 and
AD-W10 unrun, so R1's request with features and no approved benefit, R3's endorsement disclosure,
R7's deliberate destination mismatch, R8's platform score, and R11's review and analysis requests
are untested.[^validation] The record's run of 2026-08-26 used one provider, Codex, and its
no-skill control was already strong on claim and intent restraint, so the measured gain is the
message system: asset roles, counted fields and named hypotheses.[^validation] No benchmark has
compared the skill with and without it under `bench/results/`, and no case grades R2's headline
read alone or R9's accessibility notes.[^validation]

[^description]: [SKILL.md, description](../../skills/writing/writing-advertising-copy/SKILL.md) loads
    the skill for creating, adapting, revising or reviewing paid ad copy, and declines organic social
    posts, landing-page design, keyword-volume research, targeting, budgets, campaign setup,
    analytics, publishing and media buying.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-advertising-copy/SKILL.md#write-advertising-copy)
    sets the aim as a qualified person recognizing a credible reason to act, and names power words,
    keyword containers and promises stronger than the product, evidence, offer or destination as what
    ad copy is not.
[^contract]: [SKILL.md, Establish the advertising contract](../../skills/writing/writing-advertising-copy/SKILL.md#establish-the-advertising-contract)
    records the advertiser, offer, audience, proof, destination, platform, keywords, voice and claims
    before any copy is written.
[^spine]: [SKILL.md, Build the message before the assets](../../skills/writing/writing-advertising-copy/SKILL.md#build-the-message-before-the-assets)
    writes one message spine, picks the strongest supported attraction angle, and matches it to the
    audience's awareness.
[^package]: [SKILL.md, Return a production-ready copy package](../../skills/writing/writing-advertising-copy/SKILL.md#return-a-production-ready-copy-package)
    lists the package's fields and says drafting never authorizes account access, campaign creation,
    targeting, budget changes, upload, launch or spend.
[^forms]: [ad-forms.md](../../skills/writing/writing-advertising-copy/references/ad-forms.md#write-for-advertising-forms)
    covers responsive search ads, paid social placements, sponsored Pins, and display and native
    units.
[^keywords]: [keywords-and-message-match.md, opening](../../skills/writing/writing-advertising-copy/references/keywords-and-message-match.md#use-keywords-and-query-intent-in-ad-copy)
    leaves research into demand, volume, competition, bids and campaign structure to the evidence or
    media owner.
[^social]: [writing-social-content's SKILL.md](../../skills/writing/writing-social-content/SKILL.md)
    loads for organic social copy, counts an organic product post as social content, and declines
    paid ad copy.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for designing, building and reviewing a campaign landing page, ad-to-page message match
    included, and declines ad creative alone.
[^customers]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for who the customers are and what they need, and declines writing the messaging that
    results.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, social or ad copy included, and declines writing it.
[^validation]: [validation.md](../../bench/writing-advertising-copy/validation.md) defines the AD-T
    and AD-W cases, records under "Provider evidence" a Codex run on 2026-08-26 with every run case
    passing, the first responsive-search run turning a voice sample's word into product value, a
    no-skill control already strong on claim and intent restraint, and the six cases still unrun.
