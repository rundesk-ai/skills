---
title: researching-markets
subtitle: market size and demand built bottom-up from counted public data, reported as a range with its assumptions, and the provenance traps in published figures
intent: |
  researching-markets exists so that a market size or demand answer is an estimate whose boundary,
  inputs and arithmetic another person can redo, disagree with and move, instead of a figure copied
  from whoever printed it.
---

**`researching-markets`** is the catalog's skill for questions about how large a market or category
is, whether demand is growing or shrinking, what a segment is worth and what share is realistically
available, including TAM, SAM and SOM.[^description] A market size is an estimate, not a fact, and a
market-research firm's headline figure, with its report paywalled, is an assertion of unknown
provenance rather than a measurement.[^opening][^claimed] researching-markets defines the market's boundary, builds the number
bottom-up from counted public data, and reports a range with every assumption stated.[^description]
A rival's own business and pricing belong to
[researching-competitors](researching-competitors.md).[^competitors]

## Scope

researching-markets covers market and category size, segment value, available share, adoption and
trend.[^description] Its core decision is what kind of number it has produced: counted, estimated,
bounded or unestablished, with unestablished a legitimate answer.[^labels] A growth question is
answered from a series that means the same thing at both ends, never from a size
estimate.[^demand]

## Neighboring work

researching-markets leaves the company behind a number, the customers behind it and the website that
sells into it to the owners below.

| Work | Owner |
|---|---|
| A rival's business, pricing, positioning and capability | [researching-competitors](researching-competitors.md)[^competitors] |
| Who the customers are and what they need | [researching-customers](researching-customers.md)[^customers] |
| A research question with no size or demand component | [researching-topics](researching-topics.md)[^description][^topics] |
| Auditing a website | [marketing-search-visibility](marketing-search-visibility.md)[^description][^search] |
| First-party analytics or a company's own forecast, such as last quarter's revenue or next year's bookings | no research skill: researching-markets, researching-competitors and researching-customers all decline first-party analytics[^description][^competitors][^customers] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | researching-markets defines who buys, what they buy, where, when and at what price level before producing a number, and writes the boundary into the answer. | [Define the market before you size it](../../skills/research/researching-markets/SKILL.md#define-the-market-before-you-size-it) | [validation](../../bench/researching-markets/validation.md) MKT-W07 |
| R2 | researching-markets reports a published figure whose method is not open as an assertion of unknown provenance, never as a measurement, records a company's own stated addressable market as that company's claim with its interest named, and checks that a published growth rate reproduces its stated endpoint. | [Prefer counted to claimed](../../skills/research/researching-markets/SKILL.md#prefer-counted-to-claimed), [TAM, SAM, and SOM are conventions, not standards](../../skills/research/researching-markets/SKILL.md#tam-sam-and-som-are-conventions-not-standards), [vendor-reports.md, What to do instead](../../skills/research/researching-markets/references/vendor-reports.md#what-to-do-instead) | [validation](../../bench/researching-markets/validation.md) MKT-W01 and MKT-W10 |
| R3 | researching-markets traces a figure carried by several outlets to its origin and counts it once, and never combines two sources that copied one another. | [Prefer counted to claimed](../../skills/research/researching-markets/SKILL.md#prefer-counted-to-claimed), [Size bottom-up, and show the arithmetic](../../skills/research/researching-markets/SKILL.md#size-bottom-up-and-show-the-arithmetic), [vendor-reports.md, What to do instead](../../skills/research/researching-markets/references/vendor-reports.md#what-to-do-instead) | [validation](../../bench/researching-markets/validation.md) MKT-W02 |
| R4 | Given two published figures for one market that differ by more than a factor of two, researching-markets compares their boundaries before their numbers. | [vendor-reports.md, What to do instead](../../skills/research/researching-markets/references/vendor-reports.md#what-to-do-instead), [vendor-reports.md, The pathology, with a worked case](../../skills/research/researching-markets/references/vendor-reports.md#the-pathology-with-a-worked-case) | [validation](../../bench/researching-markets/validation.md) MKT-W03 |
| R5 | researching-markets builds the number from buyers, purchase rate and price, marks each input counted or assumed in an assumptions log, and reports a range with the assumptions that move it most, never a single point. | [Size bottom-up, and show the arithmetic](../../skills/research/researching-markets/SKILL.md#size-bottom-up-and-show-the-arithmetic), [sizing-and-uncertainty.md, Report a range, not a point](../../skills/research/researching-markets/references/sizing-and-uncertainty.md#report-a-range-not-a-point) | [validation](../../bench/researching-markets/validation.md) MKT-W04 and MKT-W11 |
| R6 | researching-markets cross-checks a bottom-up build with a second, independent method and reconciles the difference instead of averaging the two. | [Size bottom-up, and show the arithmetic](../../skills/research/researching-markets/SKILL.md#size-bottom-up-and-show-the-arithmetic), [sizing-and-uncertainty.md, Report a range, not a point](../../skills/research/researching-markets/references/sizing-and-uncertainty.md#report-a-range-not-a-point) | [validation](../../bench/researching-markets/validation.md) MKT-W05 |
| R7 | researching-markets labels its number counted, estimated, bounded or unestablished, and for a category with no counted data returns the bound from the nearest counted total and names what would close the gap. | [Say what kind of number you produced](../../skills/research/researching-markets/SKILL.md#say-what-kind-of-number-you-produced), [public-data.md, Choosing between the data sources](../../skills/research/researching-markets/references/public-data.md#choosing-between-the-data-sources) | [validation](../../bench/researching-markets/validation.md) MKT-W06 |
| R8 | researching-markets defines TAM, SAM and SOM in the answer when the requester uses them, and does not present them as a standard, because no standards body, regulator or foundational paper defines them. | [TAM, SAM, and SOM are conventions, not standards](../../skills/research/researching-markets/SKILL.md#tam-sam-and-som-are-conventions-not-standards) | Not yet measured |
| R9 | researching-markets treats search interest as relative attention within one place and period, never as volume or market size, and pairs an attention signal with a counted series before calling a trend. | [Demand is a different question from size](../../skills/research/researching-markets/SKILL.md#demand-is-a-different-question-from-size), [demand-signals.md, Search interest](../../skills/research/researching-markets/references/demand-signals.md#search-interest), [demand-signals.md, The honest summary for a stakeholder](../../skills/research/researching-markets/references/demand-signals.md#the-honest-summary-for-a-stakeholder) | [validation](../../bench/researching-markets/validation.md) MKT-W09 |
| R10 | researching-markets names the time series break when a multi-year series crosses an industry-classification revision, instead of presenting one continuous line. | [public-data.md, Industry codes are not markets](../../skills/research/researching-markets/references/public-data.md#industry-codes-are-not-markets) | [validation](../../bench/researching-markets/validation.md) MKT-W08 |
| R11 | researching-markets returns the boundary first, then the number as a range, then how it was built, ending on what could not be established. | [Return](../../skills/research/researching-markets/SKILL.md#return), [sizing-and-uncertainty.md, The output contract](../../skills/research/researching-markets/references/sizing-and-uncertainty.md#the-output-contract) | Not yet measured |
| R12 | researching-markets loads for market and category size, demand growth, segment value, available share and TAM, and stays out of first-party analytics, a company's own forecast, auditing a website and research with no size or demand component. | [SKILL.md description](../../skills/research/researching-markets/SKILL.md) | [validation](../../bench/researching-markets/validation.md) MKT-T01, MKT-T02, MKT-T03, MKT-T04, MKT-T05, MKT-T06, MKT-T07 and MKT-T08 |

## Protected requirements

researching-markets protects four requirements, each a trap the skill teaches.

- **R2, a claimed figure is not evidence.** vendor-reports.md's section
  [Provenance can end in nothing](../../skills/research/researching-markets/references/vendor-reports.md#provenance-can-end-in-nothing)
  gives the reason: institutional attribution is not provenance, and a government audit of widely
  cited counterfeiting loss estimates found three that could not be substantiated because their
  underlying studies did not exist.
- **R3, repetition is not corroboration.** SKILL.md's section
  [Size bottom-up, and show the arithmetic](../../skills/research/researching-markets/SKILL.md#size-bottom-up-and-show-the-arithmetic) gives
  the reason: combining two sources
  that copied one another double-counts confidence, the most common way a market estimate becomes
  falsely certain.
- **R5, a range, never a point.** SKILL.md's section
  [Size bottom-up, and show the arithmetic](../../skills/research/researching-markets/SKILL.md#size-bottom-up-and-show-the-arithmetic) gives
  the reason: a single number implies a
  precision the inputs cannot support.
- **R7, unestablished is an answer.** SKILL.md's section
  [Say what kind of number you produced](../../skills/research/researching-markets/SKILL.md#say-what-kind-of-number-you-produced) gives the
  reason: the bound
  and what would close it beat a number that will be quoted back in a board deck.

## Benchmark history

researching-markets' results are listed in
[Benchmark history](../reports/benchmarks.md#researching-markets); no benchmark has been recorded, and
the validation record states that no live provider matrix has been run.[^validation][^status]

## Known gaps

researching-markets has no recorded run: the validation record marks none of its cases passed.[^validation] R8 and R11 are Not yet measured, and no case grades R6's cross-check beyond the
disagreement MKT-W05 hands the agent, R5's assumptions log as a separate artifact, or R2's check that
a growth rate reproduces its endpoint.[^validation]

[^description]: [SKILL.md, description](../../skills/research/researching-markets/SKILL.md) loads the
    skill for market and category size, demand, segment value and available share, including TAM, SAM
    and SOM, supplies a bottom-up method on counted public data, and declines first-party analytics, a
    company's own forecast, auditing a website and research with no size or demand component.
[^opening]: [SKILL.md, opening](../../skills/research/researching-markets/SKILL.md#researching-markets)
    calls a market size an estimate whose arithmetic someone else can redo, not a number found and
    cited.
[^claimed]: [SKILL.md, Prefer counted to claimed](../../skills/research/researching-markets/SKILL.md#prefer-counted-to-claimed)
    ranks a market-research firm's headline figure with a paywalled report as claimed, an assertion of
    unknown provenance.
[^labels]: [SKILL.md, Say what kind of number you produced](../../skills/research/researching-markets/SKILL.md#say-what-kind-of-number-you-produced)
    defines the four labels and calls unestablished a legitimate answer.
[^demand]: [SKILL.md, Demand is a different question from size](../../skills/research/researching-markets/SKILL.md#demand-is-a-different-question-from-size)
    answers a growth question from a series, not from a size estimate.
[^competitors]: [researching-competitors' SKILL.md](../../skills/research/researching-competitors/SKILL.md)
    loads for a rival's business, pricing, positioning and capability, and declines first-party
    analytics.
[^customers]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for who the customers are and what they need, and declines first-party product analytics.
[^topics]: [researching-topics' SKILL.md](../../skills/research/researching-topics/SKILL.md) loads for
    research that needs external evidence and sends market sizing to its own workflow.
[^search]: [marketing-search-visibility's SKILL.md](../../skills/marketing/marketing-search-visibility/SKILL.md)
    loads for auditing a site's search visibility, crawling and indexing.
[^validation]: [validation.md](../../bench/researching-markets/validation.md) states that no live
    provider matrix has been run and marks no case passed.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports a skill with no file
    under `bench/results/<name>/` as `never` measured.
