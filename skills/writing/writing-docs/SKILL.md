---
name: writing-docs
description: Use when writing, updating, reviewing or organizing a project's docs folder — plain markdown pages in `docs/` that people and agents read on GitHub, in an editor or in Rundesk's Docs view to learn what the project does — including a new page, a page the code has moved on from or docs to recheck after a code change, docs to set up for a project, existing documents to turn into docs, sections to restructure, findings from the docs check, or the citations, front matter, infobox, tables, diagrams, charts, callouts, images, names and wording on a page. It supplies the folder layout, the page shape, how to cite code, naming, voice, organization, and the steps for each task. Do not use for a contributor README, code comments, a changelog or release notes, or agent instructions such as AGENTS.md.
---

# Writing docs

Docs say **what the project does and why**, for a person who will never read its code: whoever
decides what it is for, the teammates who build and change it, its customers, and the agents working
beside them. Every rule below serves one job: **each reader learns how the project works without
reading the code.**

The docs are plain markdown, with nothing built or generated, so one file reads the same on GitHub, in
an editor, to an agent, and in a docs viewer such as Rundesk's Docs view, which adds a nav, breadcrumbs,
the infobox, an outline, drawn diagrams and clickable citations. **Every page reads well in a plain
markdown viewer**, because most readers meet it there. When the project is opened in Rundesk, read
[Rundesk](references/rundesk.md) for its folder settings, its Docs view and its docs check.

**The docs are the project's source of truth, and hold nothing else.** A page states what the
project does now and stays true as the code changes. Never mix a disposable document in with the
docs pages: a plan, a proposal, task lists, meeting or session notes, a handoff, a scratch draft, a
changelog or release notes, an audit's working list, or a report about one piece of work. Those go
wherever the project keeps its work and its history, or nowhere. A file that would be wrong or
pointless in six months, without the code changing, does not belong among the docs pages. **Plans and
notes may sit inside the docs folder only in a folder the project's docs check skips** (in Rundesk, one
`desk.yml` lists under `unchecked`), and the docs never link them as if they described the project.

**Every sentence on a page in the docs folder that states what the project does cites the code that does
it**; see [Citations](#citations). The docs folder is `docs/` unless the project names another
(Rundesk reads `docs:` in `desk.yml`); a markdown file outside it (a root README, a CONTRIBUTING file, a
changelog) needs no citations. **Read [Page example](references/page-example.md) before writing your first
page**: a page written from these rules alone comes out flat, true and unread.

| Before | Read |
|---|---|
| Writing or rewriting any page | [Page example](references/page-example.md) |
| Naming a page, heading or label, or the final pass over a page | [Naming and grammar](references/naming-and-grammar.md) |
| Setting up docs, adding a section, moving, splitting or merging pages, reviewing more than one page | [Organization](references/organization.md) |
| Writing a page whose siblings are the same kind of thing | [Page families](references/page-families.md) |
| A page for a command, setting, settings file, endpoint, event, published function or form | [Reference pages](references/reference-pages.md) |
| A table | [Tables](references/tables.md) |
| An infobox | [Infobox](references/infobox.md) |
| A flowchart, sequence, state or data diagram | [Flowcharts and diagrams](references/flowcharts.md) |
| A project with a database: its docs, a migration, or a review of them | [Database schemas](references/database-schemas.md) |
| A bar, line, pie or other chart | [Charts](references/charts.md) |
| A project opened in Rundesk: its `desk.yml` docs settings, the Docs view, the docs check and each finding | [Rundesk](references/rundesk.md) |

## Tasks

Find the task, follow its steps, and apply the sections below as each step needs them. A change of a few
words (a label, a heading, one sentence) needs only [Naming and grammar](references/naming-and-grammar.md).
"Run the docs check" means [Checking](#checking); "the person" is the person you work for.

### New page

1. Read [Page example](references/page-example.md), and [Reference pages](references/reference-pages.md)
   or [Page families](references/page-families.md) when the page is one of those.
2. Read the code the page describes. Every statement comes from it, the project's stated requirements and
   published copy, or an outside service's own documentation.
3. Write the front matter first: the title, the subtitle and the intent decide what the page holds.
4. Put the file where it passes the placement test in [Organization](references/organization.md), and add
   a row or a link to its folder's `README.md` and to any page that lists its siblings.
5. Write the body with a citation on every sentence that states something, as you write it, not after.
6. Run the docs check and the [Checklist](#checklist).

### Change in the code

1. Find the pages the change affects: search the docs for each changed file's name (footnotes link it),
   and for each name a person uses that the change touched: a command, option, setting, label or message.
2. Read each sentence citing the changed code against the code as it is now; correct sentence and footnote.
3. Give each new thing a person can use, configure or notice its page or a section, in the same change.
   A migration changes the schema page's diagrams in the same change, as
   [Database schemas](references/database-schemas.md) describes.
4. Fix every footnote the change broke: a renamed function or a moved file is a dead citation.
5. Delete what is no longer true. Docs are not a history; version control and the changelog are.
6. Run the docs check.

### Setting up docs

For a project with no docs, or with documents scattered through it (a long README, a folder of notes, an
old wiki). Existing documents are leads to check against the code, never the structure.

1. Read [Organization](references/organization.md) in full.
2. Read the product's own navigation and published copy, then the code, and only then the old documents.
3. Write `docs/README.md` (what the product is, who it is for, where to start), then the section list,
   one section per subject a person meets, with a schema page when the project has a database, as
   [Database schemas](references/database-schemas.md) describes. Show the person both before writing
   pages.
4. Write each page as [New page](#new-page) describes, every sentence cited to the code, never to an old
   document; Organization's [Existing documents](references/organization.md#existing-documents) gives
   the steps for mapping old documents onto the new structure.
5. Ask the person before deleting or moving any existing document, then run the tree review and the docs
   check.

When `docs/` already feeds another tool, such as a documentation site whose configuration lists its
pages, ask the person before renaming or moving anything in it: they may prefer another folder for these docs (in
Rundesk, named with `docs:` in `desk.yml`).

### Restructuring

1. Read [Organization](references/organization.md) and [Page families](references/page-families.md).
2. Run the tree review before touching a page: list every folder and page with its title, and run the
   placement test on each.
3. Write the new tree, with every move, merge, split and rename, and show it to the person before moving
   a file.
4. Move the files, then fix every link the move broke: links into the moved page, and the moved page's
   own links and footnotes, whose `../` depth changed with it. A renumbered `NN-` prefix is a move too.
5. Run the docs check, which names every link to a file that does not exist.

### Review

1. This skill and its references are the standard. Report findings, and edit only when the task asks for
   fixes.
2. Run the tree review in [Organization](references/organization.md) before reading any page's content.
3. Run the docs check and record its findings; it cannot tell whether a sentence is true.
4. Open every file each page cites and confirm it does exactly what the sentence says: numbers, defaults,
   names, messages, exit codes. A citation that does not establish its sentence is not a citation.
5. Inventory the code under review, as [Truth and coverage](#truth-and-coverage) describes, and name what
   no page covers. A project with a database and no schema page, or one missing a table or column, is
   undocumented.
6. Report the tree's findings first, then each finding by page and line with its fix, most severe first:
   misplaced, false, undocumented, uncited, stale, wording.

## Citations

**Every sentence on a page in the docs folder that states what the project does cites the code that does
it**: a behavior, a number,
a name, an order, a limit, a default, a failure, a rule. A reader uses the docs *instead of* the code, so
a sentence they cannot trace is taken on faith, and it looks exactly like one that was checked. The
footnote is also how a change to the code finds every page it makes false. The rule holds for every page
of the docs folder, its home page included, and for no markdown outside it.

```markdown
A refund is refused ninety days after its charge.[^window] The customer is emailed either way.[^receipt]

[^window]: [`refund_window()`](../../src/billing/refund.py) refuses a charge older than `WINDOW_DAYS` (90).
[^receipt]: [`send_receipt()`](../../src/billing/mail.py) emails the customer on every refund decision.
```

**What states something**: every sentence of prose, list item and table row that says what the system
does, is, holds, refuses or produces. **A sentence never borrows its neighbor's citation**, because a
claim beside a cited one reads as checked when it was not. These go without, because they state nothing
checkable:

- a sentence that only points to another page, which carries the citations (`Charges are described on
  [Charges](charges.md).`); one that also states a figure or a rule cites it like any other, and a link
  never excuses the clause beside it (`X refuses Y; the tools are on [Tools](tools.md)` cites the
  refusal);
- a sentence about the docs' own layout, which links the pages it describes (`Every CLI's page, such as
  [Codex](codex.md), has the same sections`);
- a line that is only links, a table's header row, a heading, a code block, an image, and a bold label of
  a few words that names what follows and states nothing, closed by `.` or `:` (`**Limits.**`); a
  sentence set in bold is still a sentence;
- an instruction to the reader, for what it tells them to do (`Open Settings.`); what it says the step
  does (`Run it to rebuild the index.`) is a stated effect and cites the code that has it;
- the front matter; the intent says what the thing is for, and the infobox is stated in the text.

Any other sentence that states nothing checkable (a run-up, a summary, a restatement) is cut, not excused.

**A citation is a GFM footnote**, placed after the sentence's full stop, whose text:

- **links the code file, relative to the page, and names the function, constant or key in the link
  text.** Never a line number (`#L86`): it is wrong after the next edit, and a name is not. Count the
  `../` from where the page sits. In a monorepo the file may be in any package; the link is still
  relative to the page.
- **says in a few words what that code does that makes the sentence true.** A bare path proves nothing.
- **points at code, never at a document.** A footnote linking another page, a README or a PDF is
  another claim that can be wrong in the same way. Configuration counts as code (name the file, the key
  and the code that reads it), and so does markdown that is the project's product, such as a skill
  or a prompt, cited down to its heading. How an outside service behaves is cited to that service's own
  documentation, by full address, naming the publisher and the page.

- **Code with no function still has a name to cite**: a CI workflow's job, a migration's file and the
  table it creates, a script's option, a configuration or property-list key, a test's name, the effect
  of a component, a module's own comment, and for a fact that differs by platform, the code of each.
- **A fact that lives in no code** (an account, a dashboard setting, a certificate held by a service)
  names where it is held and how a person reads it there; never copy its secret, id or expiry into the
  page, where it goes stale or leaks. The one exception is a runbook: a non-secret id or date one of its
  commands needs (a key ID, a certificate's expiry) may stay, with where it is held named. A secret
  never does.
- **One footnote per piece of code, reused** by every sentence and row resting on it, named by its fact
  (`[^window]`); a sentence resting on two pieces of code carries both (`[^window][^receipt]`).
- **Every table row that states something cites in one of its cells**; every infobox value is stated,
  and cited, in the text; a sentence introducing a diagram, chart or code sample carries its citation.
- **When you cannot find the code, do not write the sentence.** A stated requirement not built goes to
  wherever the project tracks its work (or to the person); a guess goes nowhere. Never soften it into a
  hedge.
- **A page links pages; footnotes link code.** Link another page with a relative path to its file:
  `[Charges](charges.md)`, `[Providers](providers/README.md)`, and a heading with its anchor, on the same
  page (`#signing-out`) or another (`charges.md#refunds`). Viewers differ on a leading `/` and on a
  link to a folder, so link the file itself.

## The folder

```text
docs/
  README.md              the home page: what the product is, who it is for, where to start
  install.md             a section of one page, at the top
  refunds.md
  payments/              a section with several pages
    README.md            the section's home page; breadcrumbs open it
    charges.md
    providers/           a group inside a section
      README.md
      stripe.md
      paypal.md
  assets/                images the pages show
```

- **The folder is `docs/`**, unless the project names another. Rundesk reads that from `docs:` in
  `desk.yml`, and plans kept beside the docs go in a folder `desk.yml` lists as `unchecked`; see
  [Rundesk](references/rundesk.md#folder-settings).
- **Pages first, folders when a subject has three or more pages.** A page or folder at the top is a
  section, and a folder inside a section is a group. A small product's docs are one flat folder of
  pages; see [Organization](references/organization.md#sections). Name folders and pages in lowercase
  words joined by dashes; a docs viewer labels a folder by its name, `payments` as "Payments".
- **An `NN-` prefix sets the order** (`01-start`). Number a folder's entries all or none, and only where
  order matters to a reader: a prefix is part of the path, so renumbering breaks links. Rundesk hides
  the prefix; GitHub shows it.
- **`README.md` is a folder's home page**, the file GitHub shows under the folder's listing and a docs
  viewer opens from the breadcrumbs. Every section and group has one that introduces its subject and
  links every page and folder beside it in a table, one row each: the page linked, and one line on what
  it covers. A family's `README.md` is the family's front page, never one of its members.
- **Every page has a title**: the front matter's `title`, or a `# ` heading when there is no front matter.
  A viewer that finds neither shows the file name.
- **Folders sit at most two deep** below the docs folder: a section, and a group inside it. A deeper
  folder means the section holds two subjects.
- **Keep docs pages out of paths git ignores**: an ignored page is not part of the docs anyone else
  receives.

## The page

```markdown
---
title: Refunds
subtitle: full and partial refunds, their limits and the customer's receipt
intent: |
  Refunds exist so that a customer charged wrongly gets their money back without asking twice, and so
  that a refund is never issued by accident.
infobox:
  - group: Limits
    rows:
      - { label: Window, value: 90 days, note: after the charge }
---

A **refund** returns all or part of a charge to the card it came from, so a customer charged wrongly is
repaid without asking twice.[^refund] [Charges](charges.md) are described on their own page; this page
covers what a refund does.

## Window
...

[^refund]: [`issue_refund()`](../../src/billing/refund.py) credits the charge's own card, in full or
    in part; its comment gives the purpose.
```

**Front matter is YAML between `---` lines**, which a docs viewer reads and an agent reads as it is. Use
only these keys.

- **title**: the page's name, as a nav, a header and search show it. With a front matter title the
  body has no `# ` heading, or the title shows twice. A page with no front matter opens with `# Title`.
- **subtitle**: one line naming the things the page covers, in lower case, no full stop (`summary` is
  read when there is no `subtitle`).
- **intent**: what the thing is **for** and what outcome it should produce, in one to three sentences,
  never how it works. Every sentence on the page serves it; one that does not is cut.
- **infobox**: the names, figures and rules a reader scans for; see [Infobox](references/infobox.md).
- **Front matter that does not parse is shown as text** at the top of the page: quote any value holding
  `: ` or ` #`, starting with a symbol, or that looks like a number, such as a version `"1.10"`.

**Every page is an encyclopedic article about one subject**: a feature, a concept, a command, a setting.
It is not a loose README, a task list or a log of what was built. Its parts are fixed:

- **A lead that names the subject in bold** and says what it is and why it exists, never where it is set
  up, stored or shown. It links sideways and says what the page is not about, so a reader looking for
  the neighbor's subject goes there.
- **Sections that name aspects of the subject** (Window, Partial refunds, Receipts), using `##` and
  `###`, the two levels an outline lists. Never questions, and never tasks except on a how-to.
- **Dense, neutral, cited prose** stating what the system does: no advice, persuasion or history.
- **A link wherever a term has its own page**, the first time it appears in each section, and **every
  page reachable**, linked from its folder's `README.md` and from the pages about its neighbors.
- **The same layout as its siblings** when they are the same kind of thing; see
  [Page families](references/page-families.md).
- **Three to five sections, about 500 words of prose** (code, tables and footnotes aside). Past that the
  intent is too broad: split the page into a folder with a `README.md` and a page per subject. The count
  is a guide: a section left with one sentence folds into its neighbor rather than standing alone.

**Answer first, detail after**, at every level: the lead answers the page, a section's first sentence
answers the question a reader brought to it, a sentence's first clause answers the sentence.

**A page that explains how something works or when it happens follows one case through**, such as one
invoice from creation to its last reminder, in the order a reader meets it, and says which step
decides the outcome the reader came about. A list of the parts at even weight, each true of any
system, leaves the reader to assemble the machine; each step still cites its code.

**The sections build toward the intent, in the order a reader meets the subject**: what it does in
ordinary use, then its limits, then how it fails. Each holds only its own aspect, so a fact about
output never closes a section about resizing. A page whose sections could be shuffled with nothing lost
is a pile of true facts, and one whose intent survives deleting a section did not need that section.
On a page that explains (a purpose, a concept, its reasoning), each reason is tied to what it supports
by a cited "because", and the objection a reader would raise is answered where it arises, from the
requirements or a code comment, never from the writer. **A reason no code holds** (one that lives only
in a decision, a commit message or agent instructions) is left out: state the rule alone, never cite a
document to supply the reason, and never drop a true rule because its reason cannot be cited.

## Readers

| Reader | Reads | Comes for |
|---|---|---|
| Whoever decides what it is for | the intent, the lead, the home page | whether the project does what it was meant to |
| Teammate | the prose, the footnotes, the reference pages | the behavior to preserve, and where it happens |
| Customer | a page written for customers | what to do, what they will see, what is refused |
| Agent | the raw markdown, front matter and footnote paths included | what the code must do, and where to check |

**One page serves every reader**, never one per reader: plain words carry the sentence and the exact
name follows, as code ("A session ends thirty minutes after its last request, set by
`session.timeout`."). A page for customers uses "you" for the reader and names no function or field
in its prose; its footnotes still cite the code.

**Write from where the reader sits.** They arrive with a task and the interface's words, never the
writer's working names, shorthand or file layout.

- **One point of view a page, chosen by its kind**: a page that gives the reader steps (install,
  quick start, a how-to) calls them "you" throughout, as its commands already do; a page that describes
  the system names the reader as the project's other pages do (the person, the account owner). Never
  both on one page, except in a runbook: its steps use "you", its descriptions stay in the third
  person, and the person its work is done for is "the person you work for".
- **Known first, new last**: a sentence opens on what the reader already has, the subject or the term
  from the sentence before, and ends on the new fact, where the weight falls.
- **A term is defined where it first appears**, in the reader's words, and then held exactly. A table
  cell or list item reads alone: never "the same" or "as above".

## Naming and voice

**Every name you choose is a noun phrase for the thing a reader wants**: a title, a heading, a folder, an
infobox label, a column. Find the section by its question; name it by the answer (**Expiry**, not "When
does a session end?"). **A heading never asks, rates or points**: it does not open with a question word
or This, That, These, Those, Our or Here, and it holds no Overview, Important, Note or Details. **Names
the software owns are written exactly**, as code, even when poor. When no good name exists, the section
is wrong, not the name. [Naming and grammar](references/naming-and-grammar.md) holds the full rules.

- **The consequence, not the mechanism.** "An expired session does not lose your draft", not that one
  setting outlives another.
- **Short sentences, ordinary words, present tense, active voice, and a named actor**: you, the account
  owner, an agent, the server, the nightly job; never "someone", "we" or a bare "the user".
- **A person or a concrete thing acts, never an abstraction**: "the server refuses an upload over
  4 kB", not "size enforcement prevents large uploads". An abstract subject hides who does what.
- **Software gets only the verbs software does**: it stores, sends, counts, matches, totals, applies a
  rule and refuses, while people and the business learn, know, decide and judge. "Routing applies the
  rule ops set", not "routing decides where each lead goes": the rewrite names who set the rule, so the
  outcome has an owner, and states something a teammate can build and test. A team or company that
  learns ("the support team learns which errors recur") is a real actor.
- **Name the thing, not its category**: the `Export` button, the nightly run, never "the
  functionality", "the mechanism" or "the process". A word the software itself owns ("process" on a
  page about processes, "the core" once defined) is the thing's name, not a category.
- **Short is the default; the fact a reader must not miss is the shortest.** A sentence past about
  thirty words is two, and a paragraph of one even length gives the reader no place to stop. Splitting
  may add a few words; the length hint is judged, so a page a little over for that is fine, and no fact
  is cut to get under it.
- **A list that splits a long sentence hangs off a cited lead-in ending in a colon**, and each item
  cites its own fact. A bare "It is one of:" states nothing; the lead-in may state no more than the scope
  of the code it cites ("Each kind of terminal reads its own states:"), never a fact invented to fill
  it. An infobox value stays whole in one sentence: split around it, never through it.
- **Cause and effect stay in one sentence** when it is under about thirty words. Past that, state the
  effect, then "That is because…", cited; never a bare "So…".
- **Name the project or the part that acts; never "this project" or "our tool".**
- **No sentence without a statement**, and no hedge ("typically"), minimizer ("simply"), marketing
  ("powerful"), open list ("etc.") or "currently".
- **A surprising decision gets one clause of reason**, from the requirements or a code comment, never one
  you supply. **State the rule, never who asked for it or when.**
- **Numbers a reader would notice, in units they feel**: thirty seconds, 4 kB, 90 days.
- **Bold the fact a reader must not miss**, once or twice a section.
- **Text the software shows is code, word for word**: `New invoice`, `Lead not found.` It stays whole
  on one line, never wrapped or split, so it can be searched; it does not count toward the thirty words,
  and the word bans do not reach inside it. A sentence holding several messages is a table.
- **Spelling follows the project's published copy**, and American English when it has none, in words a
  person says aloud; docs in another language follow that language's conventions.

## Choosing a block

| The reader needs | Use |
|---|---|
| Steps in order, with no choices | a numbered list |
| A checklist a person works through | a task list (`- [ ]`) |
| Three or more things compared on the same attributes | a [table](references/tables.md) |
| The few facts they scan for | the [infobox](references/infobox.md) |
| A flow that branches, loops or passes between parts | a [diagram](references/flowcharts.md) |
| The database's tables, columns and how they join | entity diagrams of the whole schema; see [Database schemas](references/database-schemas.md) |
| How much, when the shape is the point | a [chart](references/charts.md) |
| Something on screen to find | a cropped screenshot |
| A command, a settings file, a request, an output | a fenced code block naming its language |
| A warning they must not miss | a callout |

- **Callouts are GitHub's alerts**, one or two a page: `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`,
  `> [!WARNING]`, `> [!CAUTION]`, the marker alone on the first line, then a sentence or two.
- **Images are files in the project**, in `docs/assets/`, linked relatively, with alt text saying what
  they show: `![The New invoice button](../assets/new-invoice.png)`. A web image breaks when its host
  moves, and some viewers never load one. Never put text a reader must search or copy only in an image.
- **Code longer than one line is a fenced block naming its language** (`sh`, `yaml`, `py`), so it is
  colored and copied whole.
- **No raw HTML.** GitHub strips much of it and other viewers draw none, so `<br>`, `<details>` and
  `<img width>` vanish from the page. A table that needs a line break is two tables.
- **No horizontal rules** (`---` between paragraphs). A heading and its space set a section apart, so a
  rule adds nothing; a break the page needs is a heading.

## Truth and coverage

- **Never invent.** Everything comes from the code, the stated requirements and published copy, or an
  outside service's documentation, never from what is typical or plausible. Every sample and message is
  copied from a real run or from the code. **Read the code for every claim**, not another page.
- **Never write a value that changes every release**, such as the current version or a count of
  releases: cite where it is defined, and say what it is for.
- **When the page and the code disagree, the page is wrong**: fix it, and report a behavior that looks
  wrong to the person, or where the project tracks its work. A confident sentence covering a gap is the
  worst thing a page can hold; leave it out and ask.
- **Behavior no page mentions is as wrong as a page the code contradicts.** Inventory from the code,
  never from the docs: commands and options, screens and settings, endpoints and events, data a person
  sees or changes, refusals, messages and limits, jobs and outside services. Each gets a page or a
  section; plumbing a reader never meets stays out, except a database's schema, which is drawn whole
  ([Database schemas](references/database-schemas.md)). **A setting is a sentence on the page whose behavior
  it changes**, unless the project defines a settings file a person edits.
- **Docs change in the same change as the code**, and **describe only what is built**: plans, bugs and
  unbuilt requirements never become a "Planned" note. Do not document absence, and delete what is no
  longer true rather than noting that it changed.

## Checking

**Run the project's docs check when it has one**, over the whole docs folder after the last edit. Rundesk
has one, in its Docs view and as a tool agents call; [Rundesk](references/rundesk.md#running-the-check)
says how to run it and what each finding means. A docs site's own build or link checker counts too.

- **Fix every warning where the page stands**, never by moving a page, deleting a true sentence or
  hiding a figure, which quiets the finding and leaves the page worse.
- **A hint is a judgment**: take it where it makes the page better, and never rename, pad or split a
  page only to quiet one.
- **Never turn a check off to silence it** on real docs pages; that hides from everyone what the pages
  cannot back. Change a check's settings only when the person asks, and say so.
- **A check cannot tell whether a citation proves its sentence**; that is the writer's work.

**With no check**, apply the [Checklist](#checklist) by hand to every page the work touched, and open
every link and footnote to confirm it resolves.

## Checklist

Read the page once for each line before calling it done.

1. The front matter has a title and a subtitle; a page about a feature has an intent saying what it is
   for; the body repeats no `# ` title.
2. The lead names the subject in bold and says what it is and why it exists. Every term with its own page
   is linked, and the folder's `README.md` lists the page.
3. Every heading is a noun phrase naming its section, and each section's first sentence answers it.
4. Every sentence and table row that states something carries its own footnote, linking the code file,
   naming the function, never a line, and saying what the code does.
5. Every claim was checked against the code again, not against the draft; nothing is invented.
6. No hedge, filler, open list, vague actor or pointer at the project.
7. Shuffle the sections in your head: the page reads worse, because each follows from the one before.
   Delete each in turn: the intent loses something every time.
8. The subject of most sentences is a person or a concrete thing; the page holds one point of view;
   every term is defined where it first appears, and every name, label and abbreviation is one the
   reader knows or is told.
9. Read every sentence as the reader would, someone who was not there: can they say who does what, to
   what, and what it means for them? Rewrite the usual failures as the plain event: software given a
   mind, a metaphor in place of the mechanism ("the brain of the platform"), and a noun stack hiding a
   process ("routing by learned value"). A page explaining how something works follows one case
   through and marks the step that decides the outcome, rather than listing parts at even weight.
10. No stock glue or category noun is left from [Naming and grammar](references/naming-and-grammar.md);
    no sentence runs past about thirty words, and each shortest one carries a fact the reader must not
    miss.
11. The infobox reads alone as statements, and every row was written from the cited sentence that states
    it, never pasted into the text to match.
12. Each table follows its reference and is introduced by its heading or a cited sentence, never a filler
    sentence; each diagram and chart is introduced by a cited sentence; the text still says what each
    shows.
13. Links are relative, point at files, and resolve from where the page sits.
14. Nothing describes work not yet built, and the page passes the placement test.
15. The whole-folder docs check, when the project has one, reports zero warnings, hints were assessed on
    their merits, and the raw file reads well with no viewer at all.

Read [Sources](references/sources.md) when auditing or changing a rule here.
