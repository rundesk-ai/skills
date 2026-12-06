# Rundesk

Read this when the project is opened in Rundesk: its `desk.yml` names the docs folder, an agent has
Rundesk's docs check, or a page is read in Rundesk's Docs view. None of it is needed elsewhere; every
rule in the skill holds without it.

## Folder settings

**Rundesk's docs folder is `docs/`**, unless the project's `desk.yml` names another with `docs:`
(`docs: handbook`, a path inside the project). No `desk.yml` is needed. `docs: false` turns the Docs
view and the check off for the project. `docs:` may also be a map, which the Docs view and the check
both follow:

```yaml
docs:
  path: docs            # the docs folder; docs when left out
  unchecked: [plans]    # folders inside it whose pages get no findings at all
  check:
    length: 800         # the length hint's words; 500 when left out
    hints: [stale]      # false for no hints, or the kinds to turn off; all on when left out
    citations: false    # turns off uncited and citation; on when left out
    code: ["skills/**/*.md"]   # markdown outside the docs folder a footnote may cite as code
```

- **`unchecked`** is the one place in the docs folder for plans, proposals and notes. Its pages get no
  warning, hint or citation mark, and no folder finding counts them, but they still show in the nav, and
  a link to one from a checked page is still checked. Add a folder there when the person wants plans
  kept beside the docs; never move a real docs page into one to clear its findings.
- **`check`** changes what the check reports for everyone on the project. Set it only when the person
  asks, or the project's conventions call for it (docs that describe no code, reference pages that run
  long), and say so to the person. **Never set it to silence warnings on real docs pages**, which hides
  from everyone what the pages cannot back. `hints` takes the kinds in [Hints](#hints).
- **`check.code`** is for a project whose product is markdown, such as a catalog of skills or
  prompts: there the markdown is the code, and a footnote may cite a file the globs match, down to
  the heading that makes the sentence true. Every other citation rule still holds, and a page of the
  docs folder never counts as code. In a glob, `**` stands for any number of folders, `*` for any run
  of characters in a name and `?` for one character.
- A value of another shape (a `length` that is not a whole number, an `unchecked` path that is
  absolute or climbs out with `..`) is ignored and its default used, with no message.

**Pages are not the docs.** A project's Pages hold the person's own writing, a story, an essay or
notes, which Rundesk keeps in its own data and never in the project's folder. None of this skill's
rules apply there, the docs check never reads it, and an agent reaches it only through Rundesk's
Pages tools.

**To give everyone working in the project these rules**, list `writing-docs` under `skills:` in
`desk.yml`. For each person, Rundesk reads a bare name as their own skill of that name first, then the
one package skill of that name; a name two packages share is passed over, and `<package>:writing-docs`
names one package's skill exactly. A skill of that name already in the project stays as it is, and a
person whose library has none sees the name marked as missing.

## Docs view

The Docs view draws the docs folder with a nav, breadcrumbs, a header, the infobox, an outline, drawn
diagrams and clickable citations. It reads the folder this way:

- **Folders are sections, files are pages (`.md` or `.markdown`), nested folders are groups.** Pages at
  the top of the folder list first, then each section, each level indented.
- **A folder's label is its name** without its order prefix, dashes and underscores as spaces, each word
  capitalised: `02-payments` is "Payments".
- **An `NN-` prefix (one to three digits, then a dash or underscore) sets the order and never shows**;
  `2024-report` keeps its year. Pages and folders sort by name, numbers in numeric order, `README.md`
  first.
- **`README.md` is a folder's home page**, opened from the breadcrumbs; an `index.md` serves when there is
  no README, and with neither the folder's first page opens.
- **The nav shows each page's title**: the front matter's `title`, else its first `# ` heading, else the
  file name labeled as a folder is (`02-first-run.md` shows as "First Run").
- **The outline lists `##` and `###`.** Front matter's `title`, `subtitle`, `intent` and `infobox` are
  read; TOML front matter between `+++` also works there, but shows as raw text on GitHub.
- **It draws no raw HTML and loads no web image**: `<br>`, `<details>` and `<img width>` vanish, and a
  web image shows its alt text. A horizontal rule is drawn as space alone.
- **A leading `/` in a link reads from the project's root**, and a folder link opens its home page; other
  viewers differ, so link the file itself.
- **In a git repository, a page git ignores is drawn gray in the nav and never checked**: it is not part
  of the docs anyone else receives.
- **A diagram that does not draw** is shown with Mermaid's error under its code.

## Running the check

Rundesk checks a project's docs and reports each finding with its page, line, kind and what to change:
in the Docs view (a count in the page's header that opens the list, a red count beside the page in the
nav), and through Rundesk's docs check tool (`docs_check` on its MCP server), for the whole folder, one
folder (`path: guide`) or one page (`path: guide/setup.md`). **It never blocks.**

1. **Run it over the whole docs folder after the last edit**, and confirm its page count covers the docs
   the work meant to check: zero pages checked is not a pass for docs that exist.
2. **Fix every warning where the page stands**, never by moving a page, deleting a true sentence or
   hiding a figure, which quiets the finding and leaves the page worse.
3. **Take a hint where it makes the page better**, and never rename, pad or split a page only to quiet
   one.
4. **Clear `stale` only by reading the page against the cited code's changes** and correcting what they
   made untrue.
5. **Finish with zero warnings.** The check cannot tell whether a citation proves its sentence; that is
   the writer's work.

It lists at most 200 findings, the warnings first when there are more, and counts the rest;
`summary: true` gives the count of each kind and the pages with most instead, which a whole folder past
200 findings gets by default. Fix a large folder a page or a folder at a time. When the project sets any
`check` value, the report ends with a line naming them, such as
`Settings from desk.yml: length 800; hints off: stale; citations off; unchecked: plans`: a finding that
setting turns off is missing on purpose, and a setting absent from the line was not read.

The check reads every page of the docs folder, its home page included, and nothing outside it: markdown
elsewhere in the project has no citation requirement.

## How statements are read

The check reads a page's prose as statements: each sentence of a paragraph, each list item (each of its
sentences), and each table row below the header. A sentence ends at `.`, `!` or `?`, with any closing
quote, bracket, emphasis and footnotes after it, where a space and the start of the next follow: a
capital in any script, a digit, code, emphasis, an opening bracket or quote, or a lowercase word. A full
stop after a single letter or an abbreviation (`e.g.`, `i.e.`, `etc.`, `vs.`, `cf.`, `approx.`, `incl.`,
`al.`, `no.`, `fig.`, `ca.`) does not end one before a lowercase word, and a version number such as `1.2`
has no space after its stop. Inline code is read as code across line breaks within its paragraph, so its
punctuation, tags and links are never the page's own.

A statement needs no footnote when it:

- holds no letters;
- only points to another page (a `.md` link) and gives no digit, the targets of its links aside;
- is only links;
- is a bold label of four words at most with no verb, closed by `.` or `:` and followed by text in its
  paragraph (`**Limits.** Each refund…`), or a bold name alone with no full stop (`**Options:**`); a bold
  sentence with a full stop and nothing after it is a statement;
- is an instruction: on a page in English, it opens with a verb such as Open, Click, Run, Commit, Tag,
  Push, Pin, Export, Approve, Merge, Deploy, Publish, Rebase, Sign, Upload, Download, Restart or Review
  (past any bold lead-in, `**Note.** Run it`), gives no digit, and states no effect: "so" or "to" and a
  verb after it ("Run it so the cache clears", "Run it to rebuild the index") makes it a statement. On a
  page not in English (fewer than one word in ten among the commonest English words), a list item with no
  digit passes instead.

## Warnings

A warning is a page that states what it cannot back, or will not draw or link: fix every one.

| Kind | Finds | Fix |
|---|---|---|
| `uncited` | a statement with no footnote; marked "citation needed" in the Docs view | cite the code that does it, or cut a sentence that states nothing |
| `citation` | a footnote that links no file; cites a document (`.md`, unless `check.code` counts it as code, or a PDF the project holds), a folder or a line number (`#L86`); links a file that is not there, or one git ignores (its number drawn red); names a file instead of the code (link text that is the end of the file's path, or a name with its extension) and names no code in its words; link text that is code alone (`` `save()` ``, `` `Tools::save()` ``, `` `MARK` ``) whose name, the last part after `::` or `.` with its call left off, is not a whole word of the cited file (its number drawn red, the reason on hover); or says nothing after its link | link the code file relative to the page, name the function, constant or key in the link text as the code spells it (for a file with none, such as a workflow or a migration, its job or table as code in the words), and say in a few words what it does |
| `infobox` | an infobox value no sentence states (every figure and half its other words, in any of their forms: `drops` and `dropped` match), or states without a citation; a value the page's title or subtitle gives is its subject and passes | state the value in a cited sentence, written from what the code does, never pasted to match |
| `footnote` | a footnote defined and never cited, or cited and never defined | cite it or delete it; define it, linking the code |
| `dead-link` | a link, in the prose or a heading, to a page or file that is not in the project (one reached through a link out of the project is not), or that git ignores, so no one else has it, that climbs out of the project, or to a heading the page does not have, on another page (`page.md#setup`) or its own (`#setup`) | link a page and heading that exist |
| `image` | an image with no alt text, or whose file is not there | say what it shows in its `[ ]`; add the file or correct its path |
| `table` | a header and dashed line of different widths, a row of another width, or no dashed line under the header | give every row and the dashed line one cell for each column |
| `front-matter` | front matter that does not parse, a `---` or `+++` block never closed, or an infobox of another shape | write YAML between `---` lines, quoting any value holding `: ` or ` #` |
| `unclosed` | a code fence or a `<!--` comment never closed, which turns the rest of the page into code or hides it | close it with a fence line as long as the one that opened it, or with `-->` |
| `pdf` | a linked PDF over 20 MB | make it smaller, or split it |
| `size` | a page over 5 MB, of which only the first 5 MB is checked | split it into smaller pages |

## Hints

A hint is a page that reads worse than it could: a judgment, taken where it makes the page better.

| Kind | Finds | Fix |
|---|---|---|
| `heading` | a heading that names the reader's question (it opens with How, What, Where, Why, When, Which, Who or Whether, or ends with ?), rates its contents (Matter, Important, Interesting, Note, Overview, Misc, Detail) or opens with This, That, These, Those, Our or Here; a subtitle opening with a question word | name the thing the section is about |
| `pointing` | "this", "these" or "our" before repository, repo, project, site, website, wiki, tool, package, codebase, app or application, in the subtitle, intent or a statement; a title, infobox group or label opening with This, That, These, Those, Our or Here | use the project's or the part's name |
| `vague-actor` | someone, somebody, anyone, anybody, nobody, everyone, everybody, no one, "the user", "we" | name the reader, the person, an agent or the part that acts |
| `empty-word` | selling, hedging, minimizing, framing, stock glue ("ultimately", "here's the thing"), open lists, "currently", "the one", "anything", and an infobox value of yes, configurable, varies or depends | say what it does, or give the figure or the condition |
| `plain-english` | old words (whilst, amongst, shall, thus, hence and the like) and non-words, each with the word to write | write the word it gives |
| `stale` | a page whose cited code changed after the page did: committed since, or changed and not committed while the page was not (when both are, the file changed later decides) | read the page against the code's changes and correct what they made untrue |
| `length` | a page over 500 words of prose (code, tables, headings and footnotes aside), or the length the project's `desk.yml` sets | cut what does not serve the intent, or split the page into a folder |
| `intro` | a table with no heading or sentence just before it, or a diagram with no sentence | say what it shows in a cited sentence, or let the heading above a table name it |
| `title` | a page with no title, so the nav shows its file name; or a title in the front matter and a `# ` heading opening the page, which the Docs view shows twice | give it a title; delete the `# ` heading |
| `duplicate-heading` | a heading on the page twice, whose anchor opens only the first | name each section apart |
| `duplicate-title` | two pages of one title in a folder | give each page a title of its own |
| `order-prefix` | an `NN-` prefix on some of a folder's pages but not others, or on some of its folders but not others (`README.md`, `index.md` and `assets/` aside) | number them all, or none |
| `home` | a folder's `README.md` or `index.md` that does not link every page and folder beside it | add a row or line for each |
| `depth` | a folder more than two below the docs folder | move its pages up a level |
| `html` | raw HTML, which the Docs view does not draw | write it in markdown |
| `disposable` | a page whose file name is `changelog`, `todo`, `todos`, `handoff`, `handoffs`, `scratch`, `scratchpad` or `release-notes`, or that is mostly unticked `- [ ]` tasks | move it out of the docs folder, or, for a plan or notes, into a folder `desk.yml` lists as `unchecked` |

