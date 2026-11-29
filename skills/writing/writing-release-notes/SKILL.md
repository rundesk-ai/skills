---
name: writing-release-notes
description: Use when writing customer release notes, a changelog, a what's-new post or in-app update notes for a release, including turning commits, merged pull requests, generated notes or the changes between two tags or branches into notes customers read, cutting long notes down to the highlights, or reviewing notes before they ship. It supplies a workflow that investigates what actually changed for customers, leaves out work that never shipped or that customers never had, ranks by impact, and writes short or full notes in tight, concrete prose. Do not use for tagging or publishing the release, or for a pull-request description.
---

# Writing release notes

Customers read release notes to answer one question: what is different for me? Notes built from
commit messages answer another, what did the team do, so they list refactors, celebrate fixes for
bugs no customer ever had, describe a feature that is still switched off, and bury the change that
matters under twenty that do not. Write only what a customer will see, feel or have to act on, and
leave the rest out.

## 1. Settle the release

1. **Fix the two ends.** The baseline is what customers have now: the last published release tag,
   or the commit deployed to production. The target is exactly what ships: the release tag, or the
   commit about to be tagged or deployed. Resolve both to commits. Not the branch point, not "the
   last few weeks": notes against the wrong range describe a release nobody gets. When either end
   is uncertain, ask.
2. **Name the reader and what they know.** A photographer in the app knows the screens, not the
   code; a developer calling the API knows its endpoints and flags, which are then their words.
3. **Settle the length and the destination.** A **short list** is the highlights; a **full list**
   is everything customers will notice. The destination (a release page, a changelog file, an
   in-app panel, an email, a store listing with a character limit) sets the format.
4. **Read the last few published notes** and any template. Keep their sections and format. Where
   they ran long, that is the habit to fix, not the voice to copy.

## 2. Find what actually changed

Commits and pull-request titles record what people intended along the way. The diff between
baseline and target is what customers get. Build the list from the diff, and use commits only to
explain it.

```sh
git log --oneline <baseline>..<target>          # the leads, with their stated intent
git diff --stat <baseline> <target>             # the net change, file by file
git diff <baseline> <target> -- <path>          # what one lead actually changed
git show <baseline>:<path>                      # the code customers have today
```

For each change, write one inventory line: what a customer did or saw before, what they do or see
now, where (the screen, command, setting or endpoint), and the evidence (files, pull request).
A diff that does not show the behavior means reading the code around it at both ends.

When you can hand work to a separate agent, give it this step: the two refs, the reader, and a
request for every net change with its evidence, sorted into what customers would notice, internal
work with an effect they would feel, and internal work. A large release's diff fills your context
before you write a line, and an investigator reading the code, not the commits' story, reports what
the code does. Without one, do it yourself, one area of the codebase at a time.

## 3. Keep only what customers will notice

Ask of every inventory line: would a customer see it, feel it, or need to act on it? These fail:

- **Not released.** Code behind a flag that is off by default, a screen nothing links to, work
  merged after the target or sitting on another branch. Check the flag's default and the wiring at
  the target: a merged pull request is not a shipped feature, and announcing it sends customers
  looking for something they cannot find. "Coming soon" stays out unless the owner asks for it.
- **Build churn.** A thing added and then reverted inside the range never reached anyone; a thing
  added and then changed is described as it is at the target. A fix for a bug introduced after the
  baseline is no fix to customers, who never had the bug: check whether the broken code exists at
  the baseline (`git show <baseline>:<path>`, `git log -S '<code>'`), and when it does not, the fix
  is part of the feature: it gets no line of its own and no clause in the feature's line, because
  "and names with commas now export correctly" tells customers about a bug they never met.
- **Internal work with no effect a customer would notice:** refactors, tests, build and CI,
  developer tooling, dependency bumps that change no behavior, contributor docs.

Internal work with an effect gets the effect, not the work: "Libraries of 50,000 photos open in two
seconds instead of nine", not "cached thumbnail metadata". Use a number only when a
measurement exists (a benchmark in the repository, a pull request, a CI report). The customer line
carries the result and who it applies to ("on libraries of 50,000 photos"); how it was measured
(median, run count, staging, the test machine, "in our testing") and its source go to the
requester, because a customer reading "median of 20 loads on an M1 laptop" asks what that is. Without a measurement, state the effect plainly, and only when
the code shows it. Never invent a figure. Work worth showing that has no single effect gets at most one line naming its areas: "We
rebuilt how sync and import run, so both are faster to improve and harder to break." Never write
"bug fixes and performance improvements": it tells customers nothing, and hides whether the bug
they reported was fixed.

**Whatever the length, keep everything customers must act on:** a removed feature or endpoint, a
breaking change, a migration, a reset setting, a security fix worth updating for. Leaving one out
costs them more than any wordy line.

## 4. Rank by impact

Impact is how many customers a change touches times how much it changes their work: a capability
they asked for, a pain removed (a crash, lost data, a wait), an action they must take. Pick the one
to three changes that carry the release. When several features add up to one new thing customers
can do, that thing is the headline, and the features are its supporting lines, not seven bullets
of equal weight.

## 5. Write the notes

A **short list** is the top three to five changes, each a bold name and one or two sentences, plus
anything customers must act on. Then stop.

A **full list** puts the headline changes first, then every smaller change in one line each:

```markdown
## What's new
- **<What they can now do>.** <Why it matters to them, then where to start, in one or two sentences.>

## Improvements
- <One line each.>

## Fixes
- <What no longer goes wrong, one line each.>

## Action needed
- <What changed that they must act on, and what to do.>
```

Use the project's own section names when it has them, and omit an empty section.

- **Every line stands alone.** A customer often reads one bullet, or only its bold words, with
  nothing above it, so each line names what it is about. No "it", "this", "they" or "them" unless
  the noun it stands for is in that same line, and no line that carries on from the one before
  ("Comment on them, too"). "**Read it as printed pages, then export it.**" names nothing; "**See
  your book as printed pages, and export a PDF.**" says what shipped. The bold name uses the
  customer's word for the thing, so a reader who reads only the bold words knows what changed.
- **The customer is the actor.** "You can now share an album with a link from the album's Share
  menu", not "Added album link-sharing functionality".
- **Lead with the payoff, then the least how:** the one button or command that gets them started.
  A headline that walks through every control, shortcut and option is a manual; it belongs in the
  docs, linked. Cut to what makes them want to try it and where to start.
- **A fix names the symptom they saw,** now gone, even when the fix looks self-explanatory.
  "Dates display correctly" tells a customer nothing; "Photos imported from a phone keep the date
  they were taken, instead of the day you imported them" tells them it was their bug.
- **Excitement comes from the concrete payoff,** never from adjectives ("powerful", "seamless",
  "exciting new"), exclamation marks or puns.
- **Customers' words, not the code's:** the label on the screen, not the component; no ticket
  numbers, branch names, class names or codenames, unless the readers are developers and it is
  their API.
- **One change per line, one term per thing,** and vary the sentence shapes: join cause and effect
  with "so" or "because" instead of stacking "Added X. Added Y."

## 6. Check before handing over

Customers scan release notes; few read them through. Three reads decide whether the notes work:

- **The scan.** Read only the bold names and the first few words of each line. A customer who
  stops there knows what changed for them and which change matters most. Rewrite any line whose
  opening is a label, a category or a preamble.
- **The cover-up read.** Cover everything but one line, and read each bold name and each line that
  way, one at a time. A line whose "it", "this", "they" or "them" has no noun in that line, or
  that only makes sense after the line above, fails: name the thing.
- **The "huh?" read.** Read every line as a customer who never saw the code or the tracker. Each
  one says what is different for them in words they use, and why they would care. A line that
  makes them ask "what is that?" (an internal name, a fix to a thing they never saw, a mechanism
  instead of an effect) is rewritten as its effect or cut.

Then confirm:

- Every line traces to a change in the baseline-to-target diff that customers can reach at the
  target.
- Nothing unreleased, no fix for a bug customers never had, nothing described in a state it no
  longer has.
- Every required action is present and easy to find.
- On a short list, could a customer miss any item if it were cut? Cut the ones they would not.
  On a full list, does each headline earn its sentences?
- Every number has a source you can name, and its line gives the result, not how it was measured.
- Nothing private: no customer names, internal URLs or hostnames, and no security detail beyond
  what customers need to act.

Then tell the requester, in a few lines, what you left out and why, and any gap you marked (such as
"[open time before and after?]"), so they can overrule you.

Read [Examples](references/examples.md) before writing or reviewing notes: it takes one commit range
through the inventory to a short and a full list, shows the bad notes the commit log produces with
each fault named, and cuts a headline that became a manual. Read [Sources](references/sources.md) when auditing or changing a rule here.
