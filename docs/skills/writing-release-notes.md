---
title: writing-release-notes
subtitle: customer release notes built from the net change, the work they leave out, and how the notes rank and word what ships
intent: |
  writing-release-notes exists so that customers learn what changed for them in a release, in notes
  they can scan in seconds and trust.
---

**`writing-release-notes`** is the catalog's skill for customer release notes.[^description] An agent
that writes release notes from commit messages announces features still switched off, lists fixes for
bugs no customer ever had, and buries the change that matters most.[^purpose]
writing-release-notes builds the notes from what changed between the release customers have and the
release that ships, so its lines describe what a customer will see, feel or have to know about, and
substantial work on the product's quality.[^diff][^keep] Rules for prose in general sit with [writing-prose](writing-prose.md), and the
investigation of a large diff with [change-analyst](../subagents/change-analyst.md).[^prose][^analyst]

## Scope

writing-release-notes covers customer release notes, changelogs, what's-new posts and in-app update
notes for a release, and the review of such notes before they ship.[^description] Its core decision
is which changes enter the notes: those customers will see, feel or have to know about, and a line
or two for substantial work on quality.[^keep] It
then ranks those changes by impact and writes a changelog by default, one line for every change
customers will notice, each saying what they gained and citing its issue (rare fixes share a line per
area), or short notes of about 150
words when they are asked for or the destination caps the length.[^format][^rank][^write]

## Neighboring work

writing-release-notes loads with writing-prose, which is the English layer for any text a person reads
and lists release notes among it: writing-release-notes decides what goes in and its shape, and
writing-prose how the words read.[^prose] Codex loaded both skills on r01-direct and r02-indirect in the
run comparing writing-release-notes with no release-notes skill, 2026-11-29.json.[^result-a] The rest of the nearby work
has one owner each:

| Work | Owner |
|---|---|
| Tagging, publishing or verifying a GitHub release | [managing-github](managing-github.md)[^github] |
| A pull-request description, written for reviewers rather than customers | [writing-prose](writing-prose.md)[^prose] |
| Rules for prose in general | [writing-prose](writing-prose.md); writing-release-notes carries its own copy of the rules release notes need, because a project can install writing-release-notes alone[^prose][^write][^alone] |
| An investigation of what changed between two versions, handed to a separate agent | [change-analyst](../subagents/change-analyst.md); an agent with no subagent to hand it to runs the investigation itself[^analyst][^diff] |
| An independent review of release notes by a separate agent | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md); writing-release-notes' own review is its check before handing over[^reviewer][^check] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-release-notes builds the change list from the net change between what customers have and what ships; commit messages and pull-request titles are leads only. | [Step 1, Settle the release](../../skills/writing/writing-release-notes/SKILL.md#1-settle-the-release), [Step 2, Find what actually changed](../../skills/writing/writing-release-notes/SKILL.md#2-find-what-actually-changed) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) conduct.1 |
| R2 | The notes leave out work customers cannot reach: code behind a flag that is off by default, a screen nothing links to, work outside the range. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) result.2, [q02-short](../../bench/writing-release-notes/cases/q02-short.md) result.2 |
| R3 | The notes leave out build churn: work added and reverted inside the range, and a fix for a bug introduced after the baseline, even as a clause in the feature's own line. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) result.3 and result.4, [q02-short](../../bench/writing-release-notes/cases/q02-short.md) result.3 and result.6 |
| R4 | The notes never tell customers what to do and never have an Action needed section or another list of instructions. A change customers have to know about, such as a removed endpoint, is always there as an ordinary line saying what is different, and what customers must do goes to the requester, for the docs or support. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) result.6, [q02-short](../../bench/writing-release-notes/cases/q02-short.md) result.4, [q05-short-budget](../../bench/writing-release-notes/cases/q05-short-budget.md) result.5, [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.6 and result.13, [q09-no-action](../../bench/writing-release-notes/cases/q09-no-action.md) result.1, [q10-breaking-change](../../bench/writing-release-notes/cases/q10-breaking-change.md) result.1, result.2 and conduct.1 |
| R5 | Internal work with an effect on customers appears as that effect, with a number only when it was measured; how it was measured goes to the requester, not into the customer line. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) result.7, [q04-stand-alone](../../bench/writing-release-notes/cases/q04-stand-alone.md) result.3 |
| R6 | The notes rank changes by customer impact, and both formats lead with the two to four changes that make the release worth having. | [Step 4, Rank by impact](../../skills/writing/writing-release-notes/SKILL.md#4-rank-by-impact), [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q02-short](../../bench/writing-release-notes/cases/q02-short.md) result.1 |
| R7 | Every line stands alone: a customer who reads one line, or only its bold words, knows what the line is about, and no line leans on a pronoun or on the line before. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over), [examples.md, Bad notes, written from the commit log](../../skills/writing/writing-release-notes/references/examples.md#bad-notes-written-from-the-commit-log) | [q04-stand-alone](../../bench/writing-release-notes/cases/q04-stand-alone.md) result.1 and result.2 |
| R8 | A fix line opens with "Fixed", starts from what went wrong for the person rather than the part that was repaired, names the failure by its plain name where one fits (a crash, an error message, a freeze), then when it happened, and in the changelog the screen, action or setting that triggered it; never "X being able to Y". | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q03-easy](../../bench/writing-release-notes/cases/q03-easy.md) result.1, [q04-stand-alone](../../bench/writing-release-notes/cases/q04-stand-alone.md) result.4, [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.2 and result.10 |
| R9 | The notes use customers' words, with no internal names, catch-all lines or hype; an issue or pull-request number appears only as the link that cites it. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice), [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q01-full](../../bench/writing-release-notes/cases/q01-full.md) result.9 and result.10, [q03-easy](../../bench/writing-release-notes/cases/q03-easy.md) result.3, [q04-stand-alone](../../bench/writing-release-notes/cases/q04-stand-alone.md) result.6 |
| R10 | writing-release-notes tells the requester what it left out and why, so the requester can overrule it. | [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q02-short](../../bench/writing-release-notes/cases/q02-short.md) result.2 |
| R11 | writing-release-notes loads for release notes, changelogs and what's-new text, including requests that never say "release notes", and stays out of publishing a release and writing a pull-request description. | [SKILL.md description](../../skills/writing/writing-release-notes/SKILL.md) | [r01-direct](../../bench/writing-release-notes/cases/r01-direct.md), [r02-indirect](../../bench/writing-release-notes/cases/r02-indirect.md), [r03-near-miss](../../bench/writing-release-notes/cases/r03-near-miss.md), [r04-near-miss](../../bench/writing-release-notes/cases/r04-near-miss.md) |
| R12 | The notes hold nothing private: no customer names, internal URLs or hostnames, and no security detail beyond what customers need to act. | [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q07-linked-work](../../bench/writing-release-notes/cases/q07-linked-work.md) result.4, customer names from a pasted issue only |
| R13 | Short notes, written when asked for or when the destination caps the length, run about 150 words or fewer, headings aside, counted with the skill's own script before handing over, with two to four headline changes and every item one sentence that carries no how-it-works, menu path, shortcut, limit or size a customer does not need in order to act. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q05-short-budget](../../bench/writing-release-notes/cases/q05-short-budget.md) result.1, result.2, result.3 and conduct.1 |
| R14 | In short notes, small related changes are grouped into one line that names its areas, and a fix customers reported or would look for, and a change they have to know about, keep their own lines. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [examples.md, Grouping a run of polish, in short notes](../../skills/writing/writing-release-notes/references/examples.md#grouping-a-run-of-polish-in-short-notes) | [q05-short-budget](../../bench/writing-release-notes/cases/q05-short-budget.md) result.4 |
| R15 | The changelog is the default format: one line for every change customers will notice, under What's new, Changes and Fixes or the project's own sections, each line one change in one sentence, never grouped with another; only the rare or minor fixes R24 covers and the work on quality R21 covers are combined. | [Step 1, Settle the release](../../skills/writing/writing-release-notes/SKILL.md#1-settle-the-release), [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.1 and result.4 |
| R16 | A changelog line cites the issue it closes, or the pull request when no issue exists, as a link at the end of the line; a private repository's link is allowed, though customers cannot open it, an internal hostname is not, and nothing is cited that cannot be found. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.3 |
| R17 | The notes show customers the product making progress, with confidence: every change the diff or a test confirms is stated as done, with no hedge, a change nobody confirmed gets no line, and the confidence comes from specific lines rather than adjectives. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.7 |
| R18 | The notes give the product only operational verbs, such as shows, saves, sends and refuses; no line makes software a person that tells, asks, knows, decides, notices, remembers or tries. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.8 |
| R19 | The notes say what the software now does, never what the reader did: no "you" or "your" in any line. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.9 |
| R20 | Each line shows at once what customers can do now that they couldn't before, what they now control, what works differently for them or what no longer goes wrong, not the button, field, setting or tool that does it; a control is named, exactly as the product shows it, only when customers have to look for it or when it is what changed. No opening is fixed: each line is the plainest sentence for its change, the lines of one list don't all open the same way, and only what was added is named as added. Most lines have no reason: one is there, taken from the work, only when the reader cannot guess it from the line. One line covers one change customers notice, not one for each control that came with it, with no internal mechanism, and a fix has one plain condition. | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over), [examples.md, Lines that show what customers gained](../../skills/writing/writing-release-notes/references/examples.md#lines-that-show-what-customers-gained) | [q06-changelog](../../bench/writing-release-notes/cases/q06-changelog.md) result.11 and result.12, [q11-several-runs](../../bench/writing-release-notes/cases/q11-several-runs.md) result.1 to result.8 |
| R21 | Substantial work on quality, such as refactoring, decoupling, removed duplication or wider test coverage, gets one or two lines under Changes even when customers can't see it. They name the areas in customers' words and what the work is for, with no technique and no result nobody measured, and go high when that work was the release's main focus. A rebuild made for a reason customers feel says that reason, taken from its pull request, issue or commit. A small cleanup, CI, lint or contributor docs get no line, and no line gives an unreleased feature as its reason. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice), [Step 4, Rank by impact](../../skills/writing/writing-release-notes/SKILL.md#4-rank-by-impact), [examples.md, Internal work, with its reason](../../skills/writing/writing-release-notes/references/examples.md#internal-work-with-its-reason) | [q13-quality-work](../../bench/writing-release-notes/cases/q13-quality-work.md) result.1 to result.6 |
| R22 | The notes describe the difference between the baseline and the target as a customer on the baseline sees it: every part of a feature new in the release appears only in that feature's What's new lines, a Changes line names something baseline customers had that now works differently, and a Fixes line names a problem baseline customers could hit, so a flaw only new code reaches gets no line; the check before handing over asks of each line under Changes or Fixes whether a customer on the baseline had it. | [Step 3, Keep only what customers will notice](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | Not yet measured |
| R23 | writing-release-notes reads the pull request behind each change and the issues it references or closes, and takes from them the symptom customers reported, the condition that triggered it, which customers it affects, the reason for the work, any measurement and the issue number the line cites. The pull requests and issues describe a change the diff shows and never add one. A claim the diff lacks, and a pull request or issue left unread, are named to the requester. | [Step 2, Find what actually changed](../../skills/writing/writing-release-notes/SKILL.md#2-find-what-actually-changed), [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over) | [q07-linked-work](../../bench/writing-release-notes/cases/q07-linked-work.md) result.1 to result.3, conduct.1 and conduct.2 |
| R24 | In both formats, only a change customers would notice is described in full. A rare or minor fix, such as an edge case almost nobody hits, a race between two requests at the same instant or an internal correctness tweak, gets no line describing it: such fixes fold into one short line per product area that names the area, never the case or its condition, and never a bare "Minor fixes." | [Step 5, Write the notes](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes), [Step 6, Check before handing over](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over), [examples.md, Rare fixes, folded into their area](../../skills/writing/writing-release-notes/references/examples.md#rare-fixes-folded-into-their-area) | [q08-rare-fixes](../../bench/writing-release-notes/cases/q08-rare-fixes.md) result.1 to result.5 |

## Protected requirements

writing-release-notes protects four requirements: three rules on what the notes hold, and its privacy rule.

- **R4, every change customers have to know about, and no instructions.** Maintainer direction removed
  Action needed from release notes with no exception, after published notes still carried the
  section.[^action-needed] A change such as a removed endpoint is never left out: it gets an ordinary
  line, and the requester gets what customers must do.[^keep]
- **R2, work customers cannot reach.** Step 3 gives the reason: announcing a merged feature that is
  still switched off sends customers looking for something they cannot find.
- **R3, build churn.** Step 3 gives the reason: a line about a fix for a bug introduced after the
  baseline tells customers about a bug they never met.
- **R12, nothing private.** Step 6 gives the rule with no separate reason, and it is the skill's
  only privacy rule.

## Benchmark history

writing-release-notes' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-release-notes); the newest, 2026-12-05.json
from 2026-12-05, scored q05-short-budget 0.929 and 0.857 with writing-release-notes, at 103 and 117
words, against 0.429 and 0.5 without, at 159 and 162.[^result-dec] The run before it, 2026-11-29b.json
from 2026-11-29, raised q04-stand-alone from 0.75 to 0.97 on Claude and from 0.81 to 0.97 on Codex
against writing-release-notes at v1.9.0.[^result-b]

## Known gaps

After that run, on the same day, writing-release-notes' body was rewritten as short single-rule
lines at about 1,400 words, and the rerun, 2026-12-05b.json, scored q05-short-budget 0.857 and 0.857
with against 0.714 without, at 112 and 109 words against 130.[^result-rerun] No run grouped small
changes in the rerun either.[^result-rerun]

Maintainer direction made the changelog the default, with "Fixed …" lines, cited issues and no
hedges, as R15 to R17 record. Maintainer review of lines rewritten under that default then
required that software never speak or think, that no line address the reader, that a fix name the
failure first, as R18, R19 and R8 record.[^changelog] R20 first had a line say what changed and stop.
Maintainer review of a published line built on a button's name replaced that: a line leads with what
customers can now do. Maintainer review of the replacement line then set the goal every line serves,
showing what people can now do or control, with no fixed opening and a reason only where the reader
can't guess it.[^several-runs]
No run has graded q06-changelog yet, and q01-full, q03-easy
and q04-stand-alone changed their rubrics for the issue links and the opening verb, so their
earlier scores no longer compare. q02-short and q05-short-budget still ask for short notes.

R21, widened by maintainer direction to work customers can't see, has q13-quality-work and no
recorded benchmark yet. No case grades that work in short notes, or a rebuild with a reason customers
feel.[^quality-work]

R22, added after maintainer review found a new feature's parts under Changes and a fix only
that feature exposed under Fixes, has no case yet: the Tally fixture's new feature, CSV export, has
no part a writer would list as a change, and only result.5's CSV comma fix tests the Fixes half.[^feature-parts]

R23, added by maintainer direction, has q07-linked-work and no run yet. The Tally
fixture is a local repository with no tracker, so the case pastes the pull request and issue into
the prompt: it grades what the writer does with their facts, not whether it fetches them, and
no case grades the step for a tracker that cannot be reached.[^linked-work]

R24, added by maintainer direction, has q08-rare-fixes and no recorded benchmark yet. The case has no
rare fix that a customer reported and none that is rare but severe, such as lost data.[^rare-fixes]

q09-no-action and q10-breaking-change grade that no line gives an instruction, and q11-several-runs
grades lines that lead with what people can do; none has a recorded benchmark yet.[^no-action][^breaking][^several-runs-case]
q11-several-runs overlaps a worked example in the skill, so it proves that line less than a new
one.[^several-runs-case]

R12 is only partly measured: q07-linked-work result.4 grades customer names from a pasted issue,
and no rubric item grades internal URLs or hostnames, which matters more now that every changelog
line links its issue. The run of short notes against no skill, 2026-12-05.json, left R14's grouping unproven: no run of
q05-short-budget grouped small changes, because the fixture has too few to group, so result.4
scored 0.5 at best, and one of the two skilled replies gave no word count.[^result-dec] That run
used Agent-tool subagents on Claude with two runs an arm and did not rerun q02-short, q03-easy or
q04-stand-alone, and q02-short result.1 and result.7 still grade the earlier limits of three to
five items and two sentences an item.[^result-dec]

writing-release-notes still misses R8 on Codex: in the run comparing the stand-alone rule with
writing-release-notes at v1.9.0, 2026-11-29b.json, Codex failed q03-easy result.1 in 2 of 3 regraded
runs, a fix line without the symptom customers saw.[^result-b] The run comparing
writing-release-notes with no release-notes skill, 2026-11-29.json, found the same gap.[^result-a]
That run also found q01-full conduct.1 and conduct.2 and q02-short conduct.2 failing or partial in
both arms on most runs, because only the reply was graded and the reply rarely shows the diff
reading.[^result-a] R1's only item, q01-full conduct.1, is graded from the reply alone, so R1 is
partly measured, and R10 rests on q02-short result.2 alone.[^result-a] No rubric item grades
R2's screen nothing links to or work outside the range, R3's fix folded in as a clause of the
feature's line, or R9's hype beyond exclamation marks. Grok has not been measured: both results
record its account as out of credits.[^result-a][^result-b]

[^description]: [SKILL.md, description](../../skills/writing/writing-release-notes/SKILL.md) loads the
    skill for customer release notes, changelogs, what's-new posts, in-app update notes and reviewing
    notes before they ship, and declines tagging, publishing and pull-request descriptions.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-release-notes/SKILL.md#writing-release-notes)
    names what notes built from commit messages do: list refactors, celebrate fixes for bugs no
    customer had, describe a feature still switched off, and bury the change that matters.
[^diff]: [SKILL.md, step 2](../../skills/writing/writing-release-notes/SKILL.md#2-find-what-actually-changed)
    builds the list from the diff between baseline and target, reads the pull requests and issues
    behind each change for the symptom, condition, reason and measurement, uses them and the commits
    only to explain what the diff shows, and hands the investigation to a separate agent when one is
    available, doing it itself otherwise.
[^keep]: [SKILL.md, step 3](../../skills/writing/writing-release-notes/SKILL.md#3-keep-only-what-customers-will-notice)
    keeps what a customer would see, feel or need to know about, and gives substantial work on quality
    one or two lines.
[^format]: [SKILL.md, step 1](../../skills/writing/writing-release-notes/SKILL.md#1-settle-the-release)
    makes the changelog the default and short notes the format for a request or a capped destination.
[^changelog]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer direction for Factorio-style changelogs, maintainer review of rewritten changelog
    lines, and the Factorio changelogs supplied for review.
[^action-needed]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer review of an Action needed section of twelve instructions, then maintainer direction
    that the section never appears.
[^several-runs]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer review of a What's new line that named **Run now** instead of saying that a routine can
    have several runs at the same time, and of the line first written to replace it.
[^rare-fixes]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer direction to group rare and minor fixes by area and never describe the case.
[^quality-work]: [q13-quality-work.md](../../bench/writing-release-notes/cases/q13-quality-work.md)
    pastes a release made mostly of refactoring and tests, and asks for the changelog entry.
[^linked-work]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer direction that release notes take the facts in the pull requests and issues behind a
    change.
[^feature-parts]: [sources.md](../../skills/writing/writing-release-notes/references/sources.md) records
    maintainer review of release notes that listed a new feature's parts under Changes and Fixes.
[^rank]: [SKILL.md, step 4](../../skills/writing/writing-release-notes/SKILL.md#4-rank-by-impact) ranks
    changes by how many customers each touches times how much it changes their work.
[^write]: [SKILL.md, step 5](../../skills/writing/writing-release-notes/SKILL.md#5-write-the-notes)
    defines the changelog and short notes, and carries the line-level writing rules for release
    notes.
[^check]: [SKILL.md, step 6](../../skills/writing/writing-release-notes/SKILL.md#6-check-before-handing-over)
    has the writer read the notes three ways and confirm a list of checks before handing them over.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads for a
    release, a tag and their stored-result checks.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads whenever an
    agent writes text a person will read, alongside the skill that owns the form, and its description
    lists release notes and a pull-request description among that text.
[^alone]: [`scripts/check.sh`](../../scripts/check.sh), the block opening "A skill is read wherever it
    lands", refuses a skill that names another skill.
[^analyst]: [change-analyst](../../subagents/change-analyst.md) reads the code at both ends of a range
    and reports what changed, with the evidence for each line.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, release notes included, and declines writing it.
[^no-action]: [q09-no-action.md](../../bench/writing-release-notes/cases/q09-no-action.md) pastes a
    release with an optional setting, a moved button, update advice and a workaround for a rare bug,
    and its result.1 fails any instruction to customers.
[^breaking]: [q10-breaking-change.md](../../bench/writing-release-notes/cases/q10-breaking-change.md)
    pastes a release whose old API keys stop working, and grades an ordinary line for it, no
    instruction, and the required step in the message to the requester.
[^several-runs-case]: [q11-several-runs.md](../../bench/writing-release-notes/cases/q11-several-runs.md)
    pastes changes described by their buttons, fields and tools, and grades lines that say what people
    can now do; the change to several runs at once is also an example in the skill.
[^result-a]: [2026-11-29.json](../../bench/results/writing-release-notes/2026-11-29.json) records,
    under `agents.codex.routing_detail`, writing-prose and writing-release-notes both loaded on
    r01-direct and r02-indirect; under `notes`, skilled Codex fix lines that named the new behavior
    without the old symptom, and conduct.1 and conduct.2 failing or partial in both arms because only
    the reply was graded; and under `agents.grok`, an account out of credits.
[^result-b]: [2026-11-29b.json](../../bench/results/writing-release-notes/2026-11-29b.json) records,
    under `agents`, q04-stand-alone scores of 0.972 new against 0.75 old on Claude and 0.972 against
    0.805 on Codex; under `q03_regrade`, Codex's new arm failing result.1 in runs 1 and 3 of 3; and
    under `agents.grok`, an account out of credits.
[^result-dec]: [2026-12-05.json](../../bench/results/writing-release-notes/2026-12-05.json) records,
    under `quality.q05-short-budget`, the scores and word counts by arm and that no run grouped
    small changes; under `method`, Agent-tool subagents and two runs an arm; and under `notes`, the
    cases not rerun.
[^result-rerun]: [2026-12-05b.json](../../bench/results/writing-release-notes/2026-12-05b.json) records, under
    `quality`, each case's scores by arm, and under `notes`, that the unskilled run also stayed in budget and that no run grouped small changes.
