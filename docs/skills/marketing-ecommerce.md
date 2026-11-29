---
title: marketing-ecommerce
subtitle: a multi-product shop's discovery, product truth, cart and checkout state, promotions, abandonment recovery and measurement against retained contribution
intent: |
  marketing-ecommerce exists so that a shop an agent plans, builds or grows helps the right shopper
  find, understand, buy, receive and buy again, with offers the business can substantiate, and is
  judged on retained contribution rather than gross sales or clicks.
---

**`marketing-ecommerce`** is the catalog's skill for planning, designing, building, reviewing,
operating and growing a multi-product online shop, from storefront navigation and search to checkout,
promotions, retention and shop A/B tests.[^description] A shop judged on gross sales, clicks,
add-to-carts or attributed revenue alone can report a win while an unprofitable promotion hides
behind higher sale-day revenue, or a rising add-to-cart rate hides worse purchases and
retention.[^opening][^promotions][^measure] marketing-ecommerce builds the shop as one commercial and operational
system, turns product and operating truth into a usable store, and measures browse-to-buy outcomes
against retained contribution.[^opening][^description] A dedicated campaign landing page belongs to
[designing-landing-pages](designing-landing-pages.md).[^landing]

## Scope

marketing-ecommerce covers storefront navigation, category and search discovery, merchandising,
product pages, carts, checkout, limited sales and promotions, inventory visibility, abandonment
recovery, post-purchase service, retention, ecommerce conversion rate and shop A/B
tests.[^description] Its core decision is the commerce contract: who owns each piece of product,
price, stock, order and refund state, and what counts as commercial truth, settled before any layout
or promotion is chosen.[^contract] For a build, redesign or growth program, marketing-ecommerce
delivers an implementation-ready package of eight parts, from the commerce brief to a verification
report.[^package]

## Neighboring work

marketing-ecommerce shares ecommerce product and category pages with marketing-search-visibility,
whose description lists them among the search work it loads for.[^search] A request to improve product
pages therefore matches both skills' triggers when the goal is not stated; marketing-ecommerce keeps
the journey after arrival and hands search and shopping-feed visibility over.[^demand] The rest of the
nearby work has one owner each:

| Work | Owner |
|---|---|
| A dedicated campaign landing page and its source-to-page message match | [designing-landing-pages](designing-landing-pages.md)[^landing][^demand] |
| Search and shopping-feed visibility, crawling and indexing | [marketing-search-visibility](marketing-search-visibility.md)[^search][^demand] |
| Form behavior, accessibility, responsive interaction states and rendered verification | [designing-ui-ux](designing-ui-ux.md), whose description leaves the storefront purchase journey to marketing-ecommerce[^journey][^ui] |
| Call and text consent, suppression, revocation and their evidence | [marketing-lead-compliance](marketing-lead-compliance.md)[^recovery][^compliance] |
| Cart, order, inventory, promotion and ledger schemas, transactions and locking | [designing-databases](designing-databases.md) and the skill for the project's engine[^dependency][^databases] |
| Payment intents, hosted checkout, webhooks, refunds, disputes and payouts | the project's payment integration and the processor's current PCI documentation, not a catalog skill[^journey] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | marketing-ecommerce defines, before choosing a layout or promotion, the audience, assortment and markets, names the owner and freshness rule for product, price, stock, delivery and order state, maps the journey including its failed, cancelled and refunded paths, and records the shop's constraints. | [Establish the commerce contract](../../skills/marketing/marketing-ecommerce/SKILL.md#establish-the-commerce-contract) | Not yet measured |
| R2 | marketing-ecommerce judges the shop on retained contribution, reconciled with accepted orders, cancellations, refunds, returns and costs, and never calls gross merchandise value profit or treats an analytics `purchase` event as retained value. | [Establish the commerce contract](../../skills/marketing/marketing-ecommerce/SKILL.md#establish-the-commerce-contract), [measurement-experiments-and-growth.md, Distinguish diagnostics from objectives](../../skills/marketing/marketing-ecommerce/references/measurement-experiments-and-growth.md#distinguish-diagnostics-from-objectives) | Not yet measured |
| R3 | marketing-ecommerce treats known-item search, browsing, feature or fit search, refinement, zero-results recovery and return to a list as distinct discovery jobs, keeps active filters and sort visible and restored on back navigation, never silently substitutes unrelated products, and names every menu item, category, filter, column and page section for what it holds. | [Make the assortment understandable](../../skills/marketing/marketing-ecommerce/SKILL.md#make-the-assortment-understandable), [discovery-merchandising-and-products.md, Make filters and sort state explicit](../../skills/marketing/marketing-ecommerce/references/discovery-merchandising-and-products.md#make-filters-and-sort-state-explicit) | Not yet measured |
| R4 | marketing-ecommerce resolves every entry route to the promised product and variant, updates identity, media, price, currency, stock, delivery and purchase state together when the variant changes, and shows the current price and its conditions near the buying action. | [Preserve product and offer truth](../../skills/marketing/marketing-ecommerce/SKILL.md#preserve-product-and-offer-truth), [discovery-merchandising-and-products.md, Preserve the promised variant on the product page](../../skills/marketing/marketing-ecommerce/references/discovery-merchandising-and-products.md#preserve-the-promised-variant-on-the-product-page) | Not yet measured |
| R5 | marketing-ecommerce shows only proof the business can substantiate, with ratings carrying a real count and provenance and scarcity coming from current salable inventory or a real promotion window, and suppresses an unsupported claim instead of fabricating reviews, badges, stock counts, demand messages or urgency. | [Preserve product and offer truth](../../skills/marketing/marketing-ecommerce/SKILL.md#preserve-product-and-offer-truth) | Not yet measured |
| R6 | marketing-ecommerce has the server revalidate price, promotion, stock, delivery and terms before accepting an order, and never treats a browser redirect, payment authorization or thank-you route as the accepted order. | [Design the purchase journey as recoverable state](../../skills/marketing/marketing-ecommerce/SKILL.md#design-the-purchase-journey-as-recoverable-state), [cart-checkout-and-operations.md, Preserve the cart without trusting it](../../skills/marketing/marketing-ecommerce/references/cart-checkout-and-operations.md#preserve-the-cart-without-trusting-it) | Not yet measured |
| R7 | marketing-ecommerce defaults to a prominent guest path, collects only the data the market and fulfillment method need, reveals known mandatory costs early, explains a promotion that did not apply, and never auto-adds a warranty, donation, subscription, insurance or accessory. | [Design the purchase journey as recoverable state](../../skills/marketing/marketing-ecommerce/SKILL.md#design-the-purchase-journey-as-recoverable-state), [cart-checkout-and-operations.md, Keep checkout short and truthful](../../skills/marketing/marketing-ecommerce/references/cart-checkout-and-operations.md#keep-checkout-short-and-truthful) | Not yet measured |
| R8 | marketing-ecommerce writes a promotion contract before publishing the creative, ends the offer consistently across every surface with a server-authoritative countdown that stays expired, never resets timers, invents viewers or compares against a price not genuinely offered, and judges the sale on incremental retained contribution. | [Run promotions as controlled commercial events](../../skills/marketing/marketing-ecommerce/SKILL.md#run-promotions-as-controlled-commercial-events), [measurement-experiments-and-growth.md, Measure promotions and limited sales incrementally](../../skills/marketing/marketing-ecommerce/references/measurement-experiments-and-growth.md#measure-promotions-and-limited-sales-incrementally) | Not yet measured |
| R9 | marketing-ecommerce separates browse, cart and checkout abandonment, payment failure and a pending order, fixes the actual barrier before offering a discount, cancels queued recovery after purchase or opt-out, measures recovery against a holdout, and never infers marketing SMS permission from a shipping phone number or labels promotional outreach transactional. | [Recover abandonment without manufacturing it](../../skills/marketing/marketing-ecommerce/SKILL.md#recover-abandonment-without-manufacturing-it), [cart-checkout-and-operations.md, Recover the correct abandonment stage](../../skills/marketing/marketing-ecommerce/references/cart-checkout-and-operations.md#recover-the-correct-abandonment-stage) | Not yet measured |
| R10 | marketing-ecommerce defines identity, eligibility, denominator, attribution, observation window and truth source for every metric, deduplicates purchase and refund events, and keeps sensitive payment data and unnecessary personal data out of analytics. | [Measure the complete store](../../skills/marketing/marketing-ecommerce/SKILL.md#measure-the-complete-store), [measurement-experiments-and-growth.md, Build a reconciled event contract](../../skills/marketing/marketing-ecommerce/references/measurement-experiments-and-growth.md#build-a-reconciled-event-contract) | Not yet measured |
| R11 | marketing-ecommerce repairs incorrect product, price, stock, order and measurement state before testing persuasion or scaling acquisition, writes an experiment brief before exposure, and does not present attribution as causal lift. | [Improve in dependency order](../../skills/marketing/marketing-ecommerce/SKILL.md#improve-in-dependency-order), [measurement-experiments-and-growth.md, Write an experiment brief before exposure](../../skills/marketing/marketing-ecommerce/references/measurement-experiments-and-growth.md#write-an-experiment-brief-before-exposure), [measurement-experiments-and-growth.md, Separate attribution from causality](../../skills/marketing/marketing-ecommerce/references/measurement-experiments-and-growth.md#separate-attribution-from-causality) | Not yet measured |
| R12 | marketing-ecommerce loads for planning, building, reviewing, operating or growing a multi-product online shop, and stays out of a dedicated campaign landing page, payment-processor implementation, SEO-only work, general growth analysis and generic UI work without a commerce journey. | [SKILL.md description](../../skills/marketing/marketing-ecommerce/SKILL.md) | Not yet measured |
| R13 | marketing-ecommerce removes inaccessible controls before improving decision information or testing persuasion, specifies accessibility behavior in its page specifications, and verifies keyboard and screen-reader behavior across representative journeys. | [Improve in dependency order](../../skills/marketing/marketing-ecommerce/SKILL.md#improve-in-dependency-order), [Produce an implementation-ready shop package](../../skills/marketing/marketing-ecommerce/SKILL.md#produce-an-implementation-ready-shop-package) | Not yet measured |
| R14 | marketing-ecommerce records consumer law, tax and processor rules among the shop's constraints and routes current jurisdiction-specific conclusions to qualified review rather than freezing them in storefront copy or code. | [Establish the commerce contract](../../skills/marketing/marketing-ecommerce/SKILL.md#establish-the-commerce-contract) | Not yet measured |

## Protected requirements

marketing-ecommerce protects eight requirements: guards on what shoppers are told and charged, on
order integrity, on shoppers' data and consent, on accessibility, and on legal conclusions.

- **R5, no fabricated proof or urgency.** SKILL.md's section
  [Preserve product and offer truth](../../skills/marketing/marketing-ecommerce/SKILL.md#preserve-product-and-offer-truth) states the rule
  without a separate reason: only proof the business can substantiate is shown, and an unsupported
  claim is suppressed rather than filled with fabricated reviews, badges, stock counts or urgency.
- **R8, no manufactured sale urgency.** SKILL.md's section
  [Run promotions as controlled commercial events](../../skills/marketing/marketing-ecommerce/SKILL.md#run-promotions-as-controlled-commercial-events)
  states the rule without a separate reason: no reset timer, invented viewer or purchase, comparison
  against a price not genuinely offered, or expired price kept visible to manufacture urgency.
- **R7, no auto-added cost.** SKILL.md's section
  [Design the purchase journey as recoverable state](../../skills/marketing/marketing-ecommerce/SKILL.md#design-the-purchase-journey-as-recoverable-state)
  states the rule without a separate reason: a warranty, donation, subscription, insurance or
  accessory is never auto-added, and known mandatory costs are revealed early.
- **R6, the server accepts the order.** cart-checkout-and-operations.md's sections
  [Preserve the cart without trusting it](../../skills/marketing/marketing-ecommerce/references/cart-checkout-and-operations.md#preserve-the-cart-without-trusting-it)
  and
  [Separate the state owners](../../skills/marketing/marketing-ecommerce/references/cart-checkout-and-operations.md#separate-the-state-owners)
  give the reason: Preserve the cart without trusting it never trusts client prices, discounts,
  stock or totals, and Separate the state owners treats a page, redirect, authorization or webhook
  as evidence for a payment transition, not the complete order.
- **R9, no inferred SMS permission.** SKILL.md's section
  [Recover abandonment without manufacturing it](../../skills/marketing/marketing-ecommerce/SKILL.md#recover-abandonment-without-manufacturing-it)
  gives the reason: call and text consent, suppression, revocation and evidence are a compliance
  gate, so marketing SMS permission is never inferred from a shipping phone number and promotional
  outreach is never labeled `transactional` to bypass consent.
- **R10, payment and personal data out of analytics.** SKILL.md's section
  [Measure the complete store](../../skills/marketing/marketing-ecommerce/SKILL.md#measure-the-complete-store) states the privacy rule
  without a separate reason: sensitive payment data and unnecessary personal data stay out of
  analytics.
- **R13, accessible storefront controls.** SKILL.md's section
  [Improve in dependency order](../../skills/marketing/marketing-ecommerce/SKILL.md#improve-in-dependency-order) states the accessibility
  rule without a separate reason: inaccessible controls are removed in step 2, before decision
  information, merchandising or offers are improved.
- **R14, legal conclusions to qualified review.** SKILL.md's section
  [Establish the commerce contract](../../skills/marketing/marketing-ecommerce/SKILL.md#establish-the-commerce-contract) states the rule
  without a separate reason: current jurisdiction-specific conclusions go to qualified review rather
  than into storefront copy or code.

## Benchmark history

marketing-ecommerce's results are listed in
[Benchmark history](../reports/benchmarks.md#marketing-ecommerce); no benchmark has been recorded for
marketing-ecommerce.[^no-result]

## Known gaps

marketing-ecommerce has no benchmark cases, so every requirement, R1 to R14, is Not yet
measured.[^no-cases] The overlap with
marketing-search-visibility on product and category pages has no routing case to settle it.[^search] designing-ui-ux covers form behavior and
accessibility in general but declines a storefront purchase journey, while marketing-ecommerce hands
those concerns to the project's UI design practice without naming a skill, so checkout form work
has no clean owner; no case tests it.[^journey][^ui]

[^description]: [SKILL.md, description](../../skills/marketing/marketing-ecommerce/SKILL.md) loads the
    skill for planning, designing, building, reviewing, operating or growing a multi-product online
    shop, and declines a dedicated campaign landing page, payment-processor implementation, SEO-only
    work, general growth analysis and generic UI work without a commerce journey.
[^opening]: [SKILL.md, opening](../../skills/marketing/marketing-ecommerce/SKILL.md#build-ecommerce-storefronts)
    builds the shop as one commercial and operational system and optimizes retained contribution, not
    gross sales, clicks, add-to-carts or attributed revenue in isolation.
[^promotions]: [SKILL.md, Run promotions as controlled commercial events](../../skills/marketing/marketing-ecommerce/SKILL.md#run-promotions-as-controlled-commercial-events)
    says higher sale-day revenue or average order value alone can hide an unprofitable promotion.
[^measure]: [SKILL.md, Measure the complete store](../../skills/marketing/marketing-ecommerce/SKILL.md#measure-the-complete-store)
    says a rising intermediate rate is not a win when purchase, contribution, delivery reliability,
    customer harm or retention worsens.
[^contract]: [SKILL.md, Establish the commerce contract](../../skills/marketing/marketing-ecommerce/SKILL.md#establish-the-commerce-contract)
    names the owner and freshness rule for each piece of commerce state and defines commercial truth
    before any layout or promotion.
[^package]: [SKILL.md, Produce an implementation-ready shop package](../../skills/marketing/marketing-ecommerce/SKILL.md#produce-an-implementation-ready-shop-package)
    lists the eight deliverables, from the commerce brief to the verification report.
[^journey]: [SKILL.md, Design the purchase journey as recoverable state](../../skills/marketing/marketing-ecommerce/SKILL.md#design-the-purchase-journey-as-recoverable-state)
    leaves payment processing to the project's payment integration and the processor's PCI
    documentation, and form behavior, accessibility and rendered verification to the project's UI
    design practice.
[^recovery]: [SKILL.md, Recover abandonment without manufacturing it](../../skills/marketing/marketing-ecommerce/SKILL.md#recover-abandonment-without-manufacturing-it)
    treats call and text consent, suppression, revocation and evidence as a compliance gate.
[^demand]: [SKILL.md, Grow qualified demand, not traffic alone](../../skills/marketing/marketing-ecommerce/SKILL.md#grow-qualified-demand-not-traffic-alone)
    calls search and shopping-feed visibility and a dedicated campaign page their own work, and keeps
    the journey after arrival with the storefront.
[^dependency]: [SKILL.md, Improve in dependency order](../../skills/marketing/marketing-ecommerce/SKILL.md#improve-in-dependency-order)
    calls cart, order, inventory, promotion and ledger schemas database design work for the project's
    engine.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for a campaign landing page or focused conversion path, and declines a multi-product
    storefront or checkout.
[^search]: [marketing-search-visibility's SKILL.md](../../skills/marketing/marketing-search-visibility/SKILL.md)
    loads for search visibility work, ecommerce product and category pages included.
[^ui]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for web UI and
    UX, forms and accessibility included, and declines a storefront purchase journey.
[^compliance]: [marketing-lead-compliance's SKILL.md](../../skills/marketing/marketing-lead-compliance/SKILL.md)
    loads for U.S. compliance gates on outbound calls and marketing SMS, consent, suppression and
    revocation.
[^databases]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for shaping a relational data model across engines, and declines engine-specific SQL.
[^no-cases]: [`bench/`](../../bench/) holds no `marketing-ecommerce` folder, so marketing-ecommerce
    has no benchmark cases.
[^no-result]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports marketing-ecommerce
    as `never` measured, because [`bench/results/`](../../bench/results/) holds no
    `marketing-ecommerce` folder.
