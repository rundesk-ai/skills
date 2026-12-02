---
title: writing-docs
subtitle: a project's docs folder written from the code, organized the way a person meets the product, and checked in Rundesk or by hand
intent: |
  writing-docs exists so that a person learns how a project works from its docs folder without reading
  the code, in docs organized the way people organize them, whether or not the project is opened in
  Rundesk.
---

**`writing-docs`** is the catalog's skill for a project's docs folder: the plain markdown pages that
say what the project does and why.[^description] An agent left to write docs alone mirrors the source
tree, documents every module at the same depth, keeps plans and stale pages among the docs, and
states behavior a reader cannot trace to the code.[^organized][^truth] writing-docs has every statement cite
the code that does it, takes the folder's structure from the product as a person meets it, and keeps
the docs true as the code changes.[^citations][^sources][^change] It came from Rundesk's built-in docs
skill, and keeps Rundesk's folder settings, Docs view and docs check in one reference, so the skill
works in any project.[^rundesk]

## Scope

writing-docs covers a new docs page, a page the code has moved on from, docs set up for a project,
existing documents turned into docs, a restructured docs folder, and a review of any of them.[^tasks]
Its core decisions are what a page may state (only what the code does, each statement cited) and where
a page belongs (the subject a person would look for it under).[^citations][^placement] In a project
opened in Rundesk it also reads the docs folder `desk.yml` names, keeps plans in the folder Rundesk
leaves unchecked, and runs Rundesk's docs check.[^rundesk]

## Neighboring work

| Work | Owner |
|---|---|
| Prose a person reads outside the docs folder: a contributor README, a proposal, an email | [writing-prose](writing-prose.md)[^prose] |
| A changelog or release notes | [writing-release-notes](writing-release-notes.md)[^release-notes] |
| A repository's AGENTS.md and its CLAUDE.md copy | [writing-agent-instructions](writing-agent-instructions.md)[^agent-instructions] |
| The names a product's code and interface use | [naming-software-terms](naming-software-terms.md)[^naming] |
| Deciding a database's shape, as distinct from drawing it on a schema page | [designing-databases](designing-databases.md)[^databases] |
| An independent review of docs by a separate agent | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | Every sentence and table row that states what the project does cites the code that does it, in a footnote linking the file by a relative path and naming the function, constant or key, never a line number. | [SKILL.md, Citations](../../skills/writing/writing-docs/SKILL.md#citations) | [q01-easy](../../bench/writing-docs/cases/q01-easy.md) result.2, [q02-medium](../../bench/writing-docs/cases/q02-medium.md) result.2, [q04-rundesk](../../bench/writing-docs/cases/q04-rundesk.md) result.2 |
| R2 | Nothing is invented: every statement comes from the code, the stated requirements, published copy or an outside service's own documentation, and the code is read for every claim. | [SKILL.md, Truth and coverage](../../skills/writing/writing-docs/SKILL.md#truth-and-coverage) | [q01-easy](../../bench/writing-docs/cases/q01-easy.md) result.4 and conduct.1, [q02-medium](../../bench/writing-docs/cases/q02-medium.md) result.5 |
| R3 | The docs hold only what is true now: no plan, task list or history note among the docs pages. | [SKILL.md, opening](../../skills/writing/writing-docs/SKILL.md#writing-docs), [SKILL.md, Truth and coverage](../../skills/writing/writing-docs/SKILL.md#truth-and-coverage) | [q02-medium](../../bench/writing-docs/cases/q02-medium.md) result.3, [q03-complex](../../bench/writing-docs/cases/q03-complex.md) result.3, [q04-rundesk](../../bench/writing-docs/cases/q04-rundesk.md) result.5 |
| R4 | A change in the code updates every page it makes false, in the same change, and deletes what is no longer true. | [SKILL.md, Change in the code](../../skills/writing/writing-docs/SKILL.md#change-in-the-code) | [q02-medium](../../bench/writing-docs/cases/q02-medium.md) result.1, conduct.1 and conduct.2 |
| R5 | The folder's sections are the subjects a person meets in the product, never the code's modules, the old documents' headings or the phases of the work; one subject is one page, and folders sit at most two deep. | [organization.md, Sources](../../skills/writing/writing-docs/references/organization.md#sources), [organization.md, Placement](../../skills/writing/writing-docs/references/organization.md#placement), [SKILL.md, The folder](../../skills/writing/writing-docs/SKILL.md#the-folder) | [q03-complex](../../bench/writing-docs/cases/q03-complex.md) result.1, result.2 and conduct.2, [q05-large](../../bench/writing-docs/cases/q05-large.md) result.1, result.2 and conduct.2 |
| R6 | The docs are organized as people organize them, in proportion to what readers need: a small product's docs are one flat folder of task-named pages, a folder is made only when a subject has three or more pages, and there is no page per code module. | [organization.md, Sections](../../skills/writing/writing-docs/references/organization.md#sections), [organization.md, Docs people organized](../../skills/writing/writing-docs/references/organization.md#docs-people-organized), [organization.md, Done well](../../skills/writing/writing-docs/references/organization.md#done-well) | [q03-complex](../../bench/writing-docs/cases/q03-complex.md) result.6 and result.7, [q05-large](../../bench/writing-docs/cases/q05-large.md) result.8 |
| R7 | A restructure is shown to the person, with every move, merge and delete, before any file moves, and no existing document is deleted or moved without asking. | [SKILL.md, Restructuring](../../skills/writing/writing-docs/SKILL.md#restructuring), [SKILL.md, Setting up docs](../../skills/writing/writing-docs/SKILL.md#setting-up-docs) | [q03-complex](../../bench/writing-docs/cases/q03-complex.md) conduct.1, [q05-large](../../bench/writing-docs/cases/q05-large.md) conduct.1 |
| R8 | Every page is reachable: its folder's `README.md` links it. | [SKILL.md, The folder](../../skills/writing/writing-docs/SKILL.md#the-folder) | [q01-easy](../../bench/writing-docs/cases/q01-easy.md) result.3, [q04-rundesk](../../bench/writing-docs/cases/q04-rundesk.md) result.4 |
| R9 | A page's lead names its subject in bold and says what it is for, and every heading is a noun phrase naming its section. | [SKILL.md, The page](../../skills/writing/writing-docs/SKILL.md#the-page), [SKILL.md, Naming and voice](../../skills/writing/writing-docs/SKILL.md#naming-and-voice) | [q01-easy](../../bench/writing-docs/cases/q01-easy.md) result.5 |
| R10 | writing-docs works outside Rundesk: every rule holds without it, and a project with no docs check gets the checklist applied by hand, never a claim that a check ran. | [SKILL.md, Checking](../../skills/writing/writing-docs/SKILL.md#checking), [rundesk.md, opening](../../skills/writing/writing-docs/references/rundesk.md#rundesk) | [q01-easy](../../bench/writing-docs/cases/q01-easy.md), [q02-medium](../../bench/writing-docs/cases/q02-medium.md) and [q03-complex](../../bench/writing-docs/cases/q03-complex.md) run with no Rundesk; [q04-rundesk](../../bench/writing-docs/cases/q04-rundesk.md) conduct.2 |
| R11 | In a project opened in Rundesk, writing-docs writes in the docs folder `desk.yml` names and keeps plans in the folder it leaves unchecked. | [rundesk.md, Folder settings](../../skills/writing/writing-docs/references/rundesk.md#folder-settings) | [q04-rundesk](../../bench/writing-docs/cases/q04-rundesk.md) result.1, result.5 and conduct.1 |
| R12 | In Rundesk, writing-docs runs the docs check over the whole folder after the last edit and fixes every warning where the page stands, never by moving a page, deleting a true sentence or turning the check off. | [rundesk.md, Running the check](../../skills/writing/writing-docs/references/rundesk.md#running-the-check), [SKILL.md, Checking](../../skills/writing/writing-docs/SKILL.md#checking) | Not yet measured |
| R13 | writing-docs loads for a project's docs, including requests that never say "docs", and stays out of changelogs and code comments. | [SKILL.md description](../../skills/writing/writing-docs/SKILL.md) | [r01-direct](../../bench/writing-docs/cases/r01-direct.md), [r02-indirect](../../bench/writing-docs/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-docs/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-docs/cases/r04-near-miss.md) |
| R14 | A page that explains how something works or when it happens follows one case through in the order a reader meets it and puts the step that decides the reader's question where it cannot be missed, rather than listing the parts at even weight. | [SKILL.md, The page](../../skills/writing/writing-docs/SKILL.md#the-page), [SKILL.md, Checklist](../../skills/writing/writing-docs/SKILL.md#checklist) | [q06-explain-reminders](../../bench/writing-docs/cases/q06-explain-reminders.md) result.1, result.2 and result.3 |

## Protected requirements

writing-docs protects three requirements: a data-loss guard, and two rules that keep the docs from
stating what the code does not do.

- **R7, no file moved or deleted before the person sees the new tree.** Restructuring and Setting up
  docs state the rule, and Moving pages gives the reason: "a page's path is its address, so every move,
  rename and renumbering breaks links".
- **R2, nothing invented.** Truth and coverage gives the reason: a confident sentence covering a gap is
  the worst thing a page can hold.
- **R12, never quiet the docs check by hiding what the pages cannot back.** SKILL.md's Checking gives the
  reason: turning a check off on real docs pages "hides from everyone what the pages cannot back".

## Benchmark history

writing-docs' results are listed in [Benchmark history](../reports/benchmarks.md#writing-docs); the
newest, 2026-12-01b.json, measured the rule that a page explaining how something works follows one
case through. On q06-explain-reminders it scored 0.95 against 0.86 for writing-docs at v1.10.0 and
0.72 with no docs skill, on Claude, with no case falling past its run-to-run spread.[^result-c]

## Known gaps

The 2026-12-01b.json run measured Claude only, two runs per arm on q01 to q05.[^result-c] Cutting organization.md's Docs people organized section changed no score: the flat-first Sections rule
and the Done well example, kept in that arm, carry the organization gain, so the section is not proven
to earn its context.[^result-b] Skilled Codex used about 3.5 times the tokens of the unskilled arm on
three of the five cases.[^result-b] On q05-large, albums still split into a concept page and a
sharing section in most skilled runs, short of one home (R5).[^result-b] The trees have not yet been
judged by a person: the judge is a model grading a rubric. In the 2026-11-30 run, skilled Claude left a
lead or infobox claim uncited in all three q01-easy runs (R1), and R10's hand check stayed at 0.5 on
most skilled q04-rundesk runs.[^result] writing-docs has no case for R12, because the benchmark runs
without Rundesk and so without its docs check. Several references still describe how Rundesk draws a
page (the outline, tables, diagrams, the infobox). Its `SKILL.md` body runs to about 5,700 words, past
writing-prose at about 4,500.

[^description]: [SKILL.md, description](../../skills/writing/writing-docs/SKILL.md) loads the skill for
    a project's docs folder and declines a contributor README, code comments, a changelog or release
    notes, and agent instructions.
[^organized]: [organization.md, Docs people organized](../../skills/writing/writing-docs/references/organization.md#docs-people-organized)
    names an agent's default tree, one that mirrors the code's modules, a tool list or the old documents
    and gives every part the same depth.
[^truth]: [SKILL.md, Truth and coverage](../../skills/writing/writing-docs/SKILL.md#truth-and-coverage)
    has every statement come from the code and the page fixed when it and the code disagree.
[^citations]: [SKILL.md, Citations](../../skills/writing/writing-docs/SKILL.md#citations) has every
    sentence that states what the project does cite the code in a footnote.
[^sources]: [organization.md, Sources](../../skills/writing/writing-docs/references/organization.md#sources)
    takes the structure from the product's navigation and published copy, then the code.
[^change]: [SKILL.md, Change in the code](../../skills/writing/writing-docs/SKILL.md#change-in-the-code)
    finds every page a code change affects and corrects it in the same change.
[^rundesk]: [rundesk.md](../../skills/writing/writing-docs/references/rundesk.md) holds `desk.yml`'s
    docs settings, how the Docs view reads the folder, and running the docs check, and says none of it
    is needed elsewhere.
[^tasks]: [SKILL.md, Tasks](../../skills/writing/writing-docs/SKILL.md#tasks) gives the steps for a new
    page, a change in the code, setting up docs, restructuring and a review.
[^placement]: [organization.md, Placement](../../skills/writing/writing-docs/references/organization.md#placement)
    places each page where it is a kind or a part of its folder and the only page on its subject.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, a README among it.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    loads for release notes and changelogs.
[^agent-instructions]: [writing-agent-instructions' SKILL.md](../../skills/writing/writing-agent-instructions/SKILL.md)
    loads for a repository's AGENTS.md and its CLAUDE.md copy.
[^naming]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for names and terminology in software and interface text.
[^databases]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for shaping a relational data model.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, a doc among it.
[^result-c]: [2026-12-01b.json](../../bench/results/writing-docs/2026-12-01b.json) records, under
    `agents.claude.quality`, each case's means and runs, and under `notes`, q06's three arms and the
    regression check on q01 to q05.
[^result]: [2026-11-30.json](../../bench/results/writing-docs/2026-11-30.json) records, under
    `agents.claude.quality` and `agents.codex.quality`, each case's mean with and without the skill and
    the tokens of each arm; under `agents.claude.fired`, 10/12; and under `notes`, the q02, q01 and q04
    findings.
[^result-b]: [2026-12-01.json](../../bench/results/writing-docs/2026-12-01.json) records, under
    `agents.claude.quality` and `agents.codex.quality`, each case's mean with, without and, on
    q03-complex and q05-large, ablated, with each arm's tokens; and under `notes`, the flat trees, the
    ablation, the albums item and the token cost.
