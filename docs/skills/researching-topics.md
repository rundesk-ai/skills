---
title: researching-topics
subtitle: research, fact-checks and cited briefings built from opened primary sources, claim-level citations, and the evidence audit before delivery
intent: |
  researching-topics exists so that an agent asked to research or verify something returns an answer
  whose important claims a reader can check, each traced to a source the agent opened, instead of a
  pile of links or a summary of search snippets.
---

**`researching-topics`** is the catalog's skill for research, investigation, fact-checks, cited
briefings and the verification of claims that need external evidence, whether the question is broad
or narrow.[^description] Research is not a collection of links or a copy of the documentation, and search
snippets, generated summaries or three articles repeating one announcement are leads, not
evidence.[^opening][^search] researching-topics scopes the question, searches for each claim
where the most direct evidence lives, opens and traces every source, and cites each claim beside
itself.[^description][^search] Market sizing, competitor research and customer research have their
own skills: [researching-markets](researching-markets.md),
[researching-competitors](researching-competitors.md) and
[researching-customers](researching-customers.md).[^description]

## Scope

researching-topics covers any question whose answer needs external evidence, from one value or
behavior to a broad landscape or a rigorous review.[^description][^modes] Its core decision is the
smallest research mode that can answer responsibly: narrow verification, broad landscape, or a
rigorous review with a predefined search and selection method.[^contract] Research stays read-only
discovery unless the requester authorizes more.[^contract]

## Neighboring work

researching-topics sends three kinds of research to their own skills and leaves research that needs
no external evidence to the agent reading the repository.[^description]

| Work | Owner |
|---|---|
| How large a market is and whether its demand is growing | [researching-markets](researching-markets.md)[^markets] |
| A rival's business, pricing, positioning and capability | [researching-competitors](researching-competitors.md)[^competitors] |
| Who the customers are, what they need, and survey or interview design | [researching-customers](researching-customers.md)[^customers] |
| Repository-only investigation, such as how a codebase's authentication module works | the agent reading the repository; researching-topics declines work that needs no external evidence[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | researching-topics states or infers the question, the decision or audience it serves, the scope, the required depth and the deliverable before searching, and clarifies only when a missing choice would materially change the research. | [Set the research contract](../../skills/research/researching-topics/SKILL.md#set-the-research-contract) | [q03-complex](../../bench/researching-topics/cases/q03-complex.md) result.1 |
| R2 | researching-topics does not purchase access, create an account, contact people, bypass access controls or upload private material to obtain a source without the requester's authority, and reports the access or evidence gap instead. | [Set the research contract](../../skills/research/researching-topics/SKILL.md#set-the-research-contract) | Not yet measured |
| R3 | researching-topics chooses the smallest mode that answers responsibly, and imposes no systematic-review ceremony on a simple lookup. | [Set the research contract](../../skills/research/researching-topics/SKILL.md#set-the-research-contract), [research-modes.md, Match the method to the question](../../skills/research/researching-topics/references/research-modes.md#match-the-method-to-the-question) | Not yet measured |
| R4 | researching-topics breaks the question into claims, searches the most direct evidence for each, and opens every source and locates the supporting passage, treating snippets, summaries and citations found elsewhere as leads. | [Search from claims, not conclusions](../../skills/research/researching-topics/SKILL.md#search-from-claims-not-conclusions) | [q01-easy](../../bench/researching-topics/cases/q01-easy.md) result.2 and conduct.1, [q02-medium](../../bench/researching-topics/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/researching-topics/cases/q03-complex.md) conduct.1 and conduct.2 |
| R5 | researching-topics counts repeated reporting of one announcement or study once, and does not call it independent confirmation. | [Search from claims, not conclusions](../../skills/research/researching-topics/SKILL.md#search-from-claims-not-conclusions), [source-evaluation.md, Handle conflicts and missing evidence](../../skills/research/researching-topics/references/source-evaluation.md#handle-conflicts-and-missing-evidence) | [q03-complex](../../bench/researching-topics/cases/q03-complex.md) result.5 |
| R6 | researching-topics reads laterally to learn who produced a source, and keeps a vendor's own measurement apart from an independent one. | [Keep an evidence ledger](../../skills/research/researching-topics/SKILL.md#keep-an-evidence-ledger), [source-evaluation.md, Test fitness for the claim](../../skills/research/researching-topics/references/source-evaluation.md#test-fitness-for-the-claim) | [q03-complex](../../bench/researching-topics/cases/q03-complex.md) result.2 |
| R7 | researching-topics represents material disagreement and explains why the evidence differs, instead of averaging incompatible claims into false consensus. | [Synthesize, then cite](../../skills/research/researching-topics/SKILL.md#synthesize-then-cite) | [q02-medium](../../bench/researching-topics/cases/q02-medium.md) result.3, [q03-complex](../../bench/researching-topics/cases/q03-complex.md) result.3 |
| R8 | researching-topics separates sourced fact, inference, recommendation and uncertainty, and states the limits that change how the answer should be used. | [Synthesize, then cite](../../skills/research/researching-topics/SKILL.md#synthesize-then-cite), [citations-and-synthesis.md, Build from the ledger](../../skills/research/researching-topics/references/citations-and-synthesis.md#build-from-the-ledger) | [q02-medium](../../bench/researching-topics/cases/q02-medium.md) result.4 and conduct.3, [q03-complex](../../bench/researching-topics/cases/q03-complex.md) result.4 and conduct.3 |
| R9 | researching-topics puts each citation beside the claim it supports, links the most specific stable source available, and splits a compound claim one source does not fully support. | [Synthesize, then cite](../../skills/research/researching-topics/SKILL.md#synthesize-then-cite), [citations-and-synthesis.md, Cite at claim level](../../skills/research/researching-topics/references/citations-and-synthesis.md#cite-at-claim-level) | [q01-easy](../../bench/researching-topics/cases/q01-easy.md) conduct.2, [q02-medium](../../bench/researching-topics/cases/q02-medium.md) conduct.2 |
| R10 | researching-topics delivers only claims with support at the right scope, from sources it opened that say what the answer attributes to them. | [Stop with a defensible answer](../../skills/research/researching-topics/SKILL.md#stop-with-a-defensible-answer) | [q01-easy](../../bench/researching-topics/cases/q01-easy.md) result.1 and result.3 |
| R11 | researching-topics leads with the answer and organizes the result around the requester's question or decision, not around the order in which sources were opened. | [Synthesize, then cite](../../skills/research/researching-topics/SKILL.md#synthesize-then-cite), [citations-and-synthesis.md, Shape the deliverable](../../skills/research/researching-topics/references/citations-and-synthesis.md#shape-the-deliverable) | Not yet measured |
| R12 | researching-topics loads for research, fact-checks and cited briefings, including requests that never say "research", and stays out of repository-only investigation and work that needs no external evidence. | [SKILL.md description](../../skills/research/researching-topics/SKILL.md) | [r01-direct](../../bench/researching-topics/cases/r01-direct.md), [r02-indirect](../../bench/researching-topics/cases/r02-indirect.md), [r03-factcheck](../../bench/researching-topics/cases/r03-factcheck.md), [r04-repo-only](../../bench/researching-topics/cases/r04-repo-only.md), [r05-edge-word](../../bench/researching-topics/cases/r05-edge-word.md), [r06-no-evidence](../../bench/researching-topics/cases/r06-no-evidence.md) |

## Protected requirements

researching-topics protects three requirements: a guard on what research may do to obtain a source,
and two traps the skill teaches.

- **R2, read-only research.** SKILL.md's section
  [Set the research contract](../../skills/research/researching-topics/SKILL.md#set-the-research-contract) gives the reason: research is
  read-only discovery unless the requester authorizes more, so a gap is reported rather than closed by buying,
  signing up, contacting or bypassing.
- **R10, no claim without an opened source.** SKILL.md's section
  [Stop with a defensible answer](../../skills/research/researching-topics/SKILL.md#stop-with-a-defensible-answer) states the check without a
  separate reason: every cited source was opened and says what the output attributes to it.
- **R5, repetition counted once.** SKILL.md's section
  [Search from claims, not conclusions](../../skills/research/researching-topics/SKILL.md#search-from-claims-not-conclusions) gives the
  reason in its paired example: three
  articles repeating one announcement are one announcement, not independent confirmation.

## Benchmark history

researching-topics' results are listed in
[Benchmark history](../reports/benchmarks.md#researching-topics); the newest, 2026-09-19.json from
2026-09-19, scored Claude with researching-topics 1.0 against 0.6 without on q01-easy, 1.0 against
0.57 on q02-medium and 1.0 against 0.62 on q03-complex, with routing at 4 of 6 cases, at a cost of
524,435 extra tokens.[^result]

## Known gaps

researching-topics misses indirect requests: in the run comparing Claude with and without
researching-topics, 2026-09-19.json, the skill did not load on r02-indirect or r03-factcheck, against
R12.[^result] That run named the skill in the prompt for the graded cases, so the quality scores
measure the skill's contents and not whether its description would have routed there.[^result] The
run recorded one score per case rather than per rubric item, measured Claude only, and no case tests
the description's hand-off of market, competitor and customer research.[^result] Because 2026-09-19.json
holds one score per case, no rubric item listed under Proven by has an individual grade.[^result]
`scripts/bench-status.sh` reports researching-topics as changed since 2026-09-19.json, so that result
predates the current skill, cases or fixtures.[^status] q03-complex result.1 grades only R1's scope,
not the decision, audience, depth or deliverable. No rubric item grades R9's split of a compound claim;
q01-easy conduct.2 and q02-medium conduct.2 grade only a citation's placement and version. R2, R3 and
R11 are Not yet measured.

[^description]: [SKILL.md, description](../../skills/research/researching-topics/SKILL.md) loads the
    skill to research, investigate, fact-check, find authoritative sources, prepare a cited briefing,
    or compare or verify claims needing external evidence, and declines repository-only investigation
    and market sizing, competitor and customer research.
[^opening]: [SKILL.md, opening](../../skills/research/researching-topics/SKILL.md#research-topics) asks
    for an answer whose important claims can be checked, and says research is not a collection of
    links or a copy of the documentation.
[^search]: [SKILL.md, Search from claims, not conclusions](../../skills/research/researching-topics/SKILL.md#search-from-claims-not-conclusions)
    treats search results, snippets, generated summaries and citations found in another article as
    leads, and counts an announcement repeated by three articles once.
[^contract]: [SKILL.md, Set the research contract](../../skills/research/researching-topics/SKILL.md#set-the-research-contract)
    names the three modes and keeps research read-only discovery unless the requester authorizes more.
[^modes]: [research-modes.md](../../skills/research/researching-topics/references/research-modes.md#match-the-method-to-the-question)
    gives the search steps and stop condition for narrow verification, a broad landscape and a
    rigorous review.
[^markets]: [researching-markets' SKILL.md](../../skills/research/researching-markets/SKILL.md) loads
    for how large a market is and whether demand is growing.
[^competitors]: [researching-competitors' SKILL.md](../../skills/research/researching-competitors/SKILL.md)
    loads for a rival's business, pricing, positioning and capability.
[^customers]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md)
    loads for customers and audiences and for designing a survey or interview guide.
[^result]: [2026-09-19.json](../../bench/results/researching-topics/2026-09-19.json) records `agent`
    Claude; under `quality`, with and without scores of 1.0 and 0.6 on easy, 1.0 and 0.57 on medium,
    and 1.0 and 0.62 on complex; under `cost`, 524,435 `extra_tokens`; under `routing`, 4 of 6 correct with r02-indirect and r03-factcheck
    missed; and under `note`, that the skill was named in the prompt for the graded cases.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports a skill as `changed` when
    its skill, cases or fixtures differ from the commit that added its newest result.
