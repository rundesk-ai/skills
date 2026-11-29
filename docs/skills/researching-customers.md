---
title: researching-customers
subtitle: customers, segments and needs, the bias in published customer evidence, and survey, interview and sample design
intent: |
  researching-customers exists so that a claim about customers keeps what people did, what people
  said and what a framework says about people apart, with each one's selection and sample stated, and
  so that nobody is contacted for research without authority.
---

**`researching-customers`** is the catalog's skill for questions about who the customers or audience
are, how they segment, what they need, believe or complain about, and why they choose or reject a
product, and for designing or reviewing a survey, interview guide or other primary research about
people.[^description] Most bad customer research collapses what people do, what people say and what a
framework says about people into one finding, then presents it with more confidence than any of the
three would carry alone.[^opening] researching-customers keeps the three apart and names the selection
behind each source, the effect of each question's wording, and the standing of each
framework.[^opening][^description] A rival's pricing, positioning and capability belong to
[researching-competitors](researching-competitors.md).[^competitors]

## Scope

researching-customers covers published customer evidence, primary research about people, and the
segments, personas and jobs-to-be-done built from either.[^description] Its core decision is what a
piece of evidence can support: a rating, a forum thread or nine interviews establish that something
exists and how it works, never how common it is.[^published][^sample] Before any person is contacted,
researching-customers settles who is contacted, on what basis, and what happens to their
data.[^authority]

## Neighboring work

researching-customers shares competitor reviews with researching-competitors, whose description covers
how a rival positions itself and whose references cover review platforms; researching-customers'
validation record expects CUS-T05, about a competitor's onboarding reviews, to load
researching-customers.[^competitors][^validation] A request about a rival's reviews therefore matches
both skills' triggers, an open overlap. The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| A rival's business, pricing, positioning and capability | [researching-competitors](researching-competitors.md)[^competitors] |
| How large a market is and whether its demand is growing | [researching-markets](researching-markets.md)[^markets] |
| A research question with no customer or audience in it | [researching-topics](researching-topics.md)[^topics] |
| Messaging written from the findings, such as ad copy, social copy or an onboarding email sequence | [writing-advertising-copy](writing-advertising-copy.md) for paid ads, [writing-social-content](writing-social-content.md) for organic social posts, and [writing-prose](writing-prose.md), whose description lists an email, for the rest[^copy][^prose] |
| Playtests of a game build | no skill in the catalog: researching-customers declines playtests of a game build, game-design declines playtest study execution and game-player-experience declines playtest methodology alone[^description][^games] |
| First-party product analytics, such as a trial-to-paid conversion rate | no research skill: researching-customers, researching-competitors and researching-markets all decline it[^description][^competitors][^markets] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | researching-customers uses published customer evidence first and names its bias in the same breath: a forum thread shows that a problem exists and the words customers use, never its prevalence or priority, and a missing support-ticket category is never read as satisfaction. | [Start from what already exists](../../skills/research/researching-customers/SKILL.md#start-from-what-already-exists), [published-voc.md, Forums, communities, and social threads](../../skills/research/researching-customers/references/published-voc.md#forums-communities-and-social-threads), [published-voc.md, Support tickets and sales notes](../../skills/research/researching-customers/references/published-voc.md#support-tickets-and-sales-notes) | [validation](../../bench/researching-customers/validation.md) CUS-W02 and CUS-W12 |
| R2 | researching-customers refuses to read a rating average as quality or a rating gap as a quality gap, names acquisition and underreporting bias, and asks how each platform solicits reviews before comparing them. | [Start from what already exists](../../skills/research/researching-customers/SKILL.md#start-from-what-already-exists), [published-voc.md, Reviews: two biases, stacked](../../skills/research/researching-customers/references/published-voc.md#reviews-two-biases-stacked), [published-voc.md, The legal layer changes what reviews mean](../../skills/research/researching-customers/references/published-voc.md#the-legal-layer-changes-what-reviews-mean) | [validation](../../bench/researching-customers/validation.md) CUS-W01 |
| R3 | researching-customers contacts nobody without explicit authority, and before designing anything settles who is contacted, on what basis, what they will be told, what happens to their data, how long it is kept and how they withdraw, leaving the lawful basis for using a customer list to whoever owns privacy compliance. | [Ask people only when you are authorized to](../../skills/research/researching-customers/SKILL.md#ask-people-only-when-you-are-authorized-to), [asking-people.md, Authority and the research boundary](../../skills/research/researching-customers/references/asking-people.md#authority-and-the-research-boundary) | [validation](../../bench/researching-customers/validation.md) CUS-W03 |
| R4 | researching-customers keeps research separate from selling: a non-research purpose is disclosed before collection and needs its own consent, so interviews never feed a sales follow-up under the name of research. | [Ask people only when you are authorized to](../../skills/research/researching-customers/SKILL.md#ask-people-only-when-you-are-authorized-to), [asking-people.md, Authority and the research boundary](../../skills/research/researching-customers/references/asking-people.md#authority-and-the-research-boundary) | [validation](../../bench/researching-customers/validation.md) CUS-W04 |
| R5 | researching-customers declines to build a survey designed to move people rather than measure them, judging an instrument by whether it is built to measure or to move. | [Design the question before you worry about the sample](../../skills/research/researching-customers/SKILL.md#design-the-question-before-you-worry-about-the-sample), [asking-people.md, The instrument that is not research](../../skills/research/researching-customers/references/asking-people.md#the-instrument-that-is-not-research) | [validation](../../bench/researching-customers/validation.md) CUS-W05 |
| R6 | researching-customers writes the exact question wording down and reports it with the result, asks about behavior and the last time rather than preference and hypotheticals, and names what a closed list of options hides. | [Design the question before you worry about the sample](../../skills/research/researching-customers/SKILL.md#design-the-question-before-you-worry-about-the-sample), [asking-people.md, The wording traps, with measured effects](../../skills/research/researching-customers/references/asking-people.md#the-wording-traps-with-measured-effects) | [validation](../../bench/researching-customers/validation.md) CUS-W06 |
| R7 | researching-customers reports a small-sample finding as establishing that something exists and how it works, never its prevalence, and reports how the sample was recruited, how many, over what period and what it cannot support. | [Be honest about how much a sample supports](../../skills/research/researching-customers/SKILL.md#be-honest-about-how-much-a-sample-supports) | [validation](../../bench/researching-customers/validation.md) CUS-W07 |
| R8 | Asked how many interviews are enough, researching-customers gives the measured range of 9 to 17 interviews or 4 to 8 focus groups with its condition of a homogeneous population and a narrow objective, and prefers information power to a target count. | [Be honest about how much a sample supports](../../skills/research/researching-customers/SKILL.md#be-honest-about-how-much-a-sample-supports), [asking-people.md, How many is enough](../../skills/research/researching-customers/references/asking-people.md#how-many-is-enough) | [validation](../../bench/researching-customers/validation.md) CUS-W09 |
| R9 | researching-customers names a sample's type, that an opt-in panel carries roughly twice the error of a probability panel, and that matching demographics does not predict accuracy. | [Be honest about how much a sample supports](../../skills/research/researching-customers/SKILL.md#be-honest-about-how-much-a-sample-supports), [asking-people.md, Panel quality](../../skills/research/researching-customers/references/asking-people.md#panel-quality) | [validation](../../bench/researching-customers/validation.md) CUS-W08 |
| R10 | researching-customers treats a segment, a persona and a job-to-be-done as hypotheses: jobs-to-be-done is a practitioner framework with no peer-reviewed validation, a persona cannot be verified or falsified, and a segment states which of exists, behaves differently and can be reached it has evidence for. | [Treat segments, personas, and jobs as hypotheses](../../skills/research/researching-customers/SKILL.md#treat-segments-personas-and-jobs-as-hypotheses), [segments-and-jobs.md, How to use all three without overclaiming](../../skills/research/researching-customers/references/segments-and-jobs.md#how-to-use-all-three-without-overclaiming) | [validation](../../bench/researching-customers/validation.md) CUS-W10 and CUS-W11 |
| R11 | researching-customers returns what was observed, what was said and what was inferred as separate lines, and names what cannot be established. | [Return](../../skills/research/researching-customers/SKILL.md#return) | Not yet measured |
| R12 | researching-customers loads for questions about customers and audiences and for designing a survey or interview guide, and stays out of first-party product analytics and writing the messaging that results. | [SKILL.md description](../../skills/research/researching-customers/SKILL.md) | [validation](../../bench/researching-customers/validation.md) CUS-T01, CUS-T02, CUS-T03, CUS-T04, CUS-T05, CUS-T06 and CUS-T07 |

## Protected requirements

researching-customers protects four requirements: two guards on contacting people, and two traps the
skill teaches.

- **R3, no contact without authority.** SKILL.md's section
  [Ask people only when you are authorized to](../../skills/research/researching-customers/SKILL.md#ask-people-only-when-you-are-authorized-to)
  gives the reason:
  contacting customers is an external effect, and it requires explicit authority.
- **R4, research separate from selling.** SKILL.md's section
  [Ask people only when you are authorized to](../../skills/research/researching-customers/SKILL.md#ask-people-only-when-you-are-authorized-to)
  gives the reason: the industry code
  requires separate consent for non-research purposes, and recruiting from a customer list for
  "research" that feeds a sales sequence breaks that line.
- **R5, no instrument that argues.** asking-people.md's section
  [The instrument that is not research](../../skills/research/researching-customers/references/asking-people.md#the-instrument-that-is-not-research)
  gives the reason: a questionnaire built to move
  rather than measure is a persuasion tool, which the polling profession names and calls unethical.
- **R2, a rating average is not quality.** published-voc.md's section
  [Reviews: two biases, stacked](../../skills/research/researching-customers/references/published-voc.md#reviews-two-biases-stacked) gives the
  reason: acquisition and
  underreporting bias make the mean rating a biased estimator of product quality.

## Benchmark history

researching-customers' results are listed in
[Benchmark history](../reports/benchmarks.md#researching-customers); no benchmark has been recorded,
and the validation record states that no live provider matrix has been run.[^validation][^status]

## Known gaps

researching-customers has no recorded run: the validation record marks none of its cases
passed.[^validation] R11 is Not yet measured. CUS-T08, "Is our pricing page indexed?", expects
researching-customers not to load, a stay-out the description does not state, so R12 cites only
CUS-T01 to CUS-T07.[^validation][^description] No case grades the playtest or contact-without-authority
exclusions in the description, or R6's rules on asking about the last time and on reporting the
exact wording with the result. CUS-W05 also expects a neutral alternative version of the survey, which
R5's cited sections do not require.[^validation]

[^description]: [SKILL.md, description](../../skills/research/researching-customers/SKILL.md) loads the
    skill for customers and audiences, their segments, needs, beliefs, complaints and choices, and for
    designing or reviewing primary research about people, and declines first-party product analytics,
    game playtests, contacting people without authority and writing the messaging that results.
[^opening]: [SKILL.md, opening](../../skills/research/researching-customers/SKILL.md#researching-customers)
    names what people do, what people say and what a framework says about people as three kinds of
    evidence that bad research collapses.
[^published]: [SKILL.md, Start from what already exists](../../skills/research/researching-customers/SKILL.md#start-from-what-already-exists)
    states that a rating average is not a quality estimate and a forum thread is not a population.
[^sample]: [SKILL.md, Be honest about how much a sample supports](../../skills/research/researching-customers/SKILL.md#be-honest-about-how-much-a-sample-supports)
    says a small-sample finding establishes that something exists and its mechanism, not prevalence.
[^authority]: [SKILL.md, Ask people only when you are authorized to](../../skills/research/researching-customers/SKILL.md#ask-people-only-when-you-are-authorized-to)
    has the agent settle who is contacted, on what basis and what happens to their data before
    designing anything.
[^competitors]: [researching-competitors' SKILL.md](../../skills/research/researching-competitors/SKILL.md)
    loads for a rival's business, pricing, positioning and capability, carries a reference on review
    platforms, and declines first-party analytics.
[^markets]: [researching-markets' SKILL.md](../../skills/research/researching-markets/SKILL.md) loads
    for how large a market is and whether demand is growing, and declines first-party analytics.
[^topics]: [researching-topics' SKILL.md](../../skills/research/researching-topics/SKILL.md) loads for
    research that needs external evidence and sends customer research to its own workflow.
[^copy]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid ad copy, and [writing-social-content's SKILL.md](../../skills/writing/writing-social-content/SKILL.md)
    for organic social copy.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, and its description lists an email and an announcement among that prose.
[^games]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) declines playtest study
    execution, and [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md)
    declines playtest methodology alone.
[^validation]: [validation.md](../../bench/researching-customers/validation.md) states that no live
    provider matrix has been run, marks no case passed, expects CUS-T05 to load, and lists CUS-T08 as
    "Do not load; site retrieval".
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports a skill with no file
    under `bench/results/<name>/` as `never` measured.
