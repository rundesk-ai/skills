---
name: writing-release-notes
description: Use when writing or reviewing customer release notes, a changelog, a what's-new post or in-app update notes, including turning commits, pull requests or the changes between two tags into notes customers read, or cutting long notes down. It supplies a workflow that finds what actually changed for customers, leaves out what never shipped, ranks by impact, and writes a changelog of one plain line per noticeable change, or short notes when asked. Do not use for tagging or publishing the release, or for a pull-request description.
---

# Writing release notes

Customers read release notes to answer one question: what is different for me? Notes built from
commit messages answer another, what did the team do, so they list refactors, announce features
that are still switched off, and bury the change that matters. Write only what a customer will
see, feel or have to act on, one plain line per change they would notice, so the list itself shows
customers the product moving forward.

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

Commits and pull requests record what people intended, and issues record what customers
reported. The diff between baseline and target is what customers get. Build the list from the
diff, and use commits, pull requests and issues to explain it.

```sh
git log --oneline <baseline>..<target>          # the leads, with their stated intent
git diff --stat <baseline> <target>             # the net change, file by file
git diff <baseline> <target> -- <path>          # what one lead actually changed
git show <baseline>:<path>                      # the code customers have today
```

- Write one inventory line per change: what a customer did or saw before, what they do or see
  now, where, and the evidence.
- When the diff does not show the behavior, read the code around it at both ends.
- **Read the pull request and issues behind each change.** Find them from the `(#41)`, `Merge
  pull request #41` and `closes #48` references in the log, and read each one's description and
  discussion, such as `gh pr view 41 --json body,comments,closingIssuesReferences` and
  `gh issue view 48 --json body,comments` on GitHub. The issues a pull request closes count too,
  even when no commit names them. They hold what the diff cannot show: the symptom customers
  reported, the condition that triggered it, which customers it affects, by role or plan, the
  reason for the work, and any measurement. Add those facts and the issue number to the change's
  inventory line, and leave out the reporter's name and company.
- **An issue can be closed by work that was later reverted or left behind a flag,** and a pull
  request records only what someone meant to do. Use them to describe a change the diff shows,
  never to add one it doesn't. When one claims a change the diff lacks, leave the claim out and
  name it to the requester.
- When the tracker cannot be reached, write from the diff and tell the requester which pull
  requests and issues went unread.
- When you can hand work to a separate agent, give it this step: the two refs, the reader, and a
  request for every net change with its evidence, including the pull requests and issues behind
  it. A large diff fills your context before you write a line.

## 3. Keep only what customers will notice

Ask of every inventory line: would a customer see it, feel it, or need to act on it? The customer
is one on the baseline: the notes describe the difference between the release they have and this
one. These fail:

- **Not released.** Code behind a flag that is off by default, a screen nothing links to, work
  merged after the target. Check the flag's default at the target. Announcing it sends customers
  looking for something they cannot find.
- **Added and reverted** inside the range. It never reached anyone.
- **A fix for a bug introduced after the baseline.** Customers never had the bug. Check whether the
  broken code exists at the baseline (`git show <baseline>:<path>`). When it does not, the fix gets
  no line and no clause in the feature's line.
- **A fix for a flaw only new code reaches.** The flaw's code exists at the baseline, but nothing
  there calls it the way the new code does. Search the baseline for callers of the fixed code. When
  none reaches the flaw, customers could not hit it, and the fix gets no line.
- **A part of a new feature, as a change.** A customer on the baseline never had the feature, so
  nothing in it changed for them. Every part of it belongs with that feature under What's new.
- **Internal work with no effect:** refactors, tests, CI, tooling, dependency bumps, contributor
  docs.

Internal work with an effect gets the effect, not the work:

- "Libraries of 50,000 photos open in two seconds instead of nine", not "cached thumbnail
  metadata".
- Use a number only when a measurement exists. Never invent one.
- The customer line carries the result and who it applies to. How it was measured goes to the
  requester.
- Internal work worth showing, such as a rebuilt engine or storage layer, gets one line that says
  why it matters to customers, in the same sentence: "Rebuilt <area> to <the reason customers
  feel>". The what alone tells a customer nothing. Take the reason from the pull request, issue or
  commit that did the work, and never invent one. A reason customers do not feel ("easier to
  maintain", "a cleaner architecture") or a feature not yet released ("to prepare for sync") gets
  no line. Read the examples under "Internal work, with its reason".
- Never write "bug fixes and performance improvements" or a bare "Minor fixes." They hide whether
  a customer's bug was fixed. A grouped line is different: it names the area it covers.

**Almost never write an Action needed section.** It is only for a change customers really must make
themselves: without it, something they use stops working, they lose data or they are left exposed.
A removed endpoint they call, a migration they must run and a leaked key they must replace all
qualify. A customer who sees the heading stops to look for their part, so an item most of them can
skip teaches them to skip the next one. When a change does qualify, never leave it out, at any length.

- **Name what breaks for a customer who does nothing.** When the answer is nothing, or only that they
  miss an improvement, there is no item.
- **Advice is not an action:** saving files before an update, updating to get a fix, a setting they may
  want to turn on or off. Leave the advice out; the change itself gets its usual line under What's
  new, Changes or Fixes.
- **A workaround for a rare case is not an action.** Write the fix as a Fixes line, and give the
  workaround to the requester for the docs or support. When the rare case stops something
  working, loses data or leaves customers exposed, and only they can repair it, it qualifies: open the
  item with who it applies to.
- **A change to something that still exists is a Changes line, not an instruction:** a reply
  field that moved or was renamed, a new place to read the same data, a help topic under a new
  name. Write "Changed an album's comments to come from `album_read` instead of `albums_list`", not
  "Read an album's comments with `album_read` in any script that read them from `albums_list`". A
  tool or endpoint name belongs in a line only when the readers call it by name.
- **"In any script that…" is the tell** that an instruction is really a Changes line, written for
  the customers who built on the old behavior.
- **A change the product makes for itself,** such as to the instructions it gives its own agents,
  gets a Changes line or none, never an Action needed item.

## 4. Rank by impact

- Impact is how many customers a change touches times how much it changes their work.
- Pick the two to four changes that carry the release. A big measured win can lead.
- When several features add up to one new thing customers can do, that thing is the headline.

## 5. Write the notes

**The changelog is the default: one line for every change customers will notice.**

```markdown
## What's new
- Added <the thing> to <where it is>. ([#41](<issue link>))

## Changes
- Improved <what> <by how much, when measured>.
- Changed <what> to <what it does now>.
- Removed <what>.

## Fixes
- Fixed <what went wrong> when <the exact condition>. ([#48](<issue link>))
- Fixed a crash when <the exact condition>.
- Improved <reliability or accuracy> of <the area several rare fixes touched>.

## Action needed
- <What to do>.
```

Use the project's own section names when it has them, and omit an empty section. Action needed is
almost always empty.

- **Open every line but Action needed with its verb in the past tense:** Added, Improved,
  Changed, Removed, Fixed. The verb tells a scanning customer what kind of change the line holds.
- **Say what changed, and stop.** Name the thing and where it is. Add what it does only when the
  name does not say it, and never a tail after a comma in any shape: no "so…", "which…",
  "since…", or a participle such as "…, moving the album to another library". "Added search to the
  'Select album' window", not "Added search to the 'Select album' window, so finding an album is
  quick". Most such lines are fixed by cutting at the comma. Name a thing, not an activity: "Added
  **Move to** to the album menu", not "Added moving an album to another library". Most lines run under 20 words; a fix's exact condition may
  run longer. For a change to a setting or to instructions, write "Changed <what> to <what it does
  now>": "Changed the instructions given to agents to allow a project change only on request",
  not "Changed the instructions, so agents change a project only when asked".
- **State a change as done only when the diff or a test shows it works.** Then write "Fixed",
  never "should fix", "may improve" or "attempts to": a hedge reads as doubt about the product.
  A change you cannot confirm gets no line; name it to the requester. A fact that limits the
  scope, such as "in some cases" or "on Windows", is precision, not a hedge: keep it when true.
- **One sentence per line, and one line for each change customers would notice.** "Fixed the color
  of red buttons in Settings" gets its own line: a long run of exact fixes is what shows customers
  the product moving, and a customer looking for their bug searches for its own line.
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
- **<The new thing>.** <One sentence: what it does, or the one control that starts it.>

## Improvements
- <Improved …, one line each.>

## Fixes
- <Fixed …, one line each.>

## Action needed
- <What to do, one line each.>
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

In both formats, **fold rare or minor fixes into one short line per product area.** These are fixes for
a case almost no customer will hit, or too slight to notice: an edge case, a race between two
requests at the same instant, an internal correctness tweak. Name the area and stop: "Improved
reliability of album sync.", "Improved accuracy of photo counts." One such fix alone gets the same
short line. Never describe the case or its condition, because it leaves customers asking "really,
that's what you fixed?" A fix step 3 leaves out stays out.

In both formats, **Action needed is its own section,** never cut and never folded into another
item. Every line:

- **Stands alone.** A customer often reads one bullet, or only its first words. Use no "it", "this"
  or "they" unless the noun is in the same line. "**Print preview for a whole book, with PDF
  export.**", not "**Read it as printed pages, then export it.**"
- **Names things exactly as the product shows them,** in quotes or bold, a dialog by its title
  and a setting by its label: "Added a 'Share link' item to the album menu", not "Added album
  link-sharing functionality"; "Added a 'Delete album?' confirmation", not "Added a question
  before deleting". No branch names,
  codenames, file or function names; an issue number appears only as the cited link.
- **Has the product or the thing as its subject, never the reader.** Customers read the notes to
  learn what the software does now, so no line but Action needed says "you" or "your". "Fixed open
  albums closing after the sidebar switched to Places", not "Fixed your albums closing when you
  switched to Places". People appear in the third person only when the failure depends on them:
  "when two people edited the same album".
- **Holds one change,** or one area's rare fixes. Never join two with ";", ":" or "and a": "Fixed a ⌘-click on a deleted file
  doing nothing; the error bar now shows why" is two lines, a Fixed and a Changed. Keep one term
  per thing.
- **Leaves the mechanism out.** Parsers, hooks, address checks, caches and refactors stay out of
  the line; name only what a customer saw. A security fix names the failure customers could meet,
  never how an attack works. A change with no visible effect gets no line unless step 3 gives it a
  reason customers feel.
- **Names the failure, for a fix with its own line, in the past tense:** "Fixed a crash when an album was renamed
  during a sync", "Fixed that thumbnails didn't refresh after a photo was edited in another app".
  Use the failure's plain name where one fits: a crash, an error message, a freeze, a lost
  setting, a wrong value. Never "Fixed <thing> being able to <fail>", and never only the corrected
  behavior: not "Fixed dates displaying incorrectly". The changelog adds one plain condition, the
  action, screen or setting that triggered it, because that is how customers recognize their bug;
  short notes may drop it when the failure alone is recognizable. A condition that needs chained
  passives or a gerund inside a gerund gets rewritten around the triggering action: "Fixed an error
  when an album was dragged out of search results", not "Fixed an error, and a lost order, when an
  album was being dragged after being found by searching".
- **Gives the product only operational verbs:** shows, opens, saves, sends, runs, stops, refuses.
  Software never tells, asks, knows, decides, notices, remembers or tries: "Changed the
  instructions given to agents to allow a project change only on request", not "Changed what the
  app tells agents". A line that makes software a person reads as marketing and hides the
  mechanism.
- **Carries no hype:** no "powerful", "seamless", "exciting", exclamation marks or puns.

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
- Every line under Changes, Improvements or Fixes passes one question: did a customer on the
  baseline have this? When not, it moves under the new feature in What's new, or goes. With
  slideshows new in the release, "Changed a running slideshow to show a 'Pause' button" fails, and
  "Added a 'Pause' button to a running slideshow" under What's new passes.
- There is no Action needed section unless customers really must make a change themselves. For each
  item, name what stops working, what data is lost or what is left exposed when they do nothing; an
  item with no answer goes. Every change that does qualify is present.
- Every changelog line but Action needed opens with its verb; every item runs one sentence.
- Every change stated as done is one the diff or a test shows working.
- No line but Action needed says "you" or "your", and no line has software telling, asking,
  knowing, deciding, noticing, remembering or trying.
- Every fix with its own line is one customers would notice, and names the failure in the past
  tense, with "when" and its condition. Rare or minor fixes appear only as one short line per area,
  with no case described.
- No line carries a tail after a comma ("so…", "which…", or a participle).
- Every line holds one change or one area's rare fixes, with no internal mechanism in it.
- Every cited issue or pull request exists and is the one the line describes.
- Every pull request and issue behind a line was read, or is named to the requester as unread.
- Short notes are 150 words or fewer.
- Every number has a source you can name.
- Nothing private: no customer names, internal URLs or hostnames, and no security detail beyond
  what customers need to act.

Then tell the requester, in a few lines, what you left out and why, and any gap you marked, so they
can overrule you.

Read [Examples](references/examples.md) before writing or reviewing notes, and its real
changelog lines before writing a changelog. Read
[Sources](references/sources.md) when auditing or changing a rule here.
