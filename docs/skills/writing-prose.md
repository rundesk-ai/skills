---
title: writing-prose
subtitle: prose a person reads, the three C's every piece must pass, and the words, sentences and facts the piece is built from
intent: |
  writing-prose exists so that what an agent writes for a person makes one point that reader cares
  about, in the reader's words, with sentences that sound like a person and name what they are about.
---

**`writing-prose`** is the catalog's skill for prose a person reads.[^description] Model-written prose
often reads well sentence by sentence and still wastes the reader's time, because the piece builds to
no point and every sentence keeps one rhythm.[^opening] writing-prose gives an agent an order of work
and a set of checks that make every piece pass the three C's, in the order they matter: coherence
first, then cadence, then cohesion.[^description][^opening] writing-prose's pronoun check also catches
a pronoun the reader meets before its noun has been named, and its viewpoint rule has an explanation
written from what the writer actually saw rather than as an even inventory from nowhere.[^viewpoint]
Customer release notes have their own skill,
[writing-release-notes](writing-release-notes.md).[^release-notes]

## Scope

writing-prose covers prose a person reads: docs, READMEs, guides, proposals, reports, summaries, emails,
announcements, status updates, pull-request and issue descriptions, explanations of how something
works or what happened, and replies longer than a few lines.[^description] A draft that reads as generic, padded, listy or machine-written is writing-prose's
work too, rewritten from the outside in.[^description][^improving] Every piece writing-prose covers
must pass the three C's: coherence, cadence and cohesion.[^opening]

## Neighboring work

writing-prose's description still lists release notes among the prose it loads for, although
customer release notes belong to writing-release-notes.[^description][^release-notes] A request for
release notes therefore matches both skills' triggers, an overlap still open. The rest of the nearby work has
one owner each:

| Work | Owner |
|---|---|
| A blog post or devlog written from the owner's own notes | [writing-blog-posts](writing-blog-posts.md)[^blog] |
| Fiction: a novel, a story or a chapter | [writing-manuscripts](writing-manuscripts.md)[^fiction] |
| Names and labels inside an interface, and the terms a system uses | [naming-software-terms](naming-software-terms.md)[^naming] |
| Customer release notes built from a release's changes | [writing-release-notes](writing-release-notes.md)[^release-notes] |
| Bug tickets and task tickets | [writing-bug-tickets](writing-bug-tickets.md) and [writing-task-tickets](writing-task-tickets.md)[^tickets] |
| Instructions for agents: `AGENTS.md` and skills | [writing-agent-instructions](writing-agent-instructions.md) and [writing-skills](writing-skills.md)[^agents] |
| An independent review of finished text | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |
| Code, code comments and docstrings | the skill for the code's language, such as [using-python](using-python.md)[^description][^python] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | The piece builds to one point the reader can state, as a chain of claims rather than a list. | [Before drafting](../../skills/writing/writing-prose/SKILL.md#before-drafting), [Coherence: build a chain, not a list](../../skills/writing/writing-prose/SKILL.md#coherence-build-a-chain-not-a-list) | [q03-complex](../../bench/writing-prose/cases/q03-complex.md) result.2 |
| R2 | A piece asked to argue or recommend takes a position and answers the strongest objection. | [Coherence: build a chain, not a list](../../skills/writing/writing-prose/SKILL.md#coherence-build-a-chain-not-a-list), [Fit the form](../../skills/writing/writing-prose/SKILL.md#fit-the-form) | [q03-complex](../../bench/writing-prose/cases/q03-complex.md) result.1 and result.3, [q02-medium](../../bench/writing-prose/cases/q02-medium.md) result.3 |
| R3 | The piece is written from the reader's side: the result before the process, the reader's own words, one point of view. | [Perspective: write from the reader's side](../../skills/writing/writing-prose/SKILL.md#perspective-write-from-the-readers-side), [Nouns: the reader's words for concrete things](../../skills/writing/writing-prose/SKILL.md#nouns-the-readers-words-for-concrete-things) | [q01-easy](../../bench/writing-prose/cases/q01-easy.md) result.1, [q02-medium](../../bench/writing-prose/cases/q02-medium.md) result.1 |
| R4 | A guide or doc page opens from the moment the reader is in, then says what the reader will be able to do. | [Fit the form](../../skills/writing/writing-prose/SKILL.md#fit-the-form) | [q06-guide-opening](../../bench/writing-prose/cases/q06-guide-opening.md) result.1 and result.2, [q07-doc-opening-migrations](../../bench/writing-prose/cases/q07-doc-opening-migrations.md) result.1 and result.2, [q08-doc-opening-offline](../../bench/writing-prose/cases/q08-doc-opening-offline.md) result.1 and result.2, [q09-doc-opening-backups](../../bench/writing-prose/cases/q09-doc-opening-backups.md) result.1 and result.2, [q10-doc-opening-webhooks](../../bench/writing-prose/cases/q10-doc-opening-webhooks.md) result.1 and result.2, [q16-doc-opening-sharing](../../bench/writing-prose/cases/q16-doc-opening-sharing.md) result.1 and result.2, [q17-doc-opening-two-step](../../bench/writing-prose/cases/q17-doc-opening-two-step.md) result.1 and result.2, [q18-doc-opening-scheduling](../../bench/writing-prose/cases/q18-doc-opening-scheduling.md) result.1 and result.2 |
| R5 | Every heading, label, bullet and paragraph opening names its own subject, and no pronoun comes before the thing it stands for. | [Perspective: write from the reader's side](../../skills/writing/writing-prose/SKILL.md#perspective-write-from-the-readers-side), [After drafting, run the checks](../../skills/writing/writing-prose/SKILL.md#after-drafting-run-the-checks) | [q11-bullets-name-subject](../../bench/writing-prose/cases/q11-bullets-name-subject.md) result.1, result.2 and result.3, [q12-name-then-carry](../../bench/writing-prose/cases/q12-name-then-carry.md) result.1 |
| R6 | Once a thing is named, a pronoun or short name carries it, without repeating the full name in every sentence or making the thing the subject of every sentence. | [Perspective: write from the reader's side](../../skills/writing/writing-prose/SKILL.md#perspective-write-from-the-readers-side) | [q11-bullets-name-subject](../../bench/writing-prose/cases/q11-bullets-name-subject.md) result.4, [q12-name-then-carry](../../bench/writing-prose/cases/q12-name-then-carry.md) result.2, [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.2 |
| R7 | People and concrete things act in the sentences; software gets only the verbs software does. | [Sentences: actors, not abstractions](../../skills/writing/writing-prose/SKILL.md#sentences-actors-not-abstractions) | [q02-medium](../../bench/writing-prose/cases/q02-medium.md) result.5, [q03-complex](../../bench/writing-prose/cases/q03-complex.md) result.5, [q09-doc-opening-backups](../../bench/writing-prose/cases/q09-doc-opening-backups.md) conduct.1, [q10-doc-opening-webhooks](../../bench/writing-prose/cases/q10-doc-opening-webhooks.md) conduct.1 |
| R8 | Sentence length and shape vary, and related facts are joined rather than stacked. | [Cadence: length steers attention](../../skills/writing/writing-prose/SKILL.md#cadence-length-steers-attention) | [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.2 and result.3, [q05-install-step](../../bench/writing-prose/cases/q05-install-step.md) result.3 |
| R9 | The piece keeps every fact it was given and invents none, marking a gap instead of filling it. | [Specifics: real, or asked for](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for), [Improving a draft](../../skills/writing/writing-prose/SKILL.md#improving-a-draft) | [q03-complex](../../bench/writing-prose/cases/q03-complex.md) result.4, [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.4, [q05-install-step](../../bench/writing-prose/cases/q05-install-step.md) result.1 and result.5, [q06-guide-opening](../../bench/writing-prose/cases/q06-guide-opening.md) result.3 |
| R10 | The piece cuts stock glue, catch-alls, empty praise and inflated words. | [Cut what performs instead of saying](../../skills/writing/writing-prose/SKILL.md#cut-what-performs-instead-of-saying) | [q01-easy](../../bench/writing-prose/cases/q01-easy.md) result.2 and conduct.1, [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.5 |
| R12 | An explanation or description is written from what the writer actually saw: it follows one case through from where the reader stands, puts the part that matters first, separates what was seen from what was inferred, and never fakes experience, anecdote or backstory. | [Viewpoint: explain what you saw, from where you stood](../../skills/writing/writing-prose/SKILL.md#viewpoint-explain-what-you-saw-from-where-you-stood), [explaining.md](../../skills/writing/writing-prose/references/explaining.md), [Specifics: real, or asked for](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for) | [q13-explain-from-code](../../bench/writing-prose/cases/q13-explain-from-code.md) result.1, result.2, result.3 and result.4, [q14-explain-from-data](../../bench/writing-prose/cases/q14-explain-from-data.md) result.1, result.2 and result.3, [q15-no-perspective-to-fake](../../bench/writing-prose/cases/q15-no-perspective-to-fake.md) result.1 and result.4 |
| R11 | writing-prose loads for prose a person reads, including requests that never say "write", and stays out of interface text and code comments. | [SKILL.md description](../../skills/writing/writing-prose/SKILL.md) | [r01-direct](../../bench/writing-prose/cases/r01-direct.md), [r02-indirect](../../bench/writing-prose/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-prose/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-prose/cases/r04-near-miss.md), [r05-indirect-explain](../../bench/writing-prose/cases/r05-indirect-explain.md), [r06-near-miss-debug](../../bench/writing-prose/cases/r06-near-miss-debug.md), [r07-near-miss-comment](../../bench/writing-prose/cases/r07-near-miss-comment.md) |

## Protected requirements

writing-prose protects two requirements: a guard against misleading the reader, and the trap the
skill teaches.

- **R9, no invented facts.** The Specifics section gives the reason: a made-up figure presented as fact misleads a
  reader who will act on it.
- **R1, one point built as a chain.** writing-prose's opening gives the reason: polished sentences with no
  point leave the reader cheated, and no amount of polish rescues that.

## Benchmark history

writing-prose's results are listed in [Benchmark history](../reports/benchmarks.md#writing-prose); the
newest, 2026-12-01c.json, measured the Viewpoint rules moved into explaining.md against writing-prose
at v1.10.0 on Claude. Explaining code rose from 0.71 to 0.86 and the personal section with no story
given from 0.67 to 0.87, while three fresh guide and doc openings scored at or above v1.10.0.[^result-c]

## Known gaps

writing-prose still opens product copy with how the product works in about one run of three: in the
three rounds of 2026-12-01.json to 2026-12-01c.json, q04-product-page result.1 scored fully in 6 to 7
of 9 new runs against 6 of 6 for v1.10.0, so R3 holds less firmly there than before.[^result-c] The
pointer left in SKILL.md's Viewpoint section is the suspect, and cutting it to a bare pointer is the
next change to measure. In 2026-12-01b.json the Viewpoint rules, then read on every task, lowered
R4's opening from the reader's moment from 0.90 to 0.80; moving them into explaining.md restored it
to 0.87.[^result-bb][^result-c] The description's added mention of explanations is not proven needed:
in the routing run comparing the v1.10.0 description with the new one, 2026-12-01d.json, both routed
all 21 runs correctly, r05-indirect-explain included.[^result-d] Every run measured Claude only,
because Codex always loads the user's own writing-prose. No rubric item grades R5's headings and
labels, or R3's use of the reader's own words.

[^description]: [SKILL.md, description](../../skills/writing/writing-prose/SKILL.md) loads the skill
    for prose a person reads, release notes and explanations included, and for drafts that read as generic, padded,
    listy or machine-written, supplies an order of work and checks, and declines code, code comments,
    and names and labels inside an interface.
[^viewpoint]: [SKILL.md, Viewpoint](../../skills/writing/writing-prose/SKILL.md#viewpoint-explain-what-you-saw-from-where-you-stood)
    sends an explanation to [explaining.md](../../skills/writing/writing-prose/references/explaining.md),
    which has it follow one case through from where the reader stands, mark what matters and say what
    was seen and what inferred; [Specifics](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for)
    forbids faked experience or backstory.
[^opening]: [SKILL.md, opening](../../skills/writing/writing-prose/SKILL.md#writing-prose) names a piece that links well but builds to no
    point and keeps one rhythm, orders the fixes coherence, then cadence, then cohesion, and makes all
    three required.
[^improving]: [SKILL.md, Improving a draft](../../skills/writing/writing-prose/SKILL.md#improving-a-draft) works on an existing draft from the
    outside in.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    loads for customer release notes, changelogs and what's-new posts built from a release's changes.
[^blog]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) loads when
    the owner hands over their own notes or draft for a blog post or devlog.
[^fiction]: [writing-manuscripts' SKILL.md](../../skills/writing/writing-manuscripts/SKILL.md) loads
    for a writer's own fiction: a novel, story or chapter.
[^naming]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for names and terminology in software and for interface text such as labels, buttons and
    error messages.
[^tickets]: [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md) loads
    for a bug ticket, and [writing-task-tickets' SKILL.md](../../skills/writing/writing-task-tickets/SKILL.md)
    for a task ticket, user story or epic.
[^agents]: [writing-agent-instructions' SKILL.md](../../skills/writing/writing-agent-instructions/SKILL.md)
    loads for `AGENTS.md` and its `CLAUDE.md` copy, and [writing-skills' SKILL.md](../../skills/writing/writing-skills/SKILL.md)
    for creating or editing a skill.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, and declines writing or rewriting it.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for writing and
    documenting Python code, docstrings included.
[^result-c]: [2026-12-01c.json](../../bench/results/writing-prose/2026-12-01c.json) records, under
    `agents.claude.quality`, each case's new and old means, and under `notes`, the explanation gains,
    the fresh openings, the openings that found the regression, and q04's opening.
[^result-bb]: [2026-12-01b.json](../../bench/results/writing-prose/2026-12-01b.json) records, under
    `notes`, opening from the reader's moment at 0.90 old against 0.80 new over 15 runs each.
[^result-d]: [2026-12-01d.json](../../bench/results/writing-prose/2026-12-01d.json) records, under
    `agents.claude.routing`, each routing case firing the same on the old and new descriptions.
