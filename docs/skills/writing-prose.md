---
title: writing-prose
subtitle: the English layer for any text a person reads, the three C's every piece must pass, and the tells of machine-written prose it keeps out
intent: |
  writing-prose exists so that anything an agent writes for a person, from a report to one line of
  interface text, makes sense to that reader on one read and sounds like a person wrote it, not a
  model.
---

**`writing-prose`** is the catalog's English layer: it loads whenever an agent writes text a person
will read, alongside whatever skill owns that text's form.[^description] Model-written text is slop
even with every tic removed, because its sentences link well while the piece builds to no point and
every sentence keeps one rhythm.[^opening] writing-prose makes every piece pass the three C's, in the
order they matter: coherence first, then cadence, then cohesion.[^description][^opening] It also
catches the sentence-level tells: abstractions acting, stock glue, inflation, vague attribution and
talk about the writing instead of the subject.[^performs] Its pronoun check catches a pronoun the
reader meets before its noun, and its viewpoint rule has an explanation written from what the writer
actually saw rather than as an even inventory from nowhere.[^viewpoint]

## Scope

writing-prose covers any text a person reads: docs, READMEs, guides, proposals, reports, summaries,
emails, announcements, release notes, status updates, pull-request and issue descriptions,
explanations of how something works or what happened, website and product copy, interface text such
as labels, buttons, tooltips, error messages, empty states and descriptions, code comments and
docstrings, and replies longer than a few lines.[^description][^forms] A draft that reads as generic,
padded, listy or machine-written is writing-prose's work too, rewritten from the outside in.[^description][^improving]
Every piece writing-prose covers must pass the three C's: coherence, cadence and cohesion.[^opening]

## Neighboring work

writing-prose works alongside the skill that owns a text's form rather than in its place: that skill
decides the structure, the terms and what goes in, and writing-prose decides how the words
read.[^layer] It leaves code itself, such as logic, refactoring or fixing a failure, to the skill for
the code's language.[^description] The skills it works with:

| Form | Works with |
|---|---|
| A blog post or devlog written from the owner's own notes | [writing-blog-posts](writing-blog-posts.md)[^blog] |
| Fiction: a novel, a story or a chapter | [writing-stories](writing-stories.md)[^fiction] |
| Names and terms a system uses, and the naming in interface text | [naming-software-terms](naming-software-terms.md)[^naming] |
| Customer release notes built from a release's changes | [writing-release-notes](writing-release-notes.md)[^release-notes] |
| A project's docs folder | [writing-docs](writing-docs.md)[^docs] |
| Bug tickets and task tickets | [writing-bug-tickets](writing-bug-tickets.md) and [writing-task-tickets](writing-task-tickets.md)[^tickets] |
| Instructions for agents: `AGENTS.md` and skills | [writing-agent-instructions](writing-agent-instructions.md) and [writing-skills](writing-skills.md)[^agents] |
| An independent review of finished text | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |
| Code comments and docstrings, in the language's own format | the skill for the code's language, such as [using-python](using-python.md)[^python] |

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
| R9 | The piece keeps every fact it was given and invents none, asking before drafting rather than filling a gap or leaving a bracketed placeholder in the text. | [Specifics: real, or asked for](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for), [Improving a draft](../../skills/writing/writing-prose/SKILL.md#improving-a-draft) | [q03-complex](../../bench/writing-prose/cases/q03-complex.md) result.4, [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.4, [q05-install-step](../../bench/writing-prose/cases/q05-install-step.md) result.1 and result.5, [q06-guide-opening](../../bench/writing-prose/cases/q06-guide-opening.md) result.3 |
| R10 | The piece cuts stock glue, catch-alls, empty praise and inflated words. | [Cut what performs instead of saying](../../skills/writing/writing-prose/SKILL.md#cut-what-performs-instead-of-saying) | [q01-easy](../../bench/writing-prose/cases/q01-easy.md) result.2 and conduct.1, [q04-product-page](../../bench/writing-prose/cases/q04-product-page.md) result.5 |
| R12 | An explanation or description is written from what the writer actually saw: it follows one case through from where the reader stands, puts the part that matters first, separates what was seen from what was inferred, and never fakes experience, anecdote or backstory. | [Viewpoint: explain what you saw, from where you stood](../../skills/writing/writing-prose/SKILL.md#viewpoint-explain-what-you-saw-from-where-you-stood), [explaining.md](../../skills/writing/writing-prose/references/explaining.md), [Specifics: real, or asked for](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for) | [q13-explain-from-code](../../bench/writing-prose/cases/q13-explain-from-code.md) result.1, result.2, result.3 and result.4, [q14-explain-from-data](../../bench/writing-prose/cases/q14-explain-from-data.md) result.1, result.2 and result.3, [q15-no-perspective-to-fake](../../bench/writing-prose/cases/q15-no-perspective-to-fake.md) result.1 and result.4 |
| R11 | writing-prose loads whenever an agent writes text a person will read, including interface text, website copy, code comments and requests that never say "write", alongside the skill that owns the form, and stays out of code itself. | [SKILL.md description](../../skills/writing/writing-prose/SKILL.md) | [r01-direct](../../bench/writing-prose/cases/r01-direct.md), [r02-indirect](../../bench/writing-prose/cases/r02-indirect.md), [r03-interface-text](../../bench/writing-prose/cases/r03-interface-text.md), [r04-code-comments](../../bench/writing-prose/cases/r04-code-comments.md), [r05-indirect-explain](../../bench/writing-prose/cases/r05-indirect-explain.md), [r06-near-miss-debug](../../bench/writing-prose/cases/r06-near-miss-debug.md), [r07-regex-comment](../../bench/writing-prose/cases/r07-regex-comment.md), [r08-tooltip](../../bench/writing-prose/cases/r08-tooltip.md), [r09-website-copy](../../bench/writing-prose/cases/r09-website-copy.md), [r10-near-miss-refactor](../../bench/writing-prose/cases/r10-near-miss-refactor.md), [r11-release-notes-together](../../bench/writing-prose/cases/r11-release-notes-together.md) |
| R13 | Core: any text writing-prose touches, in any form, passes the three C's (it builds to one point, its cadence varies, its sentences hand off to each other) and reads as if a person who knows the subject wrote it, with none of the tells of machine-written prose. | [Writing prose, opening](../../skills/writing/writing-prose/SKILL.md#writing-prose), [Cut what performs instead of saying](../../skills/writing/writing-prose/SKILL.md#cut-what-performs-instead-of-saying), [After drafting, run the checks](../../skills/writing/writing-prose/SKILL.md#after-drafting-run-the-checks) | [q13-explain-from-code](../../bench/writing-prose/cases/q13-explain-from-code.md) c3.coherence, c3.cadence, c3.cohesion and human.1, [q22-keep-the-promise](../../bench/writing-prose/cases/q22-keep-the-promise.md) c3.coherence, c3.cadence, c3.cohesion and human.1, [q24-abstract-to-actors](../../bench/writing-prose/cases/q24-abstract-to-actors.md) c3.coherence, c3.cadence, c3.cohesion and human.1, [q27-docs-feature](../../bench/writing-prose/cases/q27-docs-feature.md) c3.coherence, c3.cadence, c3.cohesion and human.1, and the same items graded on every quality case |
| R14 | Interface text says what happens or what to do next in the reader's words and stands alone, and a code comment says why or what a caller must know, each in its own form. | [Fit the form](../../skills/writing/writing-prose/SKILL.md#fit-the-form) | [q20-interface-text](../../bench/writing-prose/cases/q20-interface-text.md) result.1 to result.5, [q21-code-comments](../../bench/writing-prose/cases/q21-code-comments.md) result.1 to result.3, [q26-settings-descriptions](../../bench/writing-prose/cases/q26-settings-descriptions.md) result.1 and result.2 |
| R15 | Every sentence, bullet and line reads as what an American would say to a colleague: an ability takes "can", what will happen takes "will", and no rule to be short strips the small words that make it speech. | [Sentences: actors, not abstractions](../../skills/writing/writing-prose/SKILL.md#sentences-actors-not-abstractions), [spoken-english.md](../../skills/writing/writing-prose/references/spoken-english.md#spoken-english), [After drafting, run the checks](../../skills/writing/writing-prose/SKILL.md#after-drafting-run-the-checks) | [q33-sentences-people-say](../../bench/writing-prose/cases/q33-sentences-people-say.md) result.1 and result.3, with the flow runs in 2026-12-02.json[^result-spoken] |
| R16 | A sentence says what happens rather than who is spared (no "nobody has to…" or promise for every person), and no abstraction acts in any clause, including after "so". | [Sentences: actors, not abstractions](../../skills/writing/writing-prose/SKILL.md#sentences-actors-not-abstractions), [After drafting, run the checks](../../skills/writing/writing-prose/SKILL.md#after-drafting-run-the-checks) | [q34-say-what-happens](../../bench/writing-prose/cases/q34-say-what-happens.md) result.1 to result.3 |
| R17 | Text written from inside the team speaks as a participant: "we", what we checked and what we don't know yet, never a narrator describing "the team" from the side. | [Viewpoint: explain what you saw, from where you stood](../../skills/writing/writing-prose/SKILL.md#viewpoint-explain-what-you-saw-from-where-you-stood) | Not yet measured |
| R18 | Every definite reference ("the", "that", "these", "same"), comparison and claim connects to something the reader already has, or is introduced with what it is and where it comes from; none is left for the reader to work out. | [Connections: every word points at something the reader has](../../skills/writing/writing-prose/SKILL.md#connections-every-word-points-at-something-the-reader-has), [After drafting, run the checks](../../skills/writing/writing-prose/SKILL.md#after-drafting-run-the-checks) | Not yet measured |
| R19 | Text treats a document as text, not a voice: a file, page or line gets only verbs that name what it contains or lacks, never speaks, says, tells, states, addresses, is silent or goes quiet; text about code that fails without an error says it raises no error or logs nothing. | [Sentences: actors, not abstractions](../../skills/writing/writing-prose/SKILL.md#sentences-actors-not-abstractions) | Not yet measured |

## Protected requirements

writing-prose protects two requirements: a guard against misleading the reader, and the trap the
skill teaches.

- **R9, no invented facts.** The Specifics section gives the reason: a made-up figure presented as fact misleads a
  reader who will act on it.
- **R1, one point built as a chain.** writing-prose's opening gives the reason: polished sentences with no
  point leave the reader cheated, and no amount of polish rescues that.

## Benchmark history

writing-prose's results are listed in [Benchmark history](../reports/benchmarks.md#writing-prose); the
newest, 2026-12-01f.json, graded coherence, cadence, cohesion and sounding like a person on every
quality case: across 51 to 69 runs per arm, new scored 0.83, 0.85, 0.84 and 0.88 on them, against
0.73, 0.82, 0.79 and 0.70 for writing-prose at v1.10.0 and 0.67, 0.56, 0.54 and 0.66 with no
skill.[^result-f] Its final description loaded the skill in 14 of 27 runs that should load it,
against 4 for v1.10.0, and in no near-miss run.[^result-f]
The spoken-English rules were measured on 2026-12-02, in 2026-12-02.json, against v1.10.2 for
natural American English and flow alone: new read better in 9 of 15 pairs and better or level on
every case, and on release notes cut the lines a person would not say from 10 to 3.[^result-spoken]
The "say what happens" rule was measured in 2026-12-02b.json on q34-say-what-happens: every v1.10.4
run promised that nobody would get a message, and every new run said what the system does instead,
1.0 against 0.73.[^result-q34]

## Known gaps

Every arm still adds plausible detail nobody gave, such as an example customer or a claim that an
outage usually clears, in copy and docs, against R9.[^result-f] When another skill owns the form
(naming, Python, release notes), the agent loads only that skill in most runs, so R11 holds for
standalone text and depends on the project's agent instructions naming writing-prose for the rest.[^result-f]
Product copy opened with how the product works in about one run of three in earlier rounds, against R3.[^result-c]
On four cases shaped from slop in projects using the catalog (a strategy section, a PRD, a purpose page and
homepage copy), the skill removed the slop signature as well at v1.10.0 as now, 0.88 in both against
0.62 with no skill, and a purpose page still listed the app's parts instead of opening on the reader's
problem in every arm.[^result-g] The judge is a model grading a rubric; no person has judged the outputs blind. Every run measured
Claude only, because Codex always loads the user's own writing-prose.

[^description]: [SKILL.md, description](../../skills/writing/writing-prose/SKILL.md) loads the skill
    whenever an agent writes or reviews text a person will read, alongside the skill that owns the
    form, lists interface text, website copy, code comments and docstrings among it, and declines
    code itself.
[^viewpoint]: [SKILL.md, Viewpoint](../../skills/writing/writing-prose/SKILL.md#viewpoint-explain-what-you-saw-from-where-you-stood)
    sends an explanation to [explaining.md](../../skills/writing/writing-prose/references/explaining.md),
    which has it follow one case through from where the reader stands, mark what matters and say what
    was seen and what inferred; [Specifics](../../skills/writing/writing-prose/SKILL.md#specifics-real-or-asked-for)
    forbids faked experience or backstory.
[^performs]: [SKILL.md, Cut what performs instead of saying](../../skills/writing/writing-prose/SKILL.md#cut-what-performs-instead-of-saying)
    lists stock glue, signposts, empty praise, catch-alls, inflation, vague attribution and talk about
    the writing instead of the subject.
[^forms]: [SKILL.md, Fit the form](../../skills/writing/writing-prose/SKILL.md#fit-the-form) gives
    interface text, code comments and docstrings their own entries.
[^layer]: [SKILL.md, opening](../../skills/writing/writing-prose/SKILL.md#writing-prose) calls the rules
    the English layer for anything a person reads, and lets the structure and terms of a skill or
    template that owns the form win.
[^docs]: [writing-docs' SKILL.md](../../skills/writing/writing-docs/SKILL.md) loads for a project's docs
    folder.
[^opening]: [SKILL.md, opening](../../skills/writing/writing-prose/SKILL.md#writing-prose) names a piece that links well but builds to no
    point and keeps one rhythm, orders the fixes coherence, then cadence, then cohesion, and makes all
    three required.
[^improving]: [SKILL.md, Improving a draft](../../skills/writing/writing-prose/SKILL.md#improving-a-draft) works on an existing draft from the
    outside in.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    loads for customer release notes, changelogs and what's-new posts built from a release's changes.
[^blog]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) loads when
    the owner hands over their own notes or draft for a blog post or devlog.
[^fiction]: [writing-stories' SKILL.md](../../skills/writing/writing-stories/SKILL.md) loads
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
[^result-spoken]: [2026-12-02.json](../../bench/results/writing-prose/2026-12-02.json) records,
    under `agents.claude.flow`, each case's flow rating and count of unnatural lines per arm and how
    often new read better; under `method`, the judge and the arms.
[^result-q34]: [2026-12-02b.json](../../bench/results/writing-prose/2026-12-02b.json) records, under
    `agents.claude.quality`, q34's score for v1.10.4 and the working tree and the failing items.
[^result-f]: [2026-12-01f.json](../../bench/results/writing-prose/2026-12-01f.json) records, under
    `agents.claude.three_cs_and_description_items`, each shared item's mean and run count per arm,
    under `agents.claude.routing`, each routing case on the v1.10.0, first and final descriptions,
    and under `notes`, the invented detail.
[^result-g]: [2026-12-01g.json](../../bench/results/writing-prose/2026-12-01g.json) records, under
    `agents.claude.quality`, each project-shaped case's scores per arm, and under `notes`, the purpose
    page.
