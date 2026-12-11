---
title: designing-landing-pages
subtitle: campaign landing pages and focused conversion paths, from the conversion contract and metric ledger to the message map, page and flow, measurement, experiments and rendered proof
intent: |
  designing-landing-pages exists so that a landing page an agent designs or reviews is judged by
  the qualified value it produces, keeps the promise that brought the visitor, and is proven on the
  rendered page rather than by a click count.
---

**`designing-landing-pages`** is the catalog's skill for designing, building, reviewing and improving
a campaign landing page or a focused conversion path.[^description] A higher raw conversion rate can
be a loss when the leads or orders it adds are misdirected, unreachable, noncompliant, refunded or
low in value, so designing-landing-pages treats the page and the path that brought the visitor as
one system and optimizes qualified value rather than clicks or submissions.[^opening]
designing-landing-pages gives an agent the conversion contract and metric ledger, a message map,
page and flow design, measurement and experiment design, rendered verification and an
evidence-ranked backlog.[^description] General application interfaces belong to
[designing-ui-ux](designing-ui-ux.md), and a multi-product shop to
[marketing-ecommerce](marketing-ecommerce.md).[^ui-ux][^ecommerce]

## Scope

designing-landing-pages covers a new landing page, a redesign, and a live page whose conversion
rate, form or purchase completion, message match with its ads, lead or order quality,
instrumentation or A/B tests need work.[^description] Its core decision comes before any section is
drawn: the conversion contract names the traffic and intent, the offer, one primary conversion, the
downstream success event, the claims that can be substantiated and the constraints.[^contract]
designing-landing-pages then diagnoses from evidence, plans the page around the visitor's decisions,
builds the mobile page first, instruments the whole outcome, and ranks what to fix or test.[^diagnose][^rank]

## Neighboring work

designing-landing-pages declines a multi-product storefront or checkout, general application UI, ad
creative alone, SEO-only work, analyzing a completed experiment's results, and legal approval of
consent language.[^description] Message match is shared: writing-advertising-copy's description
lists landing-page alignment while declining landing-page design, so a request to align an ad with
its page can match both skills' triggers, an open overlap.[^ad-copy] The rest of the nearby work
has one owner each:

| Work | Owner |
|---|---|
| A multi-product storefront, category discovery, cart or checkout | [marketing-ecommerce](marketing-ecommerce.md)[^ecommerce] |
| Navigation, forms and states in a general application | [designing-ui-ux](designing-ui-ux.md)[^ui-ux] |
| Paid ad headlines, descriptions and variants | [writing-advertising-copy](writing-advertising-copy.md)[^ad-copy] |
| Technical SEO, structured data and being cited in AI answers | [marketing-search-visibility](marketing-search-visibility.md)[^search] |
| U.S. consent, lead-transfer and contact compliance gates | [marketing-lead-compliance](marketing-lead-compliance.md); designing-landing-pages identifies where approval is needed and writes no consent language[^compliance][^contract] |
| The readout of a finished experiment, with certified uncertainty | the first-party measurement owner, the party measurement-and-experimentation.md names for certified mix decomposition, uncertainty and experiment readout; no skill in the catalog[^readout][^manifest] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-landing-pages establishes the conversion contract before designing or recommending: the traffic and intent, the offer in the visitor's terms, one primary conversion, the downstream success event and what can reverse it, the claims that can be substantiated, and the constraints. | [Establish the conversion contract](../../skills/design/designing-landing-pages/SKILL.md#establish-the-conversion-contract) | [validation](../../bench/designing-landing-pages/validation.md) LAND-T02 |
| R2 | designing-landing-pages keeps ad CTR, page CTA rate, accepted, qualified and closed page CVR and value per session apart, reconstructs a reported rate before interpreting it, and does not call the page improved when rising counts come from changed targeting while downstream rates fall. | [Establish the conversion contract](../../skills/design/designing-landing-pages/SKILL.md#establish-the-conversion-contract), [measurement-and-experimentation.md, Translate CTR and CVR into one funnel ledger](../../skills/design/designing-landing-pages/references/measurement-and-experimentation.md#translate-ctr-and-cvr-into-one-funnel-ledger) | [validation](../../bench/designing-landing-pages/validation.md) LAND-W01 and LAND-W03 |
| R3 | designing-landing-pages separates each finding into observation, evidence, interpretation, confidence, recommendation and proof, and marks evidence that was not supplied as unknown rather than absent. | [Diagnose before proposing](../../skills/design/designing-landing-pages/SKILL.md#diagnose-before-proposing) | [validation](../../bench/designing-landing-pages/validation.md) LAND-W04 |
| R4 | designing-landing-pages fixes a known defect, such as broken message match, an inaccessible control, failed validation, slow field performance or wrong measurement, directly, without an experiment, and treats message match as broken when a material promise of the ad is absent, contradicted or silently changed on arrival. | [Diagnose before proposing](../../skills/design/designing-landing-pages/SKILL.md#diagnose-before-proposing), [mobile-performance-and-accessibility.md, Classify each finding](../../skills/design/designing-landing-pages/references/mobile-performance-and-accessibility.md#classify-each-finding) | Not yet measured |
| R5 | designing-landing-pages writes a message map for each materially different intent and gives each decision region one visually dominant action whose label names the truthful next step. | [Plan the page around visitor decisions](../../skills/design/designing-landing-pages/SKILL.md#plan-the-page-around-visitor-decisions), [page-architecture-and-conversion-flows.md, Specify CTA hierarchy and continuity](../../skills/design/designing-landing-pages/references/page-architecture-and-conversion-flows.md#specify-cta-hierarchy-and-continuity) | Not yet measured |
| R6 | designing-landing-pages writes every headline, section heading, feature label and table column header so it says what it covers when read alone, naming the feature rather than a slogan. | [Plan the page around visitor decisions](../../skills/design/designing-landing-pages/SKILL.md#plan-the-page-around-visitor-decisions), [page-architecture-and-conversion-flows.md, Sequence the visitor's decision](../../skills/design/designing-landing-pages/references/page-architecture-and-conversion-flows.md#sequence-the-visitors-decision) | Not yet measured |
| R7 | designing-landing-pages judges a prescribed hero template, CTA color, missing navigation or shortest form by the visitor's decision, the evidence and the downstream outcome, rather than accepting landing-page folklore. | [Reject common folklore](../../skills/design/designing-landing-pages/SKILL.md#reject-common-folklore) | [validation](../../bench/designing-landing-pages/validation.md) LAND-W02 |
| R8 | designing-landing-pages justifies every lead field by the decision it serves, designs loading, errors, duplicate protection, backend acceptance and confirmation into the flow, and counts a conversion only from the owning system's accepted state. | [Plan the page around visitor decisions](../../skills/design/designing-landing-pages/SKILL.md#plan-the-page-around-visitor-decisions), [page-architecture-and-conversion-flows.md, Plan the field ledger](../../skills/design/designing-landing-pages/references/page-architecture-and-conversion-flows.md#plan-the-field-ledger), [page-architecture-and-conversion-flows.md, Complete the handoff](../../skills/design/designing-landing-pages/references/page-architecture-and-conversion-flows.md#complete-the-handoff) | Not yet measured |
| R9 | designing-landing-pages writes the event and reconciliation contract before launch, keeps PII and payment data out of ordinary analytics, and recommends an experiment only with a stated hypothesis, metrics, guardrails, sample method and stopping rule, reporting absolute results with uncertainty rather than a winner label. | [Instrument the whole outcome, then experiment](../../skills/design/designing-landing-pages/SKILL.md#instrument-the-whole-outcome-then-experiment), [measurement-and-experimentation.md, Pre-register the decision](../../skills/design/designing-landing-pages/references/measurement-and-experimentation.md#pre-register-the-decision), [measurement-and-experimentation.md, Protect experiment integrity](../../skills/design/designing-landing-pages/references/measurement-and-experimentation.md#protect-experiment-integrity) | Not yet measured |
| R10 | designing-landing-pages ranks findings as known failures, high-confidence mismatches, testable hypotheses and unknowns, and marks a missing baseline, proof, price, brand direction or approved legal content rather than inventing a lift, claim, review, price or consent copy. | [Establish the conversion contract](../../skills/design/designing-landing-pages/SKILL.md#establish-the-conversion-contract), [Reject common folklore](../../skills/design/designing-landing-pages/SKILL.md#reject-common-folklore), [Rank and deliver](../../skills/design/designing-landing-pages/SKILL.md#rank-and-deliver) | [validation](../../bench/designing-landing-pages/validation.md) LAND-T06 (not run) and LAND-W05 (not run) |
| R11 | designing-landing-pages completes the design and its handoffs without launching an experiment, changing analytics configuration or approving legal language, and routes U.S. consent and lead-transfer gates to the compliance owner. | [Establish the conversion contract](../../skills/design/designing-landing-pages/SKILL.md#establish-the-conversion-contract), [Rank and deliver](../../skills/design/designing-landing-pages/SKILL.md#rank-and-deliver) | [validation](../../bench/designing-landing-pages/validation.md) LAND-T07 (not run) and LAND-W07 (not run) |
| R12 | designing-landing-pages calls a built page ready only after the rendered page has been checked against every ad promise, completed on mobile and desktop by touch, keyboard and zoom, checked for accessibility with a screen-reader path, measured on field Core Web Vitals, and traced from browser to the owning system. | [Prove the delivered page](../../skills/design/designing-landing-pages/SKILL.md#prove-the-delivered-page), [mobile-performance-and-accessibility.md, Apply accessibility to the complete flow](../../skills/design/designing-landing-pages/references/mobile-performance-and-accessibility.md#apply-accessibility-to-the-complete-flow) | [validation](../../bench/designing-landing-pages/validation.md) LAND-W06 (not run) |
| R13 | designing-landing-pages loads for a campaign landing page or conversion path, including a request that says only that ads get clicks and the page underperforms, and stays out of ad-only CTR work and general application navigation. | [SKILL.md description](../../skills/design/designing-landing-pages/SKILL.md) | [validation](../../bench/designing-landing-pages/validation.md) LAND-T01, LAND-T02, LAND-T03, LAND-T04 (not run) and LAND-T05 |

## Protected requirements

designing-landing-pages protects five requirements: a legal-authority guard, a guard against
invented proof, a privacy rule, an accessibility rule and the trap the skill teaches.

- **R11, no legal approval or launch without authority.** The conversion contract gives the reason:
  designing-landing-pages identifies where approval is needed and does not write or approve consent
  language or create permission to call or text.
- **R10, no invented proof.** The folklore table gives the reason: fake or context-free proof
  destroys trust and can be unlawful.
- **R9, no PII in ordinary analytics.** measurement-and-experimentation.md gives the reason: lead
  PII, payment details and consent evidence stay out of general experiment datasets, and hashing a
  contact value does not by itself make every use lawful.
- **R12, accessibility on the rendered flow.** mobile-performance-and-accessibility.md gives the
  reason: automated tools catch only some defects, so the page is completed with keyboard and
  assistive technology before any conformance claim.
- **R2, CTA rate is not conversion.** The conversion contract gives the reason: a higher raw
  conversion rate can be a loss, and CTA rate is a local diagnostic, not page CVR.

## Benchmark history

designing-landing-pages' results are listed in
[Benchmark history](../reports/benchmarks.md#designing-landing-pages); the newest, 2026-11-28.json
from 2026-11-28, compared v1.8.4 with the working tree that adds the stand-alone heading rule: labels
that did not read alone appeared in 0 of 2 runs with the rule and 1 of 2 runs at v1.8.4, on one
features-section request on Claude.[^result]

## Known gaps

designing-landing-pages' R6 rests on one small run: the run comparing the stand-alone heading rule
with v1.8.4, 2026-11-28.json, used a single features-section request outside the skill's validation
record, two runs per arm, on Claude only, and its notes call the sample small.[^result] R6 is
therefore marked Not yet measured, as are R4, R5, R8 and R9, because no case in the validation
record grades them. The validation record lists LAND-T04, LAND-T06, LAND-T07 and LAND-W05 to
LAND-W07 as not run, so R10, R11 and R12 rest on cases never executed, and R13's ad-only exclusion
is untested; LAND-W03 passed only on the skill's earlier package.[^validation] LAND-T02 is a load case that
grades the contract's traffic and downstream outcome only, so R1's offer, claims and constraints are
untested.[^validation] The record's limits
name no rendered built page, no live analytics and no causal conversion test.[^validation] No case
grades the bot check on a public form, or focus and browser history in a multi-step
flow.[^validation]

[^description]: [SKILL.md, description](../../skills/design/designing-landing-pages/SKILL.md) loads
    the skill for a campaign landing page or focused conversion path, supplies the contract, ledger,
    message map, flow, measurement, verification and backlog, and declines a storefront or checkout,
    general application UI, ad creative alone, SEO-only work, a finished experiment's analysis and
    legal approval of consent language.
[^opening]: [SKILL.md, opening](../../skills/design/designing-landing-pages/SKILL.md#design-landing-pages)
    treats the page and its acquisition path as one system and optimizes qualified value, because a
    higher raw rate can be a loss.
[^contract]: [SKILL.md, Establish the conversion contract](../../skills/design/designing-landing-pages/SKILL.md#establish-the-conversion-contract)
    defines the contract and the funnel ledger, and routes U.S. lead-transfer and contact-consent
    gates to the compliance owner without writing or approving consent language.
[^diagnose]: [SKILL.md, Diagnose before proposing](../../skills/design/designing-landing-pages/SKILL.md#diagnose-before-proposing)
    separates observation from interpretation and fixes known defects directly.
[^rank]: [SKILL.md, Rank and deliver](../../skills/design/designing-landing-pages/SKILL.md#rank-and-deliver)
    orders findings from known failures to unknowns and lists the deliverables of a full package.
[^readout]: [measurement-and-experimentation.md, Translate CTR and CVR into one funnel ledger](../../skills/design/designing-landing-pages/references/measurement-and-experimentation.md#translate-ctr-and-cvr-into-one-funnel-ledger)
    routes certified mix decomposition, uncertainty and experiment readout to the first-party
    measurement owner.
[^result]: [2026-11-28.json](../../bench/results/designing-landing-pages/2026-11-28.json) records,
    under `compared`, v1.8.4 against the stand-alone heading rule; under `cases_run`, one
    features-section request; `runs_per_arm` 2; under `agents.claude`, labels failing alone in 0/2
    new runs against 1/2 old; and under `notes`, a small sample.
[^validation]: [validation.md](../../bench/designing-landing-pages/validation.md) records Codex runs
    on 26 August 2026 passing LAND-T01 to LAND-T03, LAND-T05, LAND-W01, LAND-W02 and LAND-W04,
    LAND-W03 passing on the prior package, LAND-T04, LAND-T06, LAND-T07 and LAND-W05 to LAND-W07 not
    run, and no rendered built page, live analytics or causal test.
[^ui-ux]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for web UI
    and UX and declines a campaign landing page and a storefront purchase journey.
[^ecommerce]: [marketing-ecommerce's SKILL.md](../../skills/marketing/marketing-ecommerce/SKILL.md)
    loads for a multi-product online shop, its product pages, carts and checkout, and declines a
    dedicated campaign landing page.
[^ad-copy]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid ad copy, lists keyword and query-intent message match and landing-page alignment,
    and declines landing-page design.
[^search]: [marketing-search-visibility's SKILL.md](../../skills/marketing/marketing-search-visibility/SKILL.md)
    loads for technical SEO, structured data, on-page content and being cited in AI answers.
[^compliance]: [marketing-lead-compliance's SKILL.md](../../skills/marketing/marketing-lead-compliance/SKILL.md)
    loads for U.S. compliance gates on marketing leads, consent, lead transfer and outbound contact,
    and declines acting as legal advice.
[^manifest]: [`manifest.json`](../../manifest.json) lists no skill for analyzing a completed
    experiment's results.
