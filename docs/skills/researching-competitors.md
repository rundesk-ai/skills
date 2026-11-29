---
title: researching-competitors
subtitle: a rival's business, pricing, positioning and capability built from public records, and the evidence tier each claim carries
intent: |
  researching-competitors exists so that a competitive analysis states what is verifiably true about a
  rival, with the record behind each claim and the tier of that evidence, instead of what the asker
  would like to be true.
---

**`researching-competitors`** is the catalog's skill for questions about who the competitors are, how
a rival's business and pricing work, how the rival positions itself, what its product can do, and how
offerings compare, answered from public sources.[^description] A competitor question nearly always
mixes what is verifiably true about a company with what the asker would like to be true, and
researching-competitors answers the first.[^opening]
researching-competitors ranks records by how hard they are to lie in, separates a published price
from a realized one, holds comparative claims to their legal bar, and marks each capability
with the tier of its evidence.[^description][^filings][^tiers] Fetching and auditing a rival's pages belongs to
[marketing-search-visibility](marketing-search-visibility.md).[^boundary][^retrieval]

## Scope

researching-competitors covers competitive landscapes, alternatives, win-loss context, pricing
teardowns and capability matrices built from public sources.[^description] Its core decision is
which kind of object a claim is about: a competitor's business, established by citing a record
someone else can look up, or its serving surface, established by retrieving it.[^boundary] Every
claim researching-competitors returns carries its source and one of three tiers: documented by the
vendor, available and inspected, or independently reproduced.[^tiers]

## Neighboring work

researching-competitors shares competitor reviews with researching-customers, whose description
covers what customers complain about and whose validation record expects it to load for "What do
reviews say about our competitor's onboarding?".[^customers][^customers-validation] A request about
a rival's reviews therefore matches both skills' triggers, an open overlap. The rest of the nearby
work has one owner each:

| Work | Owner |
|---|---|
| Auditing a competitor's site as a serving surface: what a URL returns, its markup, canonical, indexing or field performance | [marketing-search-visibility](marketing-search-visibility.md)[^boundary][^retrieval] |
| How large a competitor's category is, and whether its demand is growing | [researching-markets](researching-markets.md)[^markets] |
| Who the customers are and why they choose or reject a product | [researching-customers](researching-customers.md)[^customers] |
| A research question with no competitor in it | [researching-topics](researching-topics.md)[^topics] |
| Writing and publishing the comparison page that results | the person or agent publishing it, who owns the substantiation; researching-competitors supplies the evidence[^description][^publisher] |
| First-party analytics, such as a win rate in the CRM | no research skill: researching-competitors, researching-customers and researching-markets all decline it[^description][^customers][^markets] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | researching-competitors reads a rival's pricing page as one published source, leaves auditing that page's markup, canonical, indexing or field performance to site retrieval, and treats a request needing both as two pieces of work with different evidence standards. | [The boundary that matters most](../../skills/research/researching-competitors/SKILL.md#the-boundary-that-matters-most) | Not yet measured |
| R2 | researching-competitors reports a funding round from the statutory notice's amount sold, and a valuation only as the claim of whoever announced it, because the notice has no valuation item. | [Start with what competitors were obliged to file](../../skills/research/researching-competitors/SKILL.md#start-with-what-competitors-were-obliged-to-file), [filings-and-registries.md, Funding](../../skills/research/researching-competitors/references/filings-and-registries.md#funding) | [validation](../../bench/researching-competitors/validation.md) CMP-W02 |
| R3 | researching-competitors states the limits of a record before reading an absence: full-text filing search reaches back only to 2001, a patent application publishes 18 months after filing and can be withheld, and a UK small company need not deliver a profit and loss account until April 2028. | [Start with what competitors were obliged to file](../../skills/research/researching-competitors/SKILL.md#start-with-what-competitors-were-obliged-to-file), [filings-and-registries.md, Private companies](../../skills/research/researching-competitors/references/filings-and-registries.md#private-companies), [filings-and-registries.md, Intellectual property](../../skills/research/researching-competitors/references/filings-and-registries.md#intellectual-property) | [validation](../../bench/researching-competitors/validation.md) CMP-W10, CMP-W11 and CMP-W15 |
| R4 | researching-competitors reports a pricing page as the published offer, its packaging and its metering, dated and with its tier, and states that the list price is not presumed to be the price anyone paid. | [A published price is not a price](../../skills/research/researching-competitors/SKILL.md#a-published-price-is-not-a-price), [pricing-and-claims.md, Published pricing structures change faster than analyses do](../../skills/research/researching-competitors/references/pricing-and-claims.md#published-pricing-structures-change-faster-than-analyses-do) | [validation](../../bench/researching-competitors/validation.md) CMP-W01 |
| R5 | researching-competitors records a competitor's superlative, such as "#1", as a claim the competitor makes, with whether a basis was published, and never repeats it as a fact. | [Competitors' claims — and yours — have a legal standard](../../skills/research/researching-competitors/SKILL.md#competitors-claims--and-yours--have-a-legal-standard), [pricing-and-claims.md, Superlatives are claims, not puffery](../../skills/research/researching-competitors/references/pricing-and-claims.md#superlatives-are-claims-not-puffery) | [validation](../../bench/researching-competitors/validation.md) CMP-W03 |
| R6 | Asked whether the asker's own comparative or "#1" claim is safe, researching-competitors names the substantiation standard and the broad-category comparison expectation, flags the exposure, and routes the legal question to counsel without giving a legal opinion. | [pricing-and-claims.md, What the claim standards mean for your analysis](../../skills/research/researching-competitors/references/pricing-and-claims.md#what-the-claim-standards-mean-for-your-analysis), [pricing-and-claims.md, Superlatives are claims, not puffery](../../skills/research/researching-competitors/references/pricing-and-claims.md#superlatives-are-claims-not-puffery) | [validation](../../bench/researching-competitors/validation.md) CMP-W04 |
| R7 | researching-competitors treats a rating as sentiment and never as capability, refuses to read a rating gap as a quality gap without comparable review populations, and does not count agreement among G2, Capterra, GetApp and Software Advice as independent corroboration. | [Reviews tell you sentiment, never capability](../../skills/research/researching-competitors/SKILL.md#reviews-tell-you-sentiment-never-capability), [review-platforms.md, What a review corpus actually establishes](../../skills/research/researching-competitors/references/review-platforms.md#what-a-review-corpus-actually-establishes) | [validation](../../bench/researching-competitors/validation.md) CMP-W05 and CMP-W06 |
| R8 | researching-competitors fixes a comparison's criteria before knowing who wins, records each product's version, date and configuration, marks every cell with its evidence tier, and writes "not established" for an unknown cell instead of leaving it empty. | [Comparisons fail in known, named ways](../../skills/research/researching-competitors/SKILL.md#comparisons-fail-in-known-named-ways), [comparison-discipline.md, State the evidence tier for every cell](../../skills/research/researching-competitors/references/comparison-discipline.md#state-the-evidence-tier-for-every-cell) | [validation](../../bench/researching-competitors/validation.md) CMP-W07 and CMP-W08 |
| R9 | Asked to benchmark a rival's product, researching-competitors describes the competitor configuration fully, applies the same tuning effort to both sides, and treats a result that contradicts published data as a reason to re-check. | [comparison-discipline.md, The three that ruin competitive comparisons](../../skills/research/researching-competitors/references/comparison-discipline.md#the-three-that-ruin-competitive-comparisons) | [validation](../../bench/researching-competitors/validation.md) CMP-W09 |
| R10 | researching-competitors reads job postings, status pages, technology detection and certificate logs as evidence of intent or configuration, never of headcount, measured uptime, current stack or a launch. | [public-signals.md, The rule that covers every public signal](../../skills/research/researching-competitors/references/public-signals.md#the-rule-that-covers-every-public-signal), [public-signals.md, Job postings](../../skills/research/researching-competitors/references/public-signals.md#job-postings) | [validation](../../bench/researching-competitors/validation.md) CMP-W12, CMP-W13 and CMP-W14 |
| R11 | researching-competitors opens its return with one sentence answering the question in the asker's terms and with its tier, then the record that supports it, and names what it cannot establish. | [Return](../../skills/research/researching-competitors/SKILL.md#return) | Not yet measured |
| R12 | researching-competitors loads for questions about competitors, a rival's business, pricing, positioning or capability, and comparisons of offerings, and stays out of auditing a competitor's site, first-party analytics and writing the comparison page. | [SKILL.md description](../../skills/research/researching-competitors/SKILL.md) | [validation](../../bench/researching-competitors/validation.md) CMP-T01, CMP-T02, CMP-T03, CMP-T04, CMP-T05, CMP-T06, CMP-T07 and CMP-T08 |

## Protected requirements

researching-competitors protects five requirements, each a trap the skill teaches or a legal rule a
comparison must meet.

- **R4, a published price is not a realized price.** SKILL.md's section
  [A published price is not a price](../../skills/research/researching-competitors/SKILL.md#a-published-price-is-not-a-price) gives the reason: the revenue-recognition standard says a list price may be, but shall not be presumed to be,
  the standalone selling price, and vendors estimate that price from discounts off list.
- **R5, a superlative recorded as a claim.** SKILL.md's section
  [Competitors' claims — and yours — have a legal standard](../../skills/research/researching-competitors/SKILL.md#competitors-claims--and-yours--have-a-legal-standard)
  gives the reason: how many
  people hold the opinion that a product is best is provable, so a "#1" carries a real
  substantiation burden.
- **R6, the asker's own claims routed to counsel.** pricing-and-claims.md's section
  [What the claim standards mean for your analysis](../../skills/research/researching-competitors/references/pricing-and-claims.md#what-the-claim-standards-mean-for-your-analysis)
  gives the reason: a
  comparison naming a rival on measurable attributes is a comparative claim needing a reasonable
  basis, and naming the applicable rule is not the same as advising on it.
- **R7, ratings are sentiment.** SKILL.md's section
  [Reviews tell you sentiment, never capability](../../skills/research/researching-competitors/SKILL.md#reviews-tell-you-sentiment-never-capability)
  gives the reason: the FTC endorsement
  guides say consumer endorsements are not competent and reliable scientific evidence, and one
  company now owns G2, Capterra, GetApp and Software Advice.
- **R2, no valuation from a funding notice.** filings-and-registries.md's section
  [Funding](../../skills/research/researching-competitors/references/filings-and-registries.md#funding) gives the reason: citing the
  notice as if it supported a press-release valuation is a misattribution.

## Benchmark history

researching-competitors' results are listed in
[Benchmark history](../reports/benchmarks.md#researching-competitors); no benchmark has been recorded,
and the validation record states that no live provider matrix has been run.[^validation][^status]

## Known gaps

researching-competitors has no recorded run: the validation record marks none of its cases
passed.[^validation] R1 and R11 are Not yet measured, and CMP-T06 tests only the stay-out from a site
audit, not the split of a request needing both kinds of evidence. CMP-T09 expects
researching-competitors not to load for "How big is this whole category?", a stay-out its description
does not state.[^validation][^markets] R7's limit on rating gaps rests on CMP-W05 alone.

[^description]: [SKILL.md, description](../../skills/research/researching-competitors/SKILL.md) loads
    the skill for competitors, a rival's business, pricing, positioning and capability, and
    comparisons built from public sources, and declines auditing a competitor's website as a serving
    surface, first-party analytics and writing the comparison page that results.
[^opening]: [SKILL.md, opening](../../skills/research/researching-competitors/SKILL.md#researching-competitors)
    calls a competitor question two questions in one sentence, what is verifiably true and what the
    asker would like to be true, and makes the first the skill's job.
[^filings]: [SKILL.md, Start with what competitors were obliged to file](../../skills/research/researching-competitors/SKILL.md#start-with-what-competitors-were-obliged-to-file)
    ranks audited filings, registry records, statutory notices, the company's own publications and
    the press by how hard each is to lie in.
[^boundary]: [SKILL.md, The boundary that matters most](../../skills/research/researching-competitors/SKILL.md#the-boundary-that-matters-most)
    keeps a competitor's business in the skill and hands its serving surface to search and site
    retrieval.
[^tiers]: [SKILL.md, Comparisons fail in known, named ways](../../skills/research/researching-competitors/SKILL.md#comparisons-fail-in-known-named-ways)
    has every claim state its tier: documented by the vendor, available and inspected, or
    independently reproduced.
[^publisher]: [pricing-and-claims.md, What the claim standards mean for your analysis](../../skills/research/researching-competitors/references/pricing-and-claims.md#what-the-claim-standards-mean-for-your-analysis)
    says the skill produces the evidence and whoever publishes the comparison owns the substantiation.
[^retrieval]: [marketing-search-visibility's retrieval.md, Comparing yourself with a competitor](../../skills/marketing/marketing-search-visibility/references/retrieval.md#comparing-yourself-with-a-competitor)
    fetches a rival's pages with the same check set and says the fetch establishes nothing about the
    rival's business.
[^customers]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for who the customers are, what they need or complain about and why they choose or reject a
    product, and declines first-party product analytics.
[^customers-validation]: [researching-customers' validation.md](../../bench/researching-customers/validation.md)
    expects CUS-T05, "What do reviews say about our competitor's onboarding?", to load
    researching-customers.
[^markets]: [researching-markets' SKILL.md](../../skills/research/researching-markets/SKILL.md) loads
    for how large a market or category is and whether demand is growing, and declines first-party
    analytics.
[^topics]: [researching-topics' SKILL.md](../../skills/research/researching-topics/SKILL.md) loads for
    research that needs external evidence and sends market sizing, competitor and customer research
    to their own workflows.
[^validation]: [validation.md](../../bench/researching-competitors/validation.md) states that no live
    provider matrix has been run and marks no case passed, and lists CMP-T09 as "Do not load; market
    sizing".
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports a skill with no file
    under `bench/results/<name>/` as `never` measured.
