# Page example

Read this before writing your first page. It holds one page written well, the same content written
badly, and why the difference matters. **The contrast teaches more than either version alone**, and more
than the rules do: rules say what to avoid; only an example shows what good looks like.

The subject is a session in a web application, chosen because every reader has one. The page sits at
`docs/02-accounts/sessions.md`, so the code is two folders up. Your subject will be something else, and
nothing about the shape changes.

## Written well

```markdown
---
title: Sessions
subtitle: expiry, size limit and signing out of one device
intent: |
  Sessions exist so that a person signs in once and stays signed in while they work, and so that a
  stolen session stops being useful soon after.
infobox:
  - group: Identity
    rows:
      - { label: Cookie, value: session_id }
      - { label: Setting, value: session.timeout }
  - group: Limits
    rows:
      - { label: Expiry, value: 30 minutes, note: after the last request }
      - { label: Size limit, value: 4 kB }
  - group: Rules
    rows:
      - { label: Overflow, value: "refused, never truncated" }
      - { label: Signing out, value: this device only }
---

A **session** is how the app remembers who you are between requests, so you sign in once and stay
signed in while you work; it is carried in the `session_id` cookie.[^cookie] Sessions live in
[Storage](storage.md), which describes eviction and replication; this page covers what a session does.

## Expiry

A session ends thirty minutes after its last request, set by `session.timeout`.[^expiry] Each session
carries its own clock, so a hundred people who sign in together do not all expire together.[^expiry]

A session that expires while you are typing **does not lose your work**: the [draft](drafts.md) is held
for a day and
comes back when you sign in again.[^draft] Expiry exists to make a stolen session useless, not to punish
a person who went to lunch.[^expiry]

## Size

A session holds at most 4 kB.[^size] Past that the write is refused, never truncated: the request fails
with `Session full` rather than silently dropping what did not fit.[^size]

## Signing out

Signing out ends the session on this device only, so **a second device stays signed in**.[^signout]

[^cookie]: [`SESSION_COOKIE`](../../src/session/mod.rs) names the cookie `session_id`, which every
    request carries so the app knows the account without a new sign-in.
[^expiry]: [`expire_idle()`](../../src/session/store.rs) ends each session idle for `session.timeout`,
    30 minutes by default, timed from its own last request; its comment gives the reason, a stolen
    session going stale.
[^draft]: [`hold_draft()`](../../src/drafts.rs) stores an expired session's draft for 24 hours.
[^size]: [`Session::write()`](../../src/session/mod.rs) refuses a value over `MAX_BYTES` (4096) with
    `Session full`.
[^signout]: [`sign_out()`](../../src/session/routes.rs) deletes only the session the request carries.
```

## Written badly

```markdown
# Sessions

Sessions are an important part of the authentication subsystem in this project and have a number of
interesting properties worth understanding.

## Overview

Sessions are a core concept. The `SessionStore` class handles them.

## How do sessions expire?

Sessions have a timeout, configurable per deployment, defaulting to a reasonable value. When it elapses
the session is invalidated and the user must re-authenticate. Draft persistence may vary depending on
configuration.[^1]

## Storage and limits

Session data is stored in a backing store with a size cap. Writes exceeding the cap are handled
according to the configured overflow policy. Compression is not currently enabled.

[^1]: src/session/store.rs#L42
```

Everything in the bad version is true. That is what makes it worth studying: **it fails without lying**.
Correct, flat, and unread.

## Differences

**The lead says what the thing is and why it exists**, naming the subject in bold: "A **session** is how
the app remembers who you are between requests, so you sign in once and stay signed in." The page reads
as an encyclopedia article about one subject, not a README about a subsystem. The bad version opens with "an important part of the subsystem", which tells a reader nothing they can
use, and points at "this project" instead of naming the project.

**Terms with their own page are linked.** Storage and drafts each have a page, and the good version
links both where they first appear, so a reader moves sideways as in a wiki instead of hunting.

**The lead says what the page is not about.** One sentence sends a reader looking for eviction to
Storage, and stops this page growing into that one.

**Headings name their contents.** Expiry, Size, Signing out: a scanning reader knows from the word
whether to stop. "Overview" rates the section instead of naming it, "How do sessions expire?" is the
writer's question rather than its answer, and "Storage and limits" is two subjects. The question belongs
to the section's first sentence, which answers it: "A session ends thirty minutes after its last
request."

**The numbers are there.** Thirty minutes, 4 kB, a day. "A reasonable value" and "a size cap" send the
reader to the code to find out, which is what the page exists to spare them.

**It says the consequence, never the mechanism.** "Does not lose your work" is what a person needs.
"Draft persistence may vary depending on configuration" describes machinery, hedges, and leaves the
reader arithmetic they have no numbers for.

**The surprise gets one clause of reason.** "Expiry exists to make a stolen session useless, not to
punish a person who went to lunch." A rule that looks wrong gets reported as a bug; the clause ends the
question.

**It names who acts.** "You", the app, the request. "The user must re-authenticate" is a vague actor in
the passive voice.

**The sections build, and the rhythm marks the facts.** Expiry, Size, Signing out: what a session does
while you work, where it stops, how it ends, each section holding only its own aspect. A sentence about
expiry runs as long as its rule needs; the fact a reader must not miss, that a second device stays
signed in, stands alone in a short section. The bad version's paragraphs are one even length, so nothing
in them asks to be read twice.

**A name only the code knows stays in the footnotes.** `SessionStore` means nothing to a product lead
or a customer. The names a person types (`session_id`, `session.timeout`) are in the prose and the infobox.

**Absence stays out.** "Compression is not currently enabled" documents something sessions do not do,
and "currently" dates the sentence. A reader who finds no mention of compression has learned what they
needed.

**Every sentence that states something cites the code.** The good version's footnotes sit on each
sentence, and three sentences about expiry reuse one footnote because they rest on one function. The bad
version's single footnote sits at the end of a paragraph, so the paragraph's other sentences borrow it:
the timeout, the re-authentication and the drafts all look checked, and only one was. Its other two
sections cite nothing at all.

**The citations can be followed and checked.** Each footnote links the file relative to the page, names
the function in the link text, and says what the code does that proves the sentence. `#L42` is wrong
after the next edit, and a bare path says nothing about what it proves. Even the reason behind expiry is
cited, to the comment that gives it, because a reason the writer supplied is an invention.

**The title is not repeated.** The good version's title is in the front matter, so its body has no `# `
heading; the bad version has no front matter, so `# Sessions` is right there, and nothing else is.

## The section's home page

The page is listed in `docs/02-accounts/README.md`, which introduces the section and gives each page one
row, so every page is reachable and a missing one shows as a missing row:

```markdown
---
title: Accounts
subtitle: sign-in, sessions, drafts and the account page
---

An **account** is one person's identity in the app: their sign-in, their open sessions and the drafts
they have not sent.[^account] Each page covers one part of it.

| Page | Covers |
|---|---|
| [Sign-in](sign-in.md) | passwords, single sign-on and the lockout after failed attempts[^signin] |
| [Sessions](sessions.md) | expiry, the size limit and signing out of one device[^expiry] |
| [Drafts](drafts.md) | what is saved while you type, and for how long[^draft] |

[^account]: [`Account`](../../src/accounts/mod.rs) holds the sign-in, the sessions and the drafts.
[^signin]: [`sign_in()`](../../src/accounts/sign_in.rs) checks a password or a single sign-on token.
[^expiry]: [`expire_idle()`](../../src/session/store.rs) ends each idle session.
[^draft]: [`hold_draft()`](../../src/drafts.rs) saves a draft as it is typed.
```

Each row links its page and says in one line what the page covers, in the words of that page's subtitle,
and cites the code like any table row.

## The infobox, written badly

```yaml
infobox:
  - group: Info
    rows:
      - { label: What it is, value: Sessions remember who you are between requests. }
      - { label: Timeout, value: configurable }
      - { label: Expires, value: yes }
      - { label: Class, value: SessionStore }
      - { label: Compression, value: not currently enabled }
```

- **"Info" names no group**: every row is information. Identity, Limits and Rules say what each holds.
- **"What it is" is a question with a sentence for an answer**, which is the lead's job.
- **"Configurable" and "yes" give a reader nothing to check**, and the docs check flags a value that is
  only yes, configurable, varies or depends. The good version gives 30 minutes.
- **"Expires" is a verb.** A label is a noun naming a property, so the pair reads as a statement:
  Expiry · 30 minutes.
- **"Class" is a name only the code knows**; Identity holds the names a person uses.
- **Compression is absent**, and a row for it is a gap list in the most visible place on the page.

## Self-edit

Before calling a page done, read it once for each of these. They are quick and they are not optional.

1. **Find every sentence and table row with no footnote.** Each either links another page, states
   nothing checkable (and is cut), or needs its citation. When the code cannot be found, the sentence
   goes; a requirement not built goes to wherever the project tracks its work.
2. **Cut every sentence that does not serve the intent.** Not shorten: cut. If that empties a section,
   the section was the problem.
3. **Find every hedge and either get the number or leave the claim out.** "Reasonable", "may vary",
   "generally", "a number of": each is a fact you did not chase.
4. **Read only the first sentence of each section.** A reader who stopped there is still right.
5. **Check every claim against the code again**, not against the draft. A page derived from another page
   inherits its errors.
6. **Read the headings alone, in order.** They are the outline Rundesk shows beside the page, and many
   readers read nothing else.
7. **Read the infobox alone.** Each row reads as a statement a reader could check, and each is already
   said in the text.
8. **Follow every footnote.** Each link opens the file it names, from where the page sits, and the
   function it names does what the sentence says.
9. **Read the raw file once**, as an editor and an agent see it: the front matter parses, the footnotes
   sit at the foot, and nothing depends on a viewer to make sense.
10. **Read the page once as each reader.** Whoever decides what the thing is for reads the intent and the
   lead and knows it; a teammate reads the headings and the infobox and knows its rules and limits; an agent
   follows any figure to its code.
11. **Shuffle and delete the sections.** Read the headings in another order: if the page reads as well,
    order it as a reader meets the subject. Delete each section in thought: one the intent does not miss
    is cut, and a fact sitting in another aspect's section moves to its own.
12. **Read the subjects.** Most sentences open on a person or a concrete thing (you, the app, the
    request, a session). Rewrite each where an abstraction acts, and each where the page changes what it
    calls its reader.

**A page that never surprised its writer was not read carefully enough.** Writing a page from the code
routinely turns up assumptions that are not true. If yours turned up none, you summarized another
document instead of reading what runs.
