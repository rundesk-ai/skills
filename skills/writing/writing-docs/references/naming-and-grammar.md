# Naming and grammar

Read this before naming a page, a folder, a heading or a label, before describing a name the software
already has, and before the final pass over any page. It holds the method, the rules for each kind of
name, how to write about the names the software owns, and the grammar and words every page is held to.
The docs check flags much of what is refused here; the rest a reviewer catches.

## Method

**Every name you choose is a noun phrase for the thing a reader wants.** The failure is always the same:
the writer names their question instead of its answer. Find the section by its question; name it by the
answer.

| The question | Never call it | Call it |
|---|---|---|
| How long does it last? | "When does a session end?" | **Expiry** |
| Where does it live? | "Where it is stored" | **Storage** |
| What does it accept? | "What it takes as input" | **Input**, **Formats** |
| Why is it like this? | "Why it works this way" | **Reasoning**, or the reason itself |
| Is it any good? | "Fast enough to matter" | the subject: **Speed** |

**When no good name exists, the section is wrong, not the name**: it is two sections, or one that has not
decided what it is about.

## Kinds of name

A page carries names **you choose** and names **the software owns**. They follow opposite rules, and most
naming mistakes are one kind treated as the other.

| | Names you choose | Names the software owns |
|---|---|---|
| Examples | page titles, folder names, headings, infobox groups and labels, table columns, captions | commands, options, fields, setting keys, endpoints, error codes, file names, button labels |
| Rule | a noun phrase a reader would say, in plain words | exactly as the software spells it, every time |
| When the name is poor | rename it | document it as it is, and report it as a finding |

**A page is not a rename.** When a setting is called `retry_mode_flag`, the page says `retry_mode_flag`,
however much clearer "retry limit" would be. A reader who searches the code, the help or the error log
for your better word finds nothing. Say what the value means beside the name.

## Tests for a name

A name you choose is:

- **Recognizable**: a reader who knows the subject, without being expert in it, knows what this is.
- **Natural**: what they would say aloud, and what another page would link to it as.
- **Precise**: this subject, not a neighbor. "Limits" is a size on a page about uploads and a rate on one
  about the API; the page supplies the subject.
- **Concise**: no longer than it takes to identify the thing. A nested page names only what sets it apart
  within its folder: under Payments, **Refunds**, not "Payment refunds", because the breadcrumbs and the
  nav already show the parent.
- **Consistent**: the same kind of thing named the same way on every page. If one page says **Storage**,
  no page says "Where data is kept".

## Names you choose

### Page titles

The thing the page is about, as a reader would say it: **Refunds**, **Session expiry**, **Nightly run**.

- **A noun phrase**, never a task ("Managing refunds") or a question ("How refunds work").
- **No leading article.** **Site**, not "The site", unless the article is part of the thing's name.
- **Singular for one thing, plural for a set**: **Session expiry**, **Refunds**.
- **A page about a named thing a person types is titled with that name**, exactly: the page for the
  `notes export` command is titled `notes export`, not "Exporting notes".
- **A section's `README.md` is titled with the section's subject**: **Payments**, never "README",
  "Index" or "Introduction".
- **Never opens with This, That, These, Those, Our or Here**: "This site" names nothing outside the page
  it sits on.

### Folder and file names

- **Lowercase words joined by dashes**, as the label should read: `payment-providers` shows as "payment
  providers". A folder's name is its label in the nav and the breadcrumbs.
- **A file name is the title's words**, lowercase and dashed: `session-expiry.md` for **Session expiry**.
  A reader and an agent find the file from the title, and the address reads on GitHub.
- **An `NN-` prefix only where order matters to a reader.** Renumbering renames, and every link to the
  file breaks.

### Subtitles

A short description under the title, naming the specific things the page covers, so a reader choosing
between pages in search can tell them apart: **expiry, size limit and signing out of one device**.

- **Things, not a clause about them.** "how a session ends" is the writer's question; name the answer.
- **Never opens with How, What, Where, Why, When, Which, Who or Whether**; the docs check flags it.
- **No vague word stands in for a thing**: not "and other details", "something" or "here".
- **No slogan or contrast.** "labels, not questions" rates the page instead of describing it.
- **Lower case, no full stop.** On a reference page, the software's own help line, exactly.

### Headings

A label on a drawer: **Expiry**, **Size**, **Signing out**. A reader scans headings for the heading that
holds their answer, and Rundesk lists every `##` and `###` in the outline beside the page.

- **A noun phrase in sentence case**, no full stop: **Reading order**, not "Reading Order."
- **Never a question.** A heading opening with How, What, Where, Why, When, Which, Who or Whether is the
  writer wondering what belongs in the section. The question belongs to the section's first sentence,
  which answers it.
- **Never a rating.** Overview, Important, Interesting, Note, Details, Misc and "Why it matters" rate the
  contents instead of naming them.
- **Never a pointer.** A heading opening with This, That, These, Those, Our or Here points at the page:
  **Setup**, not "Our setup"; **Options**, not "These options".
- **One subject.** A heading joined with "and" is two sections.
- **Never the page's title again.** A heading that repeats the title names nothing new: cut it.
- **No numbers or counts** ("Three limits"). The count changes; the subject does not.
- **A gerund is a noun and is fine** (**Caching**, **Signing out**). A gerund phrase is the question in
  disguise: "Getting started" wants to be **Setup**.
- **On a reference page, name the part of the contract**: **Usage**, **Options**, **Errors**, **Exit
  codes**. A reader scans for those words.
- **Unique on the page.** Two headings with one name are one subject split, or two subjects sharing a
  name, and a `#` link to the name reaches only the first.

### Infobox labels and table columns

A noun phrase naming a property; the value or the cell gives it.

| Instead of | Write |
|---|---|
| A column headed "Is it retried?" | **Retried** |
| A label "Why it was archived" | **Reason** |
| A label "Expires" with the value "yes" | **Expiry** · 30 minutes |
| A label carrying its own explanation | The noun, with the explanation in a `note` or the cell |
| A label "This site", with the site's address as its value | **Domain** |

Put a unit in the label only when every value shares it: **Timeout (seconds)**. Otherwise the unit goes
with each value.

### States

Adjectives or past participles, never verbs: **Draft**, **Approved**, **Archived**, not "Approve" or
"Currently active".

## Names the software owns

### Code formatting

In prose and tables, a name the software owns is inline code (`retry_limit`, `--port`,
`POST /invoices`), so a reader can tell a name from an ordinary word, and copy it. Its case and
punctuation hold even at the start of a sentence; better, rewrite the sentence so it does not start with one.
Infobox values are drawn as plain text, so write them there exactly as typed and without backticks.

Text the software shows a person is formatted the same way, word for word: a label, a button, a message.
Words the docs check flags in prose are left alone inside code, where the interface uses them.

Code longer than one line (two commands, a command and its output, a settings file, a request) is a
fenced code block naming its language, never a run of inline code one line at a time.

### Terms

Before drafting, list the terms the page will use and where the software defines each. Then hold the list
for the whole page:

```text
Term        Defined in                     Never write instead
attempts    retry(fn, attempts=...)        tries, retries, the count
backoff     retry(fn, backoff=...)         delay, wait, sleep interval
archived    the invoice status value       closed, inactive, removed
```

A synonym reads as a distinction. The reader who meets "tries" beside `attempts` goes looking for the
difference, and there is none. Define a term once, where it first appears, and never redefine it.

### Verbs

| Meaning | Use | Do not mix in |
|---|---|---|
| An error leaves the thing | raises, or refuses | throws, emits, errors out |
| An error passes through unhandled | propagates | bubbles up, escapes |
| The thing is run | runs, or calls | invokes, triggers, fires, executes |
| A value comes back | returns | gives back, yields, produces |
| Something is stored | writes, or records | saves, persists, puts, dumps |

Choose the verb the software's own messages use, and hold it.

### Field descriptions

What value it holds, its unit or format, its limits, its default, and what absent means.

```text
Bad:  `timeout` — The timeout.
Good: `timeout_seconds` — how long a request waits for a reply, in seconds, from 1 to 300; defaults to
      30. Absent means the default, not "wait forever".
```

Say only what the code establishes. Leave out a limit the code does not enforce rather than guessing one.

### Messages and codes

An error message, an exit code, an error code and a log line are quoted word for word, as code. A reader
searches the page for the message they were shown, and a paraphrase is a miss.

### Poor names

The page documents the name that exists. A writer who sees a poor one reports it as a finding, because a
name that misleads the writer misleads every reader.

| Sign | Example | What it costs |
|---|---|---|
| The type in the name | `name_str`, `count_int` | the type is in the schema, and it changes |
| A negative boolean | `is_not_active`, `disable_email` | a double negative at every use |
| A number with no unit | `timeout`, `size`, `price` | the unit is guessed, most expensively for money |
| A generic noun | `data`, `info`, `details`, `meta` | what it holds was never decided |
| A numbered suffix | `notes2`, `extra_field` | a second meaning left unnamed |
| An abbreviation outside the domain | `qty_rcv`, `dt_crt` | comprehension paid on every read |
| A plural holding one value | `invoice_ids` holding one id | promises a collection |
| A verb for a state | a status of `archive` | a state is a past participle: `archived` |
| Mixed conventions | `createdAt` beside `updated_at` | two parsers for one surface |

## Grammar

A page is read instead of the code, so a sentence that can be read two ways is a fact that can be read
two ways.

### Sentences

- **Name the actor.** "The server refuses the request", not "the request is refused". The actor is the
  fact the reader came for. Passive voice is right only when the actor does not matter.
- **Name a real actor.** You, the account owner, an admin, an agent, the nightly job, the server. Nobody,
  somebody, someone, anyone, anybody, everyone, everybody, no one, "we" and a bare "the user" hide who
  acts; the docs check flags them.
- **Give software a software verb.** The server stores, sends, counts, matches, totals, applies a rule
  and refuses; a person, a team or the business learns, knows, decides and judges. "Routing applies the
  rule ops set", not "routing decides", because the second hides who set the rule and owns the outcome.
- **Present tense for what exists.** No "will", "currently", "at the moment", "for now" or "new" in a
  claim about behavior; a plan is tracked work, not a sentence.
- **The fact first.** Lead with the result, then the condition: "A draft is refused when its title is
  empty", not "When its title is empty, a draft is refused."
- **One idea per sentence.** A sentence that needs reading twice is two sentences.
- **Subject and verb agree**, across whatever sits between them: "a list of pages is", "neither option
  is".
- **A pronoun points at one thing.** When "it" or "this" could mean either of two nouns, name the noun.
- **Name the project; never point at it.** "This repository", "this project", "our site", "this tool",
  "this package", "this codebase" and "this wiki" mean nothing to a reader who arrived from a search or a
  link. Name the part that acts, such as the results page or the server, and the project by name only
  where no nearer part acts. The docs check flags them outside code.
- **State the rule, not who asked for it.** "The owner said" or "the lead, 2026-09-14" turns a rule into
  a quote, dates the page and argues. Where a requirement came from belongs with the work, in its ticket
  or the commit. The docs check flags a rule attributed to "the owner".
- **No fragments in prose.** A fragment is right in a table cell, an infobox value or a caption, and wrong
  in a paragraph.
- **Parallel lists.** Every item in a list starts with the same part of speech and has the same shape.

### Numbers and units

- **Figures for every value a reader compares, types or checks**: port 8787, exit code 2, 500 words.
- **Words for a round, approximate quantity in a sentence**: about thirty seconds. Hold one choice for one
  quantity across the page.
- **A space between a number and its unit**, and the unit a reader would use: 4 kB, 30 minutes.
- **Ranges say both ends**: 1 to 8, not "up to 8" when the floor matters.
- **A figure carries a footnote** to the code that sets it. The docs check flags a sentence stating a
  number or limit that cites nothing.

### Punctuation

- **No exclamation marks.** A page describes; it does not cheer.
- **Code formatting or quotation marks, never both.** Code formatting for what the software owns;
  quotation marks for a word used as a word.
- **A dash sets off an aside.** If the sentence works without the aside, cut the aside. At most one pair a
  paragraph.
- **A colon promises what follows.** What comes after it completes what came before.
- **The serial comma is a house choice.** Pick one for the docs and hold it.
- **No terminal punctuation** on titles, headings, labels, columns or a caption that is a phrase.

### Capitalization

- **Sentence case** for titles, headings, labels, groups and columns.
- **A name has its own case**: a product name as its makers write it, a name the software owns exactly
  as spelled.

### Spelling

Docs written in another language follow that language's own conventions; the lists below are for docs in
English.

**Spelling follows the project's published copy**, its website, README or store listing, and American
English when it has none. One spelling reads as one voice, and a reader who meets two wonders whether two
writers disagree. **In words a person says out loud**: the docs check flags each of these with the word to
write.

- **Old and legal register**, which reads as ceremony: whilst (while), amongst (among), betwixt, whence,
  thence, hitherto, heretofore, henceforth, forthwith, hereby, herein, hereto, thereof, thereto, thereby,
  therein, whereof, wherein, whereupon, wherewith, aforementioned, aforesaid, insofar (as far as),
  notwithstanding (even so), lest (in case), unto, ere, oft, nigh, albeit (though), sundry (several),
  hath, doth, thee, thou, thy, thine, shall (will or must), ought (should), thus, hence and ergo (so).
- **Not a word**: fellen (write fell or fallen).

A name the software owns is written the way the software spells it, and code is never checked.

### Words that say nothing

Each of these survives a first draft and carries no fact. The docs check flags every one marked; the rest
a reviewer catches.

| Pattern | Examples | Instead |
|---|---|---|
| Marketing (flagged) | powerful, seamless, robust, cutting-edge, best-in-class | say what it does |
| Minimizers (flagged) | simply, easily, obviously, of course, clearly | delete the word |
| Hedges (flagged) | appears to, seems to, typically, usually, generally, probably, likely, in some cases, tends to | say what happens, or leave the claim out until you know |
| Frames (flagged) | note that, it is worth noting, please be aware, in order to | state the fact, drop the frame |
| Open lists (flagged) | etc., and so on, and/or, various | the whole list, or the single thing |
| Dating words (flagged) | currently, at the moment, for now | say what it does; a plan is tracked work |
| Pointing words (flagged) | the one, the ones, anything | name the thing |
| Empty amounts (flagged) | a number of, reasonable | the number, or the condition |
| Hidden actors (flagged) | kept, is kept, are kept | who stores it, or where it lives: the server writes it, `assets/` holds it |
| Stacked connectives | moreover, furthermore, additionally | say the relationship, or nothing |
| Contrast by denial | it is not just X, it is Y | say Y |
| Stock glue (flagged) | ultimately, at the end of the day, here's the thing, let that sink in, it's important to | say the relationship, or nothing |
| Trailing significance | ", highlighting the importance of", ", making it central to" | cut the clause, or state the consequence it stands for |
| Category nouns | the functionality, the mechanism, the process, the solution, the logic | name the thing: the `Export` button, the nightly run |
| Vague verbs | handle, manage, deal with, process, support, serves as where "is" would do | the verb that happens: refuses, writes, retries |
| Intentions for machines | the check wants, the server tries to, the service learns, knows, decides, judges, understands, thinks, owns or cares | what it does, and under what condition; the person or team that decides |
| Pointing elsewhere | see the documentation for details | link the exact page, or state the fact |
| Empty framing | "at its heart", "the other side of" | say what the thing is and what it does |

"May", "just", "some", "new" and "will" are not flagged, because each has a plain use too ("may" grants
permission; "just" means a moment ago). Read each one you wrote and cut it where it hedges.

## Last pass

After the content is right, read the page once for language alone:

1. **Read it aloud.** Rewrite each sentence no person would say.
2. **Check every name the software owns** against its source, character for character.
3. **Check the term list**: one word per concept, one verb per meaning.
4. **Search for the words that say nothing**, and remove each one you find.
5. **Read the title, subtitle, headings and labels alone.** Each is a noun phrase in sentence case with no
   punctuation, and none asks, rates or points.
