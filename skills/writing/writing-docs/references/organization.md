# Organization

Read this before setting up a docs folder, adding or renaming a section, moving, splitting or merging
pages, turning existing documents into docs, and before reviewing more than one page. It holds where the
structure comes from, what a section and a home page hold, the placement test every page passes, when to
split and merge, the tree review, how people organized four well-known docs, and one product organized well and badly.

**Docs are organized as a wiki is**: each page an article about one subject, each folder a subject with
a home page listing its articles, and every page linked from its folder and from the pages about its
neighbors, so a reader reaches any page by following links.

**Docs can pass every check and still be organized wrongly.** The docs check reads sentences and links; it
cannot tell that a page sits in the wrong section, that a section has lost its subject, or that the
product's main part has no page. A reader who knows the product sees those errors in the nav at a glance,
and then stops trusting the pages under it. Structure is the writer's and the reviewer's judgment, and the
tests below are how that judgment is made.

The example is an invoicing application, chosen because most readers have seen one. Nothing about the
method changes for another product.

## Sources

**The structure comes from the product as a person meets it**, never from what was written or built
first. Read these, in this order:

1. **The product's own navigation**: its menus, sidebars, tabs and settings tabs. A product with no
   screens has one too: the commands its help lists, the resources its API names, the topics of its own
   guide. The builders already grouped its parts for the people who use it, and those people look for a
   page under the same word.
2. **The product's published copy**: its website, README, store listing and release notes. It states
   what the product is, who it is for and how its parts are grouped, in words approved for the public.
   Treat it as a stated requirement: a purpose or audience it gives is written without asking again.
3. **The code**, for what each part does, and for the parts the navigation does not show: jobs, outside
   services, permissions.

These are leads, never sources of structure:

| Not a source of structure | Why |
|---|---|
| Existing documents, their headings and their order | They record what was written down, and when. The part that never needed a document is most often the main one |
| Phases, milestones, tickets and release order | They are the order the work happened in, which a reader never meets |
| The code's folders and modules | They group by how the system is built. A person meets one feature that three folders build, and a page per module is the source tree retold |
| A settings screen | It groups by where a value is edited. A setting belongs on the page whose behavior it changes |
| The teams that own each part | A reader does not know who owns what, and it changes |

## Sections

A **section** is one subject at the top of the docs: a page when the subject fits on one, and a folder
only when the subject has several pages, which then list under its name in the nav, one level in.

- **Start flat.** A small product's docs are one folder of pages, each named for a subject or a task,
  as Laravel's hundred pages are. Make a folder when a subject has three or more pages, never to make
  the tree look organized: a folder of one or two pages is a page with extra clicks and an extra home
  page to keep.
- **A section is one subject a person meets in the product**, named with the product's word for it.
  "Architecture", "Internals", "Phase two", "Other" and "Misc" name no subject a person meets. When the
  product calls a thing Notifications, the page or folder is `notifications`, not `alerts`.
- **Every page in a section is about that subject.** Test each page against the section's name.
- **Three to seven folders at the top**, once the docs have folders. Fewer, and the nav is one long
  list; more, and a reader scans section names as long as they would have scanned pages.
- **A section of one page is folded into its neighbor**, or its page moves to the top of the docs. A nav
  of single-page sections is a list with extra headings.
- **The sections, in order, lead a first-time reader** from what the product is for, to the parts a
  person uses most, to the parts they configure, to reference. Number them (`01-start`, `02-invoices`)
  only when that order matters more than finding a page by its name; most readers arrive looking for
  one page.
- **Engineering material a person never meets** (architecture records, runbooks, release steps) lives in
  its own section named for what it is, such as `development`, or outside the docs folder, never mixed
  into a product section.

## Groups

A **group** is a folder inside a section: a parent subject and the pages beneath it.

- **A group holds a subject with parts or kinds**: providers under payments, channels under
  notifications. Each child is a part of, or a kind of, the group's subject.
- **A group has a `README.md`** that introduces the subject and links every page in it, most often in a
  table that compares them. See [Page families](page-families.md).
- **Two levels are enough**: folders sit at most two deep below the docs folder, a section and a group.
  A group inside a group is a sign the section holds two subjects, and the docs check flags it
  (`depth`).

## Home pages

**`docs/README.md` is the docs' home page**, listed first and the page a reader opens first. It says, in
one screen:

- **Purpose**: what the product is and what it is for, from the published copy.
- **Readers**: who it is for, named as the published copy names them.
- **Scope**: the sections, each linked with one line saying what it covers, and what the product leaves
  to other systems.
- **Where to start**: the page a new reader opens next.

It invents nothing: where no published copy or stated requirement gives a purpose or an audience, ask the
person you work for rather than writing a guess. Its sentences are held to the citation rule like any page's: a
sentence that only directs the reader to another page needs no footnote, and a sentence or table row that
also states what the product does cites the code itself, even when it links a section.

**A section's or group's `README.md` is that folder's home page**, opened from the breadcrumbs. It is
titled with the subject (**Payments**), its lead names the subject in bold and defines it, and it lists
every page and folder in the folder in a table, one row each: the page linked, and one line on what it
covers. A missing page then shows as a missing row, and the docs check flags it (`home`). [Page example](page-example.md) shows one. A folder with no
`README.md` (or `index.md`) opens its first page from the breadcrumbs, which leaves the subject
undefined.

## Placement

**Run this test on every page**, when it is written, when it moves and in every review:

1. **It is a kind of its parent, or a part of it.** Say "*page* is a kind of *folder*" or "*page* is a
   part of *folder*" aloud. An invoice reminder is a part of invoices. A file viewer is neither a kind nor
   a part of payments, so it does not sit there.
2. **It sits in the section a reader would look in** when they know the product and not the docs. Ask
   where the product itself shows the thing.
3. **No other page covers the same subject.** One concept is one page. A thing that comes in two kinds,
   such as an account that is personal or shared, is one page, or one group with a page for each kind;
   never two unrelated pages in two sections.

- **A page is a subject a reader would look for by name.** A page holding what did not fit on another,
  such as "Other rules" or "More about invoices", fails the first test: it is a piece of a page, not a
  part of a subject.
- **Two pages with one title are read side by side.** Under different folders they can be two subjects,
  such as a size limit and a rate limit, or one subject written twice. One subject has one page, and the
  other links to it.
- **A page for one member of a cross-cutting set states only what differs there.** A page for one platform
  links to the page that owns each subject, and never retells it.

A page that fails the first test moves. A page that fails the second moves, or its section is renamed to
the subject its pages share. Two pages that fail the third are merged, or one becomes the group's
`README.md` with the other beneath it.

**A hint is fixed by changing the page, never by moving it.** A page moved to quiet a check sits under a
parent it is not a part of, and the structure is worse for it.

## Subjects

**A page defines its subject by what it is and what sets it apart**, in the first sentence of its lead.

| Never | Because | Instead |
|---|---|---|
| "A payment provider is an entry in Settings › Providers." | It says where the thing is edited | "A payment provider is the outside service that charges a customer's card when an invoice is paid." |
| "Reminders are stored in the `reminders` table." | It says where the thing is stored | "A reminder is an email sent to a customer whose invoice is past due." |
| "Reports is the fourth tab." | It says where the thing is shown | "A report totals what was invoiced, paid and overdue across a period." |

Where a thing is set up, stored or shown is a fact about it, stated later on the page and in the infobox.

## Splitting and merging

- **Split a page** when its prose passes about 500 words, it needs more than five sections, or a section
  has grown a subject of its own that a reader would look for by name. The page becomes a folder: its
  lead and the parts every child shares go into the folder's `README.md`, and each subject becomes a page
  beneath it. The docs check flags an overlong page; the fix is a split along subjects, never cutting
  true sentences to fit.
- **Merge pages** when two cover one subject, when a page is a paragraph that only makes sense beside
  another, or when a folder holds one page.
- **Never split by reader.** A page for whoever decides what the product is for and another for engineers
  drift apart; one page serves both, as `SKILL.md` describes under Readers.

## Moving pages

A page's path is its address, so every move, rename and renumbering breaks links.

1. **List every link into the page** before moving it: search the docs for its file name.
2. **Move the file**, then fix each link into it.
3. **Fix the moved page's own links and footnotes.** A relative link counts `../` from where the page
   sits, so a page moved one folder deeper needs one more `../` on every page link and every code link in
   its footnotes.
4. **Fix the `README.md` of both folders**: the old one stops listing the page, the new one lists it.
5. **Run the docs check**, which names every dead link that remains.

## Completeness

**A set lists every member the product has.** When the product builds for three platforms, supports four
providers or offers five plans, each has its page under one group, and the group's `README.md` has a row
for each.

- **Count the members from the code and the published copy**, never from the pages that exist: the build
  targets, the provider list, the supported list on the website.
- **A missing member is a coverage gap**, reported like any other behavior no page covers. The member most
  often missing is the main one, built first and never written about.

## Tree review

**Review the tree before any page's content.** A review that opens the first page and starts reading
never sees the structure, and passes docs whose every page is true and whose nav is wrong.

1. **List the tree** with a command, not by eye: every folder and page, with each page's title (use the
   folder the project names for its docs, if it names one).
   ```sh
   find docs -name '*.md' -o -name '*.markdown' | sort
   ```
2. **Read the section names alone, in order**, beside the product's navigation and published copy. Each
   part the product names has a section or a page; each section is one subject.
3. **Run the placement test on every page.** Sort the list by title too, and read each pair that share
   one.
4. **Check every folder has a `README.md`** that defines its subject and links every page in it.
5. **Check each set for completeness**, counting members from the code and the published copy.
6. **Read the first sentence of every lead**, and name each that defines its subject by where it is set
   up, stored or shown.
7. **Report the tree's findings first**: the page or folder, the test it fails, and the move, merge,
   rename or new page that fixes it.

## Existing documents

Turning a project's existing documents into docs is not a conversion. **The old documents are leads: they
say what to look for in the code, and they decide nothing about the structure.**

1. Read the [sources](#sources): the navigation, the published copy, then the code.
2. Write `docs/README.md` and the section list, and show both to the person you work for before writing
   pages.
3. Map each old document onto that structure: the page it informs, or nowhere. Material about a phase, a
   plan, a decision record or how the code is laid out is engineering material, and stays out of the
   product sections.
4. List what the structure holds that no old document covers. Those pages are written from the code;
   they are most often the product's main parts.
5. Write each page from the code, citing the code and never the old document. A statement found only in
   an old document is a lead to check against the code, and is written only when the code or a stated
   requirement supports it.
6. Move plans and known bugs from the old documents to wherever the project tracks its work, or list them
   for the person you work for; plans the person wants beside the docs go in a folder the docs check
   skips ([Rundesk](rundesk.md#folder-settings) lists them as `unchecked`).
7. Ask the person before deleting or moving an old document, then run the tree review and the docs
   check.

**An old heading is never mirrored.** A nav that reads like the old documents' table of contents was
converted, not organized.

---

## Docs people organized

**Read these before deciding a structure.** Organize by what the reader needs to find, not by the
code's modules, a tool list or the old documents, and give the main parts more depth than the rest.
These trees were organized by people, for readers:

| Docs | Top level | What it shows |
|---|---|---|
| Laravel | one flat folder of about a hundred pages, one per feature or task (`routing.md`, `queues.md`, `validation.md`), listed under eleven plain headings: Getting Started, The Basics, Digging Deeper, Security, Database, Testing and the like | A whole web framework fits in about a hundred pages, each named for what a reader came to do |
| Django | `intro/` (the tutorials), `topics/`, `howto/`, `ref/`, `faq/` | Learning, understanding, doing and looking up are kept apart |
| Kubernetes | Getting started, Concepts, Tasks, Tutorials, Reference | "A task page shows how to do a single thing", with minimal explanation and a link to its concept |
| Stripe | the reader's jobs first ("Accept payments online", "Sell subscriptions"), then its products; the API reference kept apart from the guides | The reader's job leads, and the code's shape is kept for the reference |

What they share, and what to take from them:

- **Each page is one kind of page.** Diátaxis names four kinds (tutorial, how-to guide, reference,
  explanation), which Django's and Kubernetes' top-level sections resemble, and finds that blurring
  them "is at the heart of a vast number of problems in documentation". Sections here are the product's subjects, so keep the kinds
  apart on the page: a page about a subject explains it, a how-to gives steps, and a list of every
  option is a [reference page](reference-pages.md).
- **Reference follows the thing; the rest follows the reader.** A reference's structure should
  "reflect the structure or architecture of the thing it's describing", so a page listing every tool,
  endpoint or event may follow the code. A section a person browses never does.
- **Depth follows need, not the size of the code.** Most features earn a section or a paragraph, not a
  folder. Before giving each item a page, ask whether a reader would look it up by name: a run of
  near-identical pages (one per refusal list, one per event kind) is one reference table.
- **Few, distinct sections, flat beneath them.** Flat trees work "if you have distinct, recognizable
  categories", and "categories that are specific and do not overlap are the easiest to understand."
- **Structure grows from the pages.** Never create empty sections to fill a scheme; a section is made
  when its pages exist.
- **Test a tree on a reader.** Give someone who knows the product, not the docs, three things to find,
  and watch where they look: that is a tree test, and a wrong first click is a misplaced page.

## Done badly

The application's menu reads Invoices, Customers, Payments, Reports, Settings. Its website says it is
"for freelancers who bill by the hour" and runs on the web, on iOS and on Android. Its old documents are
an architecture overview, a plan for "Phase 2: Android", and a settings reference.

```text
docs/
  README.md                    "Welcome to the docs!"
  architecture/
    overview.md
    data-model.md
  phase-2/
    android.md
  settings/
    providers.md               "A payment provider is an entry in Settings › Providers."
    reminders.md
    saved-reports.md
  billing/
    invoices.md
    pdf-viewer.md
    personal-accounts.md
  teams/
    shared-accounts.md
```

Every page here can pass the docs check.

## Done well

```text
docs/
  README.md                    Invoicing for freelancers who bill by the hour, and where to start
  invoices.md                  creating, sending and numbering an invoice
  reminders.md                 the emails a customer gets once an invoice is past due
  customers.md                 personal and shared accounts, on one page
  payments/                    a folder, because each provider needs its own page
    README.md                  Payments, with a row for each provider the code supports
    stripe.md
    paypal.md
  reports.md                   the totals, and the reports a person saves
  platforms/
    README.md                  Platforms, and what differs on each
    web.md
    ios.md
    android.md
  assets/
```

## Differences

**The tree is flat until a subject needs a folder.** Invoices, reminders, customers and reports are each
one page at the top; payments and platforms are folders because each has a page per provider or per
platform. A folder for every menu item would give four folders of one page each.

**The sections are the product's own.** Invoices, Customers, Payments and Reports are the words on the
application's menu. "Architecture" and "Phase 2" were the old documents' headings, and no person using the
application meets either.

**The home page says what the product is and who it is for.** "Welcome to the docs" states nothing; the
website already said who the application is for.

**The main platform has a page.** The old documents described Android because Android had a plan. The web
application, built first, had none, so the mirrored docs left it out. Counting platforms from the website
found three.

**A setting sits on the page it changes.** Reminders are a part of invoices, and providers a part of
payments. A Settings folder grouped them by the screen they are edited on.

**Saved reports are a section of the reports page**, not a page in a Reports folder: a reader looking
for them opens Reports, and one page holds what the totals are and how a person keeps them.

**One concept is one page.** An account is personal or shared; the failed version split it across two
sections, and neither page said what an account is.

**The viewer left the place it did not belong.** A PDF viewer is neither a kind nor a part of billing. It
is described on the page for the thing a person opens with it.

**Every folder has a home page.** The two `README.md` files define their subjects and list their pages,
so a missing provider shows as a missing row.

## Definition of done

1. `docs/README.md` states purpose, readers and scope from the published copy, and where to start.
2. Every section is one subject a person meets in the product, named with the product's word; a subject
   is a page until it has three or more, and no folder holds fewer.
3. Every folder has a `README.md` that defines its subject and links every page in it.
4. Every page passes the placement test: a kind or a part of its folder, in the section a reader would
   look in, and the only page on its subject.
5. Every set lists every member the code and the published copy name.
6. Every lead's first sentence says what its subject is.
7. No section, page or heading mirrors an old document, a phase or a folder of the code.
8. No page was moved to satisfy a check, and every link survived every move.
9. The docs are in proportion: depth follows what readers need, not how much code there is, and no run
   of near-identical pages stands where one reference table would serve.
