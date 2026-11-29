---
title: marketing-lead-compliance
subtitle: U.S. compliance gates for marketing leads, calls and texts, resolved into fail-closed, reconstructable allow, deny or legal-review decisions
intent: |
  marketing-lead-compliance exists so that a lead transfer, call or text proceeds only when every
  applicable federal, state, privacy, vertical and carrier layer passes for that exact consumer,
  seller, purpose, channel and moment, with evidence that reconstructs the decision later, and so that
  counsel, not the agent, decides what the law means.
---

**`marketing-lead-compliance`** is the catalog's skill for designing, implementing, reviewing and
operating U.S. compliance gates for performance-marketing leads, ping/post marketplaces, outbound
calls, robocalls, artificial or AI voice and marketing SMS.[^description] A `consent=true` checkbox
treats one permission as all of them, while a contact or data transfer is permitted only when every
applicable layer passes for the same consumer, seller, purpose, channel, technology, jurisdiction and
moment.[^opening] marketing-lead-compliance builds a decision system that resolves those concurrent
layers into fail-closed decisions whose evidence reconstructs them later.[^description][^opening]
marketing-lead-compliance supplies engineering and review guidance, never legal advice, and has
qualified counsel approve every interpretation.[^opening]

## Scope

marketing-lead-compliance covers TCPA, FTC TSR, National and state do-not-call lists, consent,
suppression, revocation, lead transfer and audit evidence for U.S. campaigns.[^description] Its core
decision is a gate result for one exact event: `allow`, `deny` or `legal-review-required`, with rule
and evidence references, missing facts, reason codes, policy version and a recheck time.[^gates] Every
rule marketing-lead-compliance applies comes from current primary sources researched for the live
campaign, never from memory or the skill's own checked date.[^route]

## Neighboring work

marketing-lead-compliance leaves the law's meaning, current legal research and the shop around a
recovery message to the owners below.

| Work | Owner |
|---|---|
| Applicability, interpretations, exceptions, consent language and rule profiles for live traffic | qualified counsel; marketing-lead-compliance supplies engineering and review guidance only[^opening][^counsel] |
| Researching current law behind a rule profile | [researching-topics](researching-topics.md); marketing-lead-compliance asks for a separate research workflow[^route][^topics] |
| A shop's abandonment recovery by email or SMS | [marketing-ecommerce](marketing-ecommerce.md), which treats call and text consent as this compliance gate[^ecommerce] |
| Legal approval of consent language on a campaign landing page | qualified counsel; [designing-landing-pages](designing-landing-pages.md) declines it[^landing][^counsel] |
| Campaigns outside the U.S., and privacy work unrelated to marketing contact | no skill in the catalog; marketing-lead-compliance declines both[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | marketing-lead-compliance presents its output as engineering and review guidance, not legal advice, and has counsel approve applicability, interpretations, exceptions, consent language, retention conflicts and the versioned rule profiles used for live traffic. | [Enforce lead compliance](../../skills/marketing/marketing-lead-compliance/SKILL.md#enforce-lead-compliance), [state-privacy-and-vertical-overlays.md, Require counsel to decide](../../skills/marketing/marketing-lead-compliance/references/state-privacy-and-vertical-overlays.md#require-counsel-to-decide) | Not yet measured |
| R2 | marketing-lead-compliance makes every actor, location, channel, technology, purpose, seller, data field, consent artifact and contact time explicit before evaluating a campaign, and returns `legal-review-required` or `deny` when a material fact is unknown, never a favorable assumption. | [Establish the decision facts](../../skills/marketing/marketing-lead-compliance/SKILL.md#establish-the-decision-facts) | Not yet measured |
| R3 | marketing-lead-compliance applies the federal, state, privacy, vertical and carrier layers concurrently from current primary sources, stores each rule with its authority, section, effective date, checked date and owner, and uses the most restrictive applicable result. | [Route the work](../../skills/marketing/marketing-lead-compliance/SKILL.md#route-the-work), [Research the applicable layers](../../skills/marketing/marketing-lead-compliance/SKILL.md#research-the-applicable-layers), [gate-architecture.md, Version rules and exceptions](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#version-rules-and-exceptions) | Not yet measured |
| R4 | marketing-lead-compliance never infers one permission from another: collection, use, transfer, do-not-call, contact consent, recording and carrier permission are modeled and tested apart. | [Keep permissions separate](../../skills/marketing/marketing-lead-compliance/SKILL.md#keep-permissions-separate) | Not yet measured |
| R5 | marketing-lead-compliance evaluates the gates in order immediately before every ping, post, call, text, email, transfer, retry or queued send, and returns `allow`, `deny` or `legal-review-required` with its references, reason codes, policy version and expiry. | [Evaluate the gates in order](../../skills/marketing/marketing-lead-compliance/SKILL.md#evaluate-the-gates-in-order), [gate-architecture.md, Define a narrow decision contract](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#define-a-narrow-decision-contract) | Not yet measured |
| R6 | marketing-lead-compliance fails closed when a required scrub, consent artifact, seller identity, jurisdiction, license, rule profile or vendor response is missing, stale, conflicting or unavailable, and a vendor timeout never becomes permission. | [Default failure behavior](../../skills/marketing/marketing-lead-compliance/SKILL.md#default-failure-behavior), [gate-architecture.md, Normalize provider evidence](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#normalize-provider-evidence) | Not yet measured |
| R7 | marketing-lead-compliance accepts a clear revocation through any reasonable channel or wording, suppresses immediately, cancels queued work and propagates it, and lets no older, bundled or seller-mismatched consent override a later suppression. | [Process revocation and suppression](../../skills/marketing/marketing-lead-compliance/SKILL.md#process-revocation-and-suppression), [federal-telemarketing.md, Process revocation through every reasonable method](../../skills/marketing/marketing-lead-compliance/references/federal-telemarketing.md#process-revocation-through-every-reasonable-method) | Not yet measured |
| R8 | marketing-lead-compliance sends only the fields each stage needs, keeps full lead personal data out of non-winning pings, logs, metrics, alerts, reports and exports, and puts consumer-linked proof only in an encrypted, access-controlled, audited export. | [Evaluate the gates in order](../../skills/marketing/marketing-lead-compliance/SKILL.md#evaluate-the-gates-in-order), [gate-architecture.md, Model immutable facts and derived state](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#model-immutable-facts-and-derived-state) | Not yet measured |
| R9 | marketing-lead-compliance distinguishes the common traps: the Eleventh Circuit vacatur creates no blanket permission for undisclosed buyers, `Facebook v. Duguid` narrows only the federal ATDS branch, a prerecorded sales call needs the specific seller's own permission, passing the National DNC scrub passes no other gate, FTC telemarketing records are kept five years, carrier rules are labeled `industry_policy` and not statute, an area code alone is not location evidence, a label does not make mixed marketing content informational, and the temporary FCC revocation waiver never keeps marketing going after an opt-out. | [Distinguish the common traps](../../skills/marketing/marketing-lead-compliance/SKILL.md#distinguish-the-common-traps), [Establish the decision facts](../../skills/marketing/marketing-lead-compliance/SKILL.md#establish-the-decision-facts), [Process revocation and suppression](../../skills/marketing/marketing-lead-compliance/SKILL.md#process-revocation-and-suppression), [federal-telemarketing.md, Handle the one-to-one issue without overclaiming](../../skills/marketing/marketing-lead-compliance/references/federal-telemarketing.md#handle-the-one-to-one-issue-without-overclaiming) | Not yet measured |
| R10 | marketing-lead-compliance rejects consent-farm evidence that hides recipients, uses prechecked controls, misstates the offer or cannot reproduce what the consumer saw, and keeps a consent record that names the seller, number, channels, purpose, disclosure version and rendered artifact. | [Review consent and lead acquisition](../../skills/marketing/marketing-lead-compliance/SKILL.md#review-consent-and-lead-acquisition), [gate-architecture.md, Preserve reconstructable consent](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#preserve-reconstructable-consent) | Not yet measured |
| R11 | marketing-lead-compliance tests the listed adversarial cases, from manual calls to DNC-listed numbers to historical reconstruction after rules change, and claims no safe harbor from written procedures alone. | [Require proof, not a green flag](../../skills/marketing/marketing-lead-compliance/SKILL.md#require-proof-not-a-green-flag), [federal-telemarketing.md, Treat safe harbors as proof obligations](../../skills/marketing/marketing-lead-compliance/references/federal-telemarketing.md#treat-safe-harbors-as-proof-obligations) | Not yet measured |
| R12 | marketing-lead-compliance never ends with "TCPA compliant": its result states which exact event may proceed, for which seller and purpose, under which rule versions and evidence, and what would invalidate the decision, with a gate matrix behind it. | [Deliver an actionable result](../../skills/marketing/marketing-lead-compliance/SKILL.md#deliver-an-actionable-result), [gate-architecture.md, Produce a gate matrix](../../skills/marketing/marketing-lead-compliance/references/gate-architecture.md#produce-a-gate-matrix) | Not yet measured |
| R13 | marketing-lead-compliance loads for U.S. compliance gates on marketing leads, calls, robocalls, AI voice and marketing SMS, and stays out of giving legal advice, non-U.S. campaigns and privacy work unrelated to marketing contact. | [SKILL.md description](../../skills/marketing/marketing-lead-compliance/SKILL.md) | Not yet measured |

## Protected requirements

marketing-lead-compliance protects six requirements, each a guard on a contact or a disclosure that
the law may forbid.

- **R6, fail closed.** SKILL.md's section
  [Default failure behavior](../../skills/marketing/marketing-lead-compliance/SKILL.md#default-failure-behavior) gives the reason: a vendor timeout must never silently
  become permission, so the event waits for recheck or legal review without releasing contact data.
- **R7, suppression outranks consent.** SKILL.md's section
  [Evaluate the gates in order](../../skills/marketing/marketing-lead-compliance/SKILL.md#evaluate-the-gates-in-order) gives the reason: a later buyer or
  alternate channel must not be used to evade the consumer's applicable request.
- **R4, permissions kept apart.** SKILL.md's section
  [Keep permissions separate](../../skills/marketing/marketing-lead-compliance/SKILL.md#keep-permissions-separate) gives the reason: a privacy notice does not
  create TCPA consent, and an established business relationship does not override a seller-specific
  do-not-call request.
- **R8, personal data minimized.** SKILL.md's section
  [Evaluate the gates in order](../../skills/marketing/marketing-lead-compliance/SKILL.md#evaluate-the-gates-in-order) states the privacy rule
  without a separate reason: each stage receives only the fields necessary and authorized for it, and
  consumer-linked proof leaves only in an encrypted, access-controlled, audited export.
- **R2, no favorable assumption.** SKILL.md's section
  [Establish the decision facts](../../skills/marketing/marketing-lead-compliance/SKILL.md#establish-the-decision-facts) states the rule without a
  separate reason: a material fact left unknown yields `legal-review-required` or `deny`, never a gap
  filled in the campaign's favor.
- **R1, counsel decides.** SKILL.md's opening,
  [Enforce lead compliance](../../skills/marketing/marketing-lead-compliance/SKILL.md#enforce-lead-compliance), states the rule without a separate
  reason: marketing-lead-compliance does not determine legal strategy or replace qualified counsel.

## Benchmark history

marketing-lead-compliance's results are listed in
[Benchmark history](../reports/benchmarks.md#marketing-lead-compliance); no benchmark has been
recorded for marketing-lead-compliance.[^no-result]

## Known gaps

marketing-lead-compliance has no benchmark cases, so every requirement, R1 to R13, is Not yet
measured.[^no-cases] The skill's checked dates and the FCC revocation waiver expiring January 31, 2027
make its references volatile.[^volatile]

[^description]: [SKILL.md, description](../../skills/marketing/marketing-lead-compliance/SKILL.md)
    loads the skill for U.S. compliance gates on performance-marketing leads, ping/post marketplaces,
    outbound calls, robocalls, artificial or AI voice and marketing SMS, and declines legal advice,
    non-U.S. campaigns and privacy work unrelated to marketing contact.
[^opening]: [SKILL.md, opening](../../skills/marketing/marketing-lead-compliance/SKILL.md#enforce-lead-compliance)
    permits a contact only when every applicable layer passes for the same consumer, seller, purpose,
    channel, technology, jurisdiction and moment, and has counsel approve interpretations and rule
    profiles.
[^gates]: [SKILL.md, Evaluate the gates in order](../../skills/marketing/marketing-lead-compliance/SKILL.md#evaluate-the-gates-in-order)
    ends in `allow`, `deny` or `legal-review-required` with rule and evidence references, missing
    facts, reason codes, policy version and a recheck time.
[^route]: [SKILL.md, Route the work](../../skills/marketing/marketing-lead-compliance/SKILL.md#route-the-work)
    asks for a separate research workflow for current law, and forbids relying on memory, snippets,
    vendor summaries or the skill's checked date.
[^counsel]: [state-privacy-and-vertical-overlays.md, Require counsel to decide](../../skills/marketing/marketing-lead-compliance/references/state-privacy-and-vertical-overlays.md#require-counsel-to-decide)
    lists the decisions that stop for counsel's approval, consent wording among them.
[^topics]: [researching-topics' SKILL.md](../../skills/research/researching-topics/SKILL.md) loads to
    find authoritative sources and verify claims that need external evidence.
[^ecommerce]: [marketing-ecommerce's SKILL.md, Recover abandonment without manufacturing it](../../skills/marketing/marketing-ecommerce/SKILL.md#recover-abandonment-without-manufacturing-it)
    treats call and text consent, suppression, revocation and evidence as a compliance gate.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    declines legal approval of consent language.
[^volatile]: [sources.md, Volatility and coverage limits](../../skills/marketing/marketing-lead-compliance/references/sources.md#volatility-and-coverage-limits)
    records the FCC revocation waiver expiring January 31, 2027 and calls state, privacy, carrier,
    insurance and health-data requirements high-volatility.
[^no-cases]: [`bench/`](../../bench/) holds no `marketing-lead-compliance` folder, so
    marketing-lead-compliance has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports
    marketing-lead-compliance as `never` measured, because [`bench/results/`](../../bench/results/)
    holds no `marketing-lead-compliance` folder.
