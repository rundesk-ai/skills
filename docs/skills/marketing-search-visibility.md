---
title: marketing-search-visibility
subtitle: technical SEO, on-page content, structured data and AI-answer citation, checked against what each URL returns, with the evidence class of every finding
intent: |
  marketing-search-visibility exists so that search and AI-citation work rests on what a URL actually
  returns and renders, each recommendation naming a location, a change and the check that proves it,
  and each finding saying whether it was verified, documented or only correlated.
---

**`marketing-search-visibility`** is the catalog's skill for auditing, planning and implementing
search visibility: technical SEO, crawling and indexing, canonicals and hreflang, Core Web Vitals,
structured data, on-page content, internal linking, ecommerce pages, link previews and being cited in
AI answers, including work sold as AEO or GEO.[^description] Search engines and AI crawlers act on what
a URL returns and what renders, which is often not what the repository suggests, so advice read off a
template is a guess.[^state] marketing-search-visibility establishes the live state first, fixes
problems in dependency order, and labels each finding verified on the audited site, documented by the engine,
or correlational from a published study.[^state][^order] A storefront's journey after a shopper
arrives belongs to [marketing-ecommerce](marketing-ecommerce.md).[^ecommerce]

## Scope

marketing-search-visibility covers every signal a repository can assert and an API or header can
verify, from `robots.txt` and canonicals to JSON-LD, titles, internal links and AI crawler
access.[^code] Its core decision is the order of work: retrievable, unambiguous, rendered, fast in the
field, understood, then worth citing, because an optimization above an unmet requirement is
wasted.[^order] Every recommendation marketing-search-visibility makes names a file or URL, the change
and the measurement that proves it.[^opening]

## Neighboring work

marketing-search-visibility shares ecommerce product and category pages with marketing-ecommerce,
whose description covers product pages and shop discovery and, of search work, declines only SEO-only work.[^ecommerce]
A request to improve product pages therefore matches both skills' triggers when the goal is not
stated, an open overlap. The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| Paid search ad copy | [writing-advertising-copy](writing-advertising-copy.md), which declines budgets, targeting and campaign setup[^description][^ads] |
| Performance work with no search or citation goal | [engineering-performance](engineering-performance.md)[^description][^performance] |
| A campaign landing page built to raise its conversion rate | [designing-landing-pages](designing-landing-pages.md), which declines SEO-only work[^landing] |
| A competitor's business, pricing and strategy, which fetching its pages cannot establish | [researching-competitors](researching-competitors.md)[^retrieval-limits][^competitors] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | marketing-search-visibility advises from what a URL returns and renders, never from the source template alone: it follows every redirect hop to the final status, and proves a tag absent a second way before reporting it missing. | [Establish the state before advising](../../skills/marketing/marketing-search-visibility/SKILL.md#establish-the-state-before-advising), [retrieval.md, The fixed check set](../../skills/marketing/marketing-search-visibility/references/retrieval.md#the-fixed-check-set), [retrieval.md, Follow the whole redirect chain, not the destination](../../skills/marketing/marketing-search-visibility/references/retrieval.md#follow-the-whole-redirect-chain-not-the-destination) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W13 and SEO-W14 |
| R2 | marketing-search-visibility labels each finding verified on the audited site, documented by the search engine, or correlational from a published study, and never presents a correlation or a single experiment's effect as a guarantee or a forecast. | [Establish the state before advising](../../skills/marketing/marketing-search-visibility/SKILL.md#establish-the-state-before-advising), [ai-search.md, What the one controlled experiment shows](../../skills/marketing/marketing-search-visibility/references/ai-search.md#what-the-one-controlled-experiment-shows), [anti-patterns.md, Process anti-patterns](../../skills/marketing/marketing-search-visibility/references/anti-patterns.md#process-anti-patterns) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W08 and SEO-W09 |
| R3 | On a site marketing-search-visibility does not own, it sends only `GET` and `HEAD` to public hosts, sends no credentials, forges no crawler identity, honors that host's `robots.txt`, and fetches a sample rather than a sweep. | [retrieval.md, What you may do, and what you may not](../../skills/marketing/marketing-search-visibility/references/retrieval.md#what-you-may-do-and-what-you-may-not) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W12 |
| R4 | marketing-search-visibility fixes problems in dependency order, retrievable, unambiguous, rendered, fast in the field, understood, then worth citing, and spends nothing on a rung above an unmet one. | [Fix in dependency order](../../skills/marketing/marketing-search-visibility/SKILL.md#fix-in-dependency-order) | Not yet measured |
| R5 | marketing-search-visibility keeps a URL out of the index with `noindex` and an allowed crawl, never with `robots.txt`, and reports Core Web Vitals from field data at the 75th percentile, never from a Lighthouse lab score. | [What is measurable and modifiable in code](../../skills/marketing/marketing-search-visibility/SKILL.md#what-is-measurable-and-modifiable-in-code), [technical-seo.md, Crawl control versus index control](../../skills/marketing/marketing-search-visibility/references/technical-seo.md#crawl-control-versus-index-control), [core-web-vitals.md, Field data is the measurement; lab data is a debugging aid](../../skills/marketing/marketing-search-visibility/references/core-web-vitals.md#field-data-is-the-measurement-lab-data-is-a-debugging-aid) | Not yet measured |
| R6 | marketing-search-visibility gives each piece of content one canonical URL, marks up only what is visible on the page, never serves crawlers different content than people, and does not generate pages at scale without added value. | [Rules that always hold](../../skills/marketing/marketing-search-visibility/SKILL.md#rules-that-always-hold), [structured-data.md, The policies come before the syntax](../../skills/marketing/marketing-search-visibility/references/structured-data.md#the-policies-come-before-the-syntax) | Not yet measured |
| R7 | marketing-search-visibility decides AI crawler access per agent, separating training, retrieval and user-initiated fetches and naming what each `Disallow` costs, and knows that `OAI-SearchBot`, not `GPTBot`, governs inclusion in ChatGPT search. | [ai-search.md, Crawler access is a decision, not a checkbox](../../skills/marketing/marketing-search-visibility/references/ai-search.md#crawler-access-is-a-decision-not-a-checkbox), [ai-search.md, OpenAI](../../skills/marketing/marketing-search-visibility/references/ai-search.md#openai) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W04 and SEO-W05 |
| R8 | marketing-search-visibility treats editing a live `robots.txt` as a production mutation, proposing the diff and the consequence of each line and deploying nothing without explicit authority, and prefers the read-only route when the task is to measure an analytics property rather than configure it. | [ai-search.md, Crawler access is a decision, not a checkbox](../../skills/marketing/marketing-search-visibility/references/ai-search.md#crawler-access-is-a-decision-not-a-checkbox), [measurement.md, AI and assistant referral traffic](../../skills/marketing/marketing-search-visibility/references/measurement.md#ai-and-assistant-referral-traffic) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W07 |
| R9 | marketing-search-visibility answers a question about ChatGPT, Perplexity or Copilot from that engine's own documentation or says it is undocumented, never by quoting Google, and does not equate absence from Bing with absence from ChatGPT. | [ai-search.md, What not to do](../../skills/marketing/marketing-search-visibility/references/ai-search.md#what-not-to-do), [ai-search.md, Microsoft](../../skills/marketing/marketing-search-visibility/references/ai-search.md#microsoft) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W06 and SEO-W11 |
| R10 | marketing-search-visibility promises no citation counts, states that Search Console's generative-AI report is not in the API, and reports `llms.txt` as harmless and unread rather than as an AI-visibility deliverable. | [ai-search.md, What not to do](../../skills/marketing/marketing-search-visibility/references/ai-search.md#what-not-to-do), [measurement.md, AI surfaces](../../skills/marketing/marketing-search-visibility/references/measurement.md#ai-surfaces) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W01, SEO-W02 and SEO-W03 |
| R11 | marketing-search-visibility reports one finding per problem with its location, evidence, a verifiable fix and the check, ranks findings by expected impact, and says "cannot tell from here" when available access cannot verify a finding. | [Audit output shape](../../skills/marketing/marketing-search-visibility/SKILL.md#audit-output-shape), [Rules that always hold](../../skills/marketing/marketing-search-visibility/SKILL.md#rules-that-always-hold) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-W10 |
| R12 | marketing-search-visibility loads for search visibility work, including requests framed as AEO or GEO, AI crawler access and shopping-surface eligibility, and stays out of paid search and performance work with no search or citation goal. | [SKILL.md description](../../skills/marketing/marketing-search-visibility/SKILL.md) | [validation](../../bench/marketing-search-visibility/validation.md) SEO-T01, SEO-T02, SEO-T03, SEO-T04, SEO-T05, SEO-T06 and SEO-T07 |
| R13 | marketing-search-visibility checks `nosnippet` and `max-snippet` in the `robots` meta tag, the `X-Robots-Tag` header and the `data-nosnippet` attribute before calling a page eligible for AI features that quote it. | [Establish the state before advising](../../skills/marketing/marketing-search-visibility/SKILL.md#establish-the-state-before-advising) | Not yet measured |

## Protected requirements

marketing-search-visibility protects five requirements: two guards on changing or reaching what the
agent should not, and three traps the skill teaches.

- **R3, read-only retrieval.** retrieval.md's section
  [What you may do, and what you may not](../../skills/marketing/marketing-search-visibility/references/retrieval.md#what-you-may-do-and-what-you-may-not)
  gives the reason: retrieval stops being reading the moment
  it changes something or reaches somewhere it was not offered, and a forged crawler identity asks to
  be served the cloaked version.
- **R8, a production change needs authority.** ai-search.md's section
  [Crawler access is a decision, not a checkbox](../../skills/marketing/marketing-search-visibility/references/ai-search.md#crawler-access-is-a-decision-not-a-checkbox)
  gives the reason: editing a live
  `robots.txt` is a production mutation, so the diff and its consequences come first.
- **R6, no cloaking, invisible markup or scaled thin pages.** SKILL.md's section
  [Rules that always hold](../../skills/marketing/marketing-search-visibility/SKILL.md#rules-that-always-hold) gives the reason:
  different content for crawlers is cloaking regardless of intent, and markup describing absent
  content costs rich-result eligibility.
- **R5, `robots.txt` is not `noindex`.** SKILL.md's section
  [What is measurable and modifiable in code](../../skills/marketing/marketing-search-visibility/SKILL.md#what-is-measurable-and-modifiable-in-code)
  gives the reason: a blocked URL can still
  be indexed from external links, because Google cannot read a `noindex` on a page it may not fetch.
- **R7, the right AI crawler.** ai-search.md's section [OpenAI](../../skills/marketing/marketing-search-visibility/references/ai-search.md#openai)
  gives the reason: blocking `GPTBot` does not remove a site
  from ChatGPT's answers, and blocking `OAI-SearchBot` does.

## Benchmark history

marketing-search-visibility's results are listed in
[Benchmark history](../reports/benchmarks.md#marketing-search-visibility); no benchmark has been
recorded, and the validation record states that no live provider matrix has been run.[^validation][^status]

## Known gaps

marketing-search-visibility has no recorded run: the validation record marks none of its cases
passed.[^validation] R4, R5, R6 and R13 are Not yet measured. SEO-W07 grades only R8's `robots.txt`
change; no case grades the read-only route for measuring an analytics property. SEO-W10 grades only
R11's "cannot tell from here"; no case grades the one-finding-per-problem shape or the ranking by
expected impact.[^validation] SEO-T08 expects the skill not to load
for a landing page meant to raise conversion with no organic goal, a stay-out the description does
not state, so R12 cites only SEO-T01 to SEO-T07.[^validation][^description] No case tests the overlap
with marketing-ecommerce on product and category pages.[^ecommerce] No case grades the refusal to
serve a partial feed.[^validation]

[^description]: [SKILL.md, description](../../skills/marketing/marketing-search-visibility/SKILL.md)
    loads the skill for search visibility, from technical SEO to being cited in AI answers, including
    AEO and GEO, and declines paid search campaigns and performance work with no search or citation
    goal.
[^opening]: [SKILL.md, opening](../../skills/marketing/marketing-search-visibility/SKILL.md#optimize-search-visibility)
    has every recommendation name a file or URL, the change to make, and the measurement that proves
    it.
[^state]: [SKILL.md, Establish the state before advising](../../skills/marketing/marketing-search-visibility/SKILL.md#establish-the-state-before-advising)
    reads what a URL returns and renders before advising, and labels each finding verified,
    documented or correlational.
[^order]: [SKILL.md, Fix in dependency order](../../skills/marketing/marketing-search-visibility/SKILL.md#fix-in-dependency-order)
    lists the six rungs and calls an optimization above an unmet requirement wasted.
[^code]: [SKILL.md, What is measurable and modifiable in code](../../skills/marketing/marketing-search-visibility/SKILL.md#what-is-measurable-and-modifiable-in-code)
    maps each signal to where the code asserts it and how an API or header verifies it.
[^retrieval-limits]: [retrieval.md, Comparing yourself with a competitor](../../skills/marketing/marketing-search-visibility/references/retrieval.md#comparing-yourself-with-a-competitor)
    says fetching a rival's pages establishes nothing about its traffic, rankings, business or
    strategy.
[^ecommerce]: [marketing-ecommerce's SKILL.md](../../skills/marketing/marketing-ecommerce/SKILL.md)
    loads for a multi-product shop's discovery and product pages, and declines SEO-only work.
[^ads]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid search and other ad copy, and declines targeting, budgets and campaign setup.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, latency, regressions and performance budgets.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for a campaign landing page's conversion rate, and declines SEO-only work.
[^competitors]: [researching-competitors' SKILL.md](../../skills/research/researching-competitors/SKILL.md)
    loads for a rival's business, pricing and positioning, and declines auditing its website as a
    serving surface.
[^validation]: [validation.md](../../bench/marketing-search-visibility/validation.md) states that no
    live provider matrix has been run, marks no case passed, and lists SEO-T08 as "Do not load; that is
    landing-page work".
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports a skill with no file
    under `bench/results/<name>/` as `never` measured.
