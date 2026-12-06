---
name: writing-release-notes
description: Use when writing or reviewing customer release notes, a changelog, a what's-new post or in-app update notes, including turning commits, pull requests or the changes between two tags into notes customers read, or cutting long notes down. It supplies a workflow that finds what actually changed for customers, leaves out what never shipped, ranks by impact, and writes short notes a customer scans in seconds. Do not use for tagging or publishing the release, or for a pull-request description.
---

# Writing release notes

Customers read release notes to answer one question: what is different for me? Notes built from
commit messages answer another, what did the team do, so they list refactors, announce features
that are still switched off, and bury the change that matters. Write only what a customer will
see, feel or have to act on, short enough to scan in seconds.

## 1. Settle the release

1. **Fix the two ends.** The baseline is what customers have now: the last published tag, or the
   commit in production. The target is exactly what ships. Resolve both to commits, and ask when
   either is uncertain.
2. **Name the reader and their words.** A photographer knows the screens, not the code. A developer
   calling the API knows its endpoints.
3. **Settle the length and the destination.** Short notes of about 150 words are the default. A
   full list is written only when asked for. The destination (a release page, a changelog file, an
   in-app panel, a store listing) sets the format.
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
- Work worth showing with no single effect gets at most one line naming its areas.
- Never write "bug fixes and performance improvements". It hides whether a customer's bug was
  fixed. A grouped line in step 5 is different: it names what it covers.

**Keep everything customers must act on, at any length:** a removed feature or endpoint, a breaking
change, a migration, a reset setting, a security fix worth updating for.

## 4. Rank by impact

- Impact is how many customers a change touches times how much it changes their work.
- Pick the two to four changes that carry the release. A big measured win can lead.
- When several features add up to one new thing customers can do, that thing is the headline.

## 5. Write the notes

**Short notes are the default: about 100 to 150 words.**

```markdown
## What's new
- **<What they can now do>.** <One sentence: why it matters, or the one control that starts it.>

## Improvements
- <One line each.>

## Fixes
- <What no longer goes wrong, one line each.>

## Action needed
- <What they must do, one line each.>
```

Use the project's own section names when it has them, and omit an empty section.

- **What's new holds the two to four headline changes,** each a bold name and one sentence.
- **One sentence per item.** No how-it-works. No menu path, shortcut, limit or size a customer does
  not need in order to act. The docs hold those.
- **Group small related changes into one line that names its areas:** "Smoother scrolling in the
  sidebar and Settings", or "Fixes for terminal links, updates and Windows". Ten lines of polish
  bury the headline.
- **A fix customers reported or would look for keeps its own line.**
- **Action needed is its own section,** never cut and never folded into another item.
- **Count the words** with `python3 <this skill's folder>/scripts/count_words.py <notes file>`. It
  leaves out headings and list and bold marks, and exits 1 over 150 words; a second argument sets
  another limit. Over the limit, cut or group. Only a required action may take the notes past it.
- **A full list,** when asked for, keeps the same headings and rules and adds the smaller changes
  customers will notice, one line each.

Every line:

- **Stands alone.** A customer often reads one bullet, or only its bold words. Use no "it", "this"
  or "they" unless the noun is in the same line. "**See your book as printed pages, and export a
  PDF.**", not "**Read it as printed pages, then export it.**"
- **Has the customer as the actor.** "You can now share an album with a link", not "Added album
  link-sharing functionality".
- **Leads with the payoff.** Name the one button or command that starts it, and nothing more.
- **Names the symptom, for a fix.** "Photos imported from a phone keep the date they were taken,
  instead of the day you imported them", not "Dates display correctly".
- **Uses the customer's words:** the label on the screen. No ticket numbers, branch names or
  codenames, unless the readers are developers and it is their API.
- **Carries no hype:** no "powerful", "seamless", exclamation marks or puns.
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
- Short notes are 150 words or fewer, and no item runs past one sentence.
- Every number has a source you can name.
- Nothing private: no customer names, internal URLs or hostnames, and no security detail beyond
  what customers need to act.

Then tell the requester, in a few lines, what you left out and why, and any gap you marked, so they
can overrule you.

Read [Examples](references/examples.md) before writing or reviewing notes. Read
[Sources](references/sources.md) when auditing or changing a rule here.
