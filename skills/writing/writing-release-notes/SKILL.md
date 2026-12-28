---
name: writing-release-notes
description: Use when writing or reviewing customer release notes, a changelog, a what's-new post or in-app update notes, including turning commits, pull requests or the changes between two tags into notes customers read, or cutting long notes down. It supplies a workflow that finds what actually changed for customers, leaves out what never shipped, ranks by impact, and writes a changelog of one plain line per noticeable change, or short notes when asked. Do not use for tagging or publishing the release, or for a pull-request description.
---

# Writing release notes

Customers read release notes to answer one question: what is different for me? Notes built from
commit messages answer another, what did the team do, so they list every refactor, announce
features that are still switched off, and bury the change that matters. Write what a customer will
see, feel or have to know about, one plain line per change they would notice, and a line or two for
substantial work on the product's quality, so the list itself shows customers the product moving
forward.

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
  now, where, and the evidence. For work on quality they can't see, write the areas, the size of the
  work and its purpose.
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

Ask of every inventory line: would a customer see it, feel it, or need to know about it? The customer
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
- **Small internal work with no effect:** a minor cleanup, CI, lint, tooling, dependency bumps,
  contributor docs.

Internal work with an effect gets the effect, not the work:

- "Libraries of 50,000 photos open in two seconds instead of nine", not "cached thumbnail
  metadata".
- Use a number only when a measurement exists. Never invent one.
- The customer line carries the result and who it applies to. How it was measured goes to the
  requester.
- A rebuild made for a reason customers feel says that reason: "Rebuilt how albums are stored to stop
  a crash from losing their order". Take it from the pull request, issue or commit, never invent one,
  and never name an unreleased feature as the reason.

**Substantial work on quality gets one or two lines under Changes, even when customers can't see it:**
refactoring, decoupling, removed duplication, wider test coverage. Customers should know the product
is being kept in good shape.

- **Name the areas in customers' words and what the work is for,** such as stability or refinement:
  "Reworked photo import and sync behind the scenes, to keep them reliable as new features are added."
  Leave out the technique.
- **Say what was worked on and why, never a result nobody measured.** "Lumen is now more stable" and
  "fewer crashes" need proof. The purpose stays in the line even when it seems obvious.
- **Combine it all into those one or two lines,** citing each pull request they cover. A small cleanup
  gets none. Read the examples under
  "Internal work, with its reason".

Never write "bug fixes and performance improvements" or a bare "Minor fixes." They hide whether
a customer's bug was fixed. A grouped line is different: it names the area it covers.

**Release notes never tell customers what to do.** They have no Action needed section or any other
list of instructions, even when earlier notes had one.

- **A change customers have to know about gets an ordinary line** under Changes or Fixes that says
  what is different: "Removed the `/v1/albums.xml` endpoint, replaced by `/v2/albums`". Never leave
  such a change out, and place it high in its section.
- **Anything customers must do goes to the requester,** for the docs or support: a migration to run,
  a key to replace, a workaround. Say who it applies to and what happens if they don't.
- **A changed place or name is written as the change:** "Changed an album's comments to come from
  `album_read` instead of `albums_list`", not "Read an album's comments with `album_read`". A tool or
  endpoint name belongs in a line only when the readers call it by name.

## 4. Rank by impact

- Impact is how many customers a change touches times how much it changes their work.
- Pick the two to four changes that carry the release. A big measured win can lead.
- When work on quality was the release's main focus, its line goes high in Changes, in short notes too.
- When several features add up to one new thing customers can do, that thing is the headline.

## 5. Write the notes

**Every line shows customers what they gained:** what they can do now that they couldn't before,
what they now control, or what works differently for them. Ask that of each change, write the answer
as the plainest sentence that says it at once, and let every rule below serve it. A line that names
a part of the product, or something the team did, hasn't answered. Only step 3's lines for work on
quality are about the team's work.

**The changelog is the default: one line for every change customers will notice.**

```markdown
## What's new
- <What customers can now do or control>. ([#41](<issue link>))

## Changes
- <What works differently, or how much better, when measured>.
- Removed <what>, replaced by <what>.
- Reworked <areas customers know> behind the scenes, to <what the work is for>.

## Fixes
- Fixed <what went wrong> when <the exact condition>. ([#48](<issue link>))
- Fixed a crash when <the exact condition>.
- Improved <reliability or accuracy> of <the area several rare fixes touched>.
```

Use the project's own section names when it has them, and omit an empty section.

- **Pick the sentence that fits the change, not a pattern.** These all pass: "Agents can now resume
  automatically when the app opens." "Added the ability to move an album to another library." "Added
  a dark theme." "Invoices can now be exported as CSV." Lines in one list don't all open the same
  way. Fixes open with "Fixed".
- **Say the gain, not the control behind it:** not "Added **Move to** to the album menu", which
  customers who never opened that menu have to work out. Name a button, field, setting or tool only
  when customers have to look for it, or when it is itself what changed: "Removed **Print** from
  the album menu".
- **Name as added only what was added.** "Added multiple album windows" says windows were added;
  "Several albums can now be open at once" says what customers gained.
- **Most lines have no reason. Give one only when the reader can't guess it from the line.**
  "Changed album exports to one file per 1,000 photos, because larger files didn't open on some
  phones" needs its reason. "Photos can now be imported from several cards at once, so each import can
  run beside the others" states the obvious: stop at "at once". Take a reason from the issue,
  pull request or code.
- **Keep a line to about 25 words,** in the words a customer would use to tell a colleague.
- **State a change as done only when the diff or a test shows it works.** Then write "Fixed",
  never "should fix", "may improve" or "attempts to": a hedge reads as doubt about the product.
  A change you cannot confirm gets no line; name it to the requester. A fact that limits the
  scope, such as "in some cases" or "on Windows", is precision, not a hedge: keep it when true.
- **One sentence per line, and one line for each change customers would notice,** not one for each
  button, field or tool that came with it: those are parts of the same change. "Fixed
  unreadable text on red buttons in Settings" gets its own line: a long run of exact fixes is what shows customers
  the product moving, and a customer looking for their bug searches for its own line.
- **Cite the issue the line closes** as a link at the end, or the pull request when no issue
  exists, even in a private repository: the citation shows the line traces to tracked work, and
  readers with access can follow it. Use the tracker's own address, such as github.com, never an
  internal hostname, and never quote an issue's text. Cite nothing you cannot find.

- **Order each section by impact.** The two to four changes that carry the release lead.

**Short notes, when asked for or capped, run about 100 to 150 words.**

```markdown
## What's new
- **<The new thing>.** <One sentence: what customers can now do.>

## Changes
- <What works differently, one line each.>

## Fixes
- <Fixed …, one line each.>
```

- **What's new holds the two to four headline changes,** each a bold name and one sentence.
- **One sentence per item.** No how-it-works. No menu path, shortcut, limit or size a customer does
  not need in order to act. The docs hold those.
- **Group small related changes into one line that names its areas:** "Improved scrolling in the
  sidebar and Settings", or "Fixed terminal links opening twice and updates stalling on Windows".
  Ten lines of polish bury the headline.
- **A fix customers reported or would look for keeps its own line,** and so does a change they have
  to know about, such as a removal: never group or cut it.
- **Leave out the issue links.** The changelog holds them.
- **Count the words** with `python3 <this skill's folder>/scripts/count_words.py <notes file>`. It
  leaves out headings and list and bold marks, and exits 1 over 150 words; a second argument sets
  another limit. Over the limit, cut or group.

In both formats, **fold rare or minor fixes into one short line per product area.** These are fixes for
a case almost no customer will hit, or too slight to notice: an edge case, a race between two
requests at the same instant, an internal correctness tweak. Name the area and stop: "Improved
reliability of album sync.", "Improved accuracy of photo counts." One such fix alone gets the same
short line. Never describe the case or its condition, because it leaves customers asking "really,
that's what you fixed?" A fix step 3 leaves out stays out.

In both formats, every line:

- **Stands alone.** A customer often reads one bullet, or only its first words. Use no "it", "this"
  or "they" unless the noun is in the same line. "**Print preview for a whole book, with PDF
  export.**", not "**Read it as printed pages, then export it.**"
- **Uses the product's exact name for any control it does name,** in quotes or bold, a dialog by
  its title and a setting by its label. No "functionality", branch names, codenames, file or
  function names; an issue number appears only as the cited link.
- **Is about the product, never the reader.** Customers read the notes to
  learn what the software does now, so no line says "you" or "your". "Fixed open
  albums closing after the sidebar switched to Places", not "Fixed your albums closing when you
  switched to Places". People appear in the third person only when the failure depends on them:
  "when two people edited the same album".
- **Holds one change,** one area's rare fixes, or the release's work on quality. Never join two with ";", ":" or "and a": "Fixed a ⌘-click on a deleted file
  doing nothing; the error bar now shows why" is two lines, a Fixed and a Changed. Keep one term
  per thing.
- **Leaves the mechanism out.** Parsers, hooks, address checks, caches and refactors stay out of
  the line; name only what a customer saw. A security fix names the failure customers could meet,
  never how an attack works. A change with no visible effect gets no line of its own unless step 3
  gives it one.
- **Starts a fix from what went wrong for the person,** never the part that was repaired, in the
  past tense: "Fixed a crash when an album was renamed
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

- Every line traces to a change customers can reach at the target, or to substantial work on quality.
- Nothing unreleased, no fix for a bug customers never had.
- Every line under Changes or Fixes passes one question: did a customer on the
  baseline have this? When not, it moves under the new feature in What's new, or goes. With
  slideshows new in the release, "Changed a running slideshow to show a 'Pause' button" fails, and
  "A running slideshow can now be paused" under What's new passes.
- No section or line tells customers what to do. Every change they have to know about is there as an
  ordinary line, and what they must do is in the message to the requester.
- Every item runs one sentence, and the lines of a list don't all open the same way.
- Every change stated as done is one the diff or a test shows working.
- No line says "you" or "your", and no line has software telling, asking,
  knowing, deciding, noticing, remembering or trying.
- Every fix with its own line is one customers would notice, and names the failure in the past
  tense, with "when" and its condition. Rare or minor fixes appear only as one short line per area,
  with no case described.
- Ask of every line: what can someone do or control after this update that they couldn't before, or
  what works differently for them? The line says it at once. One that names a part of the product or
  the team's work fails, unless that part is what was added or removed, or the line is one of step 3's
  for work on quality.
- Substantial work on quality has its one or two lines, which name areas and a purpose, with no
  technique and no unmeasured result.
- Read each line without its reason. When a customer could guess the reason, cut it, except in a line
  for work on quality.
- Every line holds one change, one area's rare fixes or the release's work on quality, with no internal mechanism in it.
- Every cited issue or pull request exists and is the one the line describes.
- Every pull request and issue behind a line was read, or is named to the requester as unread.
- Short notes are 150 words or fewer.
- Every number has a source you can name.
- Nothing private: no customer names, internal URLs or hostnames, and no security detail beyond
  what customers need to act.

Then tell the requester, in a few lines, what you left out and why, anything customers must do,
and any gap you marked, so they can overrule you.

Read [Examples](references/examples.md) before writing or reviewing notes, and its real
changelog lines before writing a changelog. Read
[Sources](references/sources.md) when auditing or changing a rule here.
