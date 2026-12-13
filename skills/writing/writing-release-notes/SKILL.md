---
name: writing-release-notes
description: Use when writing or reviewing customer release notes, a changelog, a what's-new post or in-app update notes, including turning commits, pull requests or the changes between two tags into notes customers read, or cutting long notes down. It supplies a workflow that finds what actually changed for customers, leaves out what never shipped, ranks by impact, and writes a changelog of one plain line per change, or short notes when asked. Do not use for tagging or publishing the release, or for a pull-request description.
---

# Writing release notes

Customers read release notes to answer one question: what is different for me? Notes built from
commit messages answer another, what did the team do, so they list refactors, announce features
that are still switched off, and bury the change that matters. Write only what a customer will
see, feel or have to act on, one plain line per change, so the list itself shows customers the
product moving forward.

## 1. Settle the release

1. **Fix the two ends.** The baseline is what customers have now: the last published tag, or the
   commit in production. The target is exactly what ships. Resolve both to commits, and ask when
   either is uncertain.
2. **Name the reader and their words.** A photographer knows the screens, not the code. A developer
   calling the API knows its endpoints.
3. **Settle the format.** The changelog, one line for every change customers will notice, is the
   default. Write short notes of about 150 words only when the requester asks for them or the
   destination caps the length, such as a store listing.
4. **Read the last few published notes** and any template. Keep their sections. Where they ran
   long, that is the habit to fix.

## 2. Find what actually changed

Commits record what people intended. The diff between baseline and target is what customers get.
Build the list from the diff, and use commits only to explain it.

```sh
git log --oneline <baseline>..<target>          # the leads, with their stated intent
git diff --stat <baseline> <target>             # the net change, file by file
git diff <baseline> <target> -- <path>          # what one lead actually changed
git show <baseline>:<path>                      # the code customers have today
```

- Write one inventory line per change: what a customer did or saw before, what they do or see
  now, where, and the evidence.
- When the diff does not show the behavior, read the code around it at both ends.
- When you can hand work to a separate agent, give it this step: the two refs, the reader, and a
  request for every net change with its evidence. A large diff fills your context before you write
  a line.

## 3. Keep only what customers will notice

Ask of every inventory line: would a customer see it, feel it, or need to act on it? These fail:

- **Not released.** Code behind a flag that is off by default, a screen nothing links to, work
  merged after the target. Check the flag's default at the target. Announcing it sends customers
  looking for something they cannot find.
- **Added and reverted** inside the range. It never reached anyone.
- **A fix for a bug introduced after the baseline.** Customers never had the bug. Check whether the
  broken code exists at the baseline (`git show <baseline>:<path>`). When it does not, the fix gets
  no line and no clause in the feature's line.
- **Internal work with no effect:** refactors, tests, CI, tooling, dependency bumps, contributor
  docs.

Internal work with an effect gets the effect, not the work:

- "Libraries of 50,000 photos open in two seconds instead of nine", not "cached thumbnail
  metadata".
- Use a number only when a measurement exists. Never invent one.
- The customer line carries the result and who it applies to. How it was measured goes to the
  requester.
- Internal work with no single effect gets no changelog line. In short notes, work worth showing
  gets at most one line naming its areas.
- Never write "bug fixes and performance improvements". It hides whether a customer's bug was
  fixed. A grouped line in short notes is different: it names what it covers.

**Keep everything customers must act on, at any length:** a removed feature or endpoint, a breaking
change, a migration, a reset setting, a security fix worth updating for.

## 4. Rank by impact

- Impact is how many customers a change touches times how much it changes their work.
- Pick the two to four changes that carry the release. A big measured win can lead.
- When several features add up to one new thing customers can do, that thing is the headline.

## 5. Write the notes

**The changelog is the default: one line for every change customers will notice.**

```markdown
## What's new
- Added <what customers can now do>, <where they start it>. ([#41](<issue link>))

## Changes
- Improved <what works better>, <by how much, when measured>.
- Changed <what now works differently>, instead of <what it did before>.
- Removed <what is gone>.

## Fixes
- Fixed <what went wrong>, <when or where it happened>. ([#48](<issue link>))

## Action needed
- <What they must do>.
```

Use the project's own section names when it has them, and omit an empty section.

- **Open every line but Action needed with its verb in the past tense:** Added, Improved,
  Changed, Removed, Fixed. The verb tells a scanning customer what kind of change the line holds.
- **State a change as done only when the diff or a test shows it works.** Then write "Fixed",
  never "should fix", "may improve" or "attempts to": a hedge reads as doubt about the product,
  and confidence comes from a long run of specific lines, not from adjectives. A change you cannot
  confirm gets no line; name it to the requester.
- **One sentence per line, never grouped.** A customer looking for their bug searches for its own
  line.
- **Cite the issue the line closes** as a link at the end, or the pull request when no issue
  exists, even in a private repository: the citation shows the line traces to tracked work, and
  readers with access can follow it. Use the tracker's own address, such as github.com, never an
  internal hostname, and never quote an issue's text. Cite nothing you cannot find.
- **A change customers must act on goes under Action needed only,** with its citation, not also
  under Changes.
- **Order each section by impact.** The two to four changes that carry the release lead.

**Short notes, when asked for or capped, run about 100 to 150 words.**

```markdown
## What's new
- **<What they can now do>.** <One sentence: why it matters, or the one control that starts it.>

## Improvements
- <Improved …, one line each.>

## Fixes
- <Fixed …, one line each.>

## Action needed
- <What they must do, one line each.>
```

- **What's new holds the two to four headline changes,** each a bold name and one sentence.
- **One sentence per item.** No how-it-works. No menu path, shortcut, limit or size a customer does
  not need in order to act. The docs hold those.
- **Group small related changes into one line that names its areas:** "Improved scrolling in the
  sidebar and Settings", or "Fixed terminal links opening twice and updates stalling on Windows".
  Ten lines of polish bury the headline.
- **A fix customers reported or would look for keeps its own line.**
- **Leave out the issue links.** The changelog holds them.
- **Count the words** with `python3 <this skill's folder>/scripts/count_words.py <notes file>`. It
  leaves out headings and list and bold marks, and exits 1 over 150 words; a second argument sets
  another limit. Over the limit, cut or group. Only a required action may take the notes past it.

In both formats, **Action needed is its own section,** never cut and never folded into another
item. Every line:

- **Stands alone.** A customer often reads one bullet, or only its first words. Use no "it", "this"
  or "they" unless the noun is in the same line. "**See your book as printed pages, and export a
  PDF.**", not "**Read it as printed pages, then export it.**"
- **Leads with the payoff.** "Added a **Share link** to the album menu, so anyone you send the link
  to can see the album", not "Added album link-sharing functionality". Name the one button or
  command that starts it, and nothing more.
- **Names the symptom, for a fix,** never only the corrected behavior: "Fixed photos imported from
  a phone showing the import date instead of the date they were taken", not "Fixed dates
  displaying incorrectly". In the changelog, add the screen, action or setting that triggered it,
  because that is how customers recognize their bug.
- **Uses the customer's words:** the label on the screen. No branch names, codenames, file or
  function names; an issue number appears only as the cited link.
- **Carries no hype:** no "powerful", "seamless", "exciting", exclamation marks or puns.
- **Holds one change,** with one term per thing.

## 6. Check before handing over

Customers scan release notes. Read them three ways:

- **The scan.** Read only the bold names and the first words of each line. They say what changed
  and what matters most.
- **The cover-up read.** Cover everything but one line. A line that only makes sense after the one
  above fails: name the thing.
- **The "huh?" read.** Read as a customer who never saw the code. Rewrite or cut any line that makes
  them ask "what is that?"

Then confirm:

- Every line traces to a change customers can reach at the target.
- Nothing unreleased, no fix for a bug customers never had.
- Every required action is present and easy to find.
- Every changelog line but Action needed opens with its verb; every item runs one sentence.
- Every change stated as done is one the diff or a test shows working.
- Every cited issue or pull request exists and is the one the line describes.
- Short notes are 150 words or fewer.
- Every number has a source you can name.
- Nothing private: no customer names, internal URLs or hostnames, and no security detail beyond
  what customers need to act.

Then tell the requester, in a few lines, what you left out and why, and any gap you marked, so they
can overrule you.

Read [Examples](references/examples.md) before writing or reviewing notes. Read
[Sources](references/sources.md) when auditing or changing a rule here.
