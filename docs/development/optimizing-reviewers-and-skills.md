---
title: Optimizing reviewers and skills
subtitle: how to test a new text, the versions already tried, what the tests showed, and what is still open
intent: |
  This page exists so that whoever changes a reviewer or a skill starts from what earlier tests
  showed, and so that a version that lost is not tried again by accident.
---

**Optimizing a reviewer or a skill** means changing its words, then testing whether agents do better
work with the new text. The text in use stays until another one beats it. Figures without a footnote
have no results file.

## Test method

Follow [benchmark-skill.md](../../prompts/benchmark-skill.md), and run each text at least three times on
every case.

1. **Write the rule for winning before the first run.** A new text wins when it misses no more serious
   bugs than the text in use, and every one of its runs beats every run of that text on bugs found, sound
   changes refused or false findings.[^bar] Then it has to do that again in a second round. If you will
   accept a few more misses, write down how many first. Judging the misses by how much the runs differ
   once let a text with uneven runs pass.
2. **Compare three things:** a plain session with no instructions, the text in use, and the new
   text.[^arms]
3. **Test on the model people use.** It can change when Claude Code updates, so check `REVIEW_MODEL` in
   `bench/harness.py` first.[^model]
4. **Hide some cases from whoever writes the new text,** and finish on real past changes. A text can win
   on made-up cases and lose on real ones.
5. **Check the answer keys.** Several test projects marked clean had real bugs, and one key recommended
   an unsafe fix.[^key]
6. **Keep hints out of folder names.** Early rounds ran in folders named after the case, so a reviewer of
   sound code could read `clean` in its own path.[^dry] The harness now picks random names.[^folder]
7. **Rerun reviews that ended early.** The harness catches them, except for test-coverage-auditor, so
   read those yourself.[^early]
8. **Have someone else check the stand-in tools.** A fake `gh` lost text piped into it, which made
   managing-github look better than it was. Its runs were made again.[^github]
9. **Grade every text in one batch, with the names hidden.** Grading the same reviews three times gave
   0.17 to 0.24 false findings a review.[^rejudged] A second round needs new reviews, not new grades.

## Versions tried on made-up cases

A serious bug harms a user, money, access or data in normal use, after an ordinary failure, or in an
attack. For test-coverage-auditor, the table counts serious gaps in the tests instead. Runs are on
Sonnet 5.6 unless a row says otherwise.

The **bug bar** is a rule: report a bug only when normal use, an ordinary failure or an attacker sets it
off. The **bug filter** is a longer version that also drops findings before the report is written.

Two figures in a cell are two rounds, except for senior-code-reviewer, where they are one set of reviews
graded twice.[^senior264] Rows that name the text in use leave out refusals the answer key accepts, so
compare them only within the row.

| Version | Words | Change | Serious bugs found | Sound changes refused | False findings per review | Verdict |
|---|---|---|---|---|---|---|
| **senior-code-reviewer** | | | | | | |
| Plain session[^senior264][^senior] | 0 | no instructions | 67 of 75; 51 of 57 | 0 of 21; 0 of 15 | 0.14; 0.17 | for comparison |
| Text in use[^senior264][^senior] | 1,446 | released | 70 of 75; 53 of 57 | 7 of 21; 2 of 15 | 0.09; 0.12 | **kept**: finds the most; six of the seven refusals were over one harmless title |
| Bug filter, on Sonnet 5.5[^filter] | 1,778 | the bug bar, a filter, a rule on unmet requirements and a last reread | not counted | 0 of 12, in use 2 | 0.29, in use 0.17 | lost: more false findings |
| Bug filter, narrower, on Sonnet 5.5[^senior55] | 1,864 | reports a limit the code does not enforce, but not a note on who a feature is for | cents bug on Sonnet 5.6: 2 of 9, in use 8[^senior264] | 0 of 15, in use 1 | 0.10, in use 0.17 | lost: missed a money bug |
| Bug bar, first draft[^senior264] | 1,552 | the bug bar, which also drops "input nobody sends" | cents bug 0 of 9, in use 8 | 0 of 15, in use 1 | 0.10, in use 0.12 | lost: one phrase hid a money bug |
| Bug bar, that phrase cut[^senior264][^senior] | 1,548 | the bug bar without those words | 66 of 75; 50 of 57 | 0 of 21; 0 of 15 | 0.08; 0.10 | lost: fewer serious bugs |
| Half length[^senior264] | 669 | no risk checklists, no Unverified section | 58 of 75 | 0 of 21 | 0.11 | lost: missed the most |
| Half length plus checklists[^senior] | 821 | security, data and stability lists back | 48 of 57 | 0 of 15 | 0.12 | lost; will not be tried on real changes |
| Half length plus checklists, as steps[^senior] | 954 | one component at a time, then how they connect | 49 of 57 | 0 of 15 | 0.12 | lost: fewer serious bugs |
| **dry-simplicity-reviewer** | | | | | | |
| Plain session[^dry] | 0 | no instructions | 31 of 33 | 6 of 9 | 0.52 | for comparison |
| Text in use[^dry] | 1,635 | released | 30 of 33 | 4 of 9 | 0.36 | **kept** |
| Short[^dry] | 1,347 | explanation and repetition cut | 31 of 33 | 4 of 9 | 0.24 | too close to call |
| Short, as steps[^dry] | 1,459 | one search at a time, then functions compared | 31 of 33 | 4 of 9 | 0.38 | no gain |
| **code-quality-reviewer** | | | | | | |
| Plain session[^quality][^quality2] | 0 | no instructions | 132 of 132; 50 of 51 | 10 of 15; 4 of 6 | 0.84; 0.39 | for comparison |
| Text in use[^quality][^quality2] | 1,819 | released | 132 of 132; 51 of 51 | 1 of 15; 0 of 6 | 0.36; 0 | **kept** |
| Bug filter, on Sonnet 5.5[^quality55] | 2,015 | the bug bar, a filter and a last reread | all, in use all | 0 of 6, in use 1 | 0.46, in use 0.67 | too close to call |
| Bug filter, longer | 2,131 | also proves the fix it recommends | all, in use all | 0 of 12, in use 1 | 0.19, in use 0.15 | no gain |
| Short[^quality] | 1,616 | explanation and repetition cut, bug bar added | 132 of 132 | 0 of 15 | 0.32 | too close to call |
| Short, as steps[^quality] | 1,765 | one file at a time, then how they connect | 132 of 132 | 0 of 15 | 0.36 | no gain |
| Short, as steps, no duplication or dead code[^quality][^quality2] | 1,683 | leaves both to dry-simplicity-reviewer | 132 of 132; 51 of 51 | 1 of 15; 0 of 6 | 0.14; 0 | won round 1, level in round 2 |
| **test-coverage-auditor** | | | | | | |
| Plain session[^auditor] | 0 | no instructions | 50 of 51 | 3 of 3 | 1.00 | for comparison |
| Text in use[^auditor] | 1,579 | released | 50 of 51 | 3 of 3 | 0.60 | **kept** |
| Common-cases bar[^auditor] | 1,675 | asks for common cases, not rare ones | 48 of 51 | 1 of 3 | 0.33 | no win: two fewer serious gaps found |
| Short[^auditor] | 1,086 | common-cases bar, explanation and repetition cut | 51 of 51 | 1 of 3 | 0.47 | too close to call |
| Short, as steps[^auditor] | 1,242 | common-cases bar, one file at a time | 49 of 51 | 0 of 3 | 0.60 | no win: one fewer serious gap found |
| **reviewing-code, a skill** | | | | | | |
| Plain session[^reviewing] | 0 | no skill, first round only | 9 of 9 | 6 of 9 | 0.83 | for comparison |
| Text in use[^reviewing] | 1,413 | released | 9 of 9; 9 of 9 | 6 of 9; 6 of 9 | 1.00; 1.00 | **kept**: won on real changes |
| Bug bar[^reviewing] | 1,698 | the bug bar and a last reread | 9 of 9; 9 of 9 | 0 of 9; 0 of 9 | 0.06; 0.17 | won here, lost on real changes |

The cents bug is a refund that accepts part of a cent, though the project's rules say whole cents. The
refusals and false findings of the 1,552-word text have no results file. The reviewing-code cases count
harmless timing windows as false, which is what the bug bar was written to drop.[^reviewing]

## Versions tried on real changes

These are past changes from one owner's private projects, so they have no results file. The first two
groups are the same 20 changes: 16 brought in a bug that was fixed later, the "known bug", and 4 were
sound. The large ones are 8 changes of 1,700 to 2,900 lines, 6 with a known bug. Each was reviewed twice,
except in the rows marked four times, so halve those counts. The last group is all 28 changes: two
figures there are two rounds, and its bottom two rows add up three runs.

| Version | Serious bugs reported | Known bugs found | Sound changes refused | False findings per review | Verdict |
|---|---|---|---|---|---|
| **senior-code-reviewer, 20 changes** | | | | | |
| Plain session | 48 | 18 of 32 | 4 of 8 | 0.28 | level on bugs |
| Text in use | 45 | 19 of 32 | 1 of 8 | 0.25 | **kept** |
| Bug bar, 1,548 words | 32 | 16 of 32 | 1 of 8 | 0.20 | lost |
| Half length | 30 | 12 of 32 | 3 of 8 | 0.23 | lost |
| **reviewing-code, the same 20 changes** | | | | | |
| Plain session | 47 | 17 of 32 | 4 of 8 | 0.38 | for comparison |
| Text in use, four times | 88 | 38 of 64 | 2 of 16 | 0.24 | **kept** |
| Bug bar, four times | 79 | 32 of 64 | 5 of 16 | 0.29 | lost |
| **senior-code-reviewer, 8 large changes** | | | | | |
| Plain session | 31 | 7 of 12 | 4 of 4 | 0.13 | level |
| Text in use | 29 | 4 of 12 | 4 of 4 | 0 | **kept** |
| Bug bar, 1,548 words | 28 | 5 of 12 | 4 of 4 | 0.19 | level |
| Half length plus checklists, as steps | 27 | 7 of 12 | 2 of 4 | 0.13 | level |
| **senior-code-reviewer, all 28 changes** | | | | | |
| Text in use, one review | 34 to 38 | 11 to 13 of 22 | 2 to 4 of 6 | 0.11 to 0.21 | **kept** |
| Text in use, three reviews merged | 47; 48 | 15; 17 of 22 | 3; 4 of 6 | 0.21; 0.29 | for comparison, at three times the tokens |
| Three reviewers with one focus each, merged | 50; 54 | 17; 16 of 22 | 3; 2 of 6 | 0.18; 0.29 | beat one review, level with three merged; not used, at more than twice the tokens |
| A bug the code shows is a finding, not Unverified: 1,480 words, round 1 | 124, in use 107 | 42 of 66, in use 34 | 7 of 18, in use 10 | 0.19, in use 0.18 | won |
| The same 1,480 words, round 2 | 123, in use 116 | 44 of 66, in use 41 | 10 of 18, in use 10 | 0.17, in use 0.19 | did not win, dropped |

The split's second round and the 1,480-word text's first round were compared with the same three runs of
the text in use. The three focused reviewers were never run on the made-up cases. The 1,480-word text was level there: 54
serious bugs against 53, and 1 of 15 sound changes refused against none.

## Development skills

Each score is the share of a case's items met, from 0 to 1. One figure is the average over the cases, and
"then" separates two rounds.

| Skill and version | Score | Compared with | Verdict |
|---|---|---|---|
| managing-github, text in use[^github] | 0.981, 1.000, 1.000 by case | no skill 0.889, 0.900, 0.983 | better on two of three cases, in one round |
| engineering-performance, text in use[^perf] | 0.875, 0.917, 0.963 by case | no skill 0.812, 0.854, 0.926 | too close to call |
| naming-software-terms, 42% shorter[^naming] | 0.879, then 0.838 | text in use 0.887, 0.863; no skill 0.843, 0.881 | level, not adopted |
| managing-development-work, 20% shorter[^work] | 0.859 | text in use 0.855; no skill 0.806 | level, not adopted |
| managing-development-work, rare-case lines[^work] | 0.887 on four cases | text in use 0.854 | too close to call |
| debugging-code, rare-case line[^debugging] | 0.895, then 0.885 | text in use 0.912, 0.923 | no gain |
| testing-code, common-cases text[^testing] | 0.921 | text in use 0.938; no skill 0.933 | no gain, taken out |

## What the tests showed

- **A rule about what not to report can hide real bugs.** On four changes with a known bug,
  reviewing-code's text in use reported the bug in 11 of 16 reviews, and the bug-bar text in 5. The other
  11 bug-bar reviews all mention the bug, but call it optional or unverified, or leave it as a side note.
- **One try at fixing that did not hold up.** The text in use reported a known bug only in part
  22 of 110 times, mostly because it had filed the bug under Unverified. A new text told it to report any
  bug the code shows. That won round 1 but not round 2.
- **Reading a change three times finds more than reading it once.** Three focused reviewers found more
  serious bugs than one review, but three ordinary reviews nearly matched them. So most of the gain comes
  from the extra readings, not the focus.
- **One loose phrase can hide a bug.** "Input nobody sends" took the cents bug from 8 of 9 reviews to
  none. Cutting the phrase brought back 7, on the case that text was tuned on.[^senior264]
- **No new text for the four reviewers has won twice.** Two won round 1 and not round 2, so always run
  the second round.
- **Adding rules for missed cases did not work for senior-code-reviewer.** The bug filter added 332 words
  and raised false findings from 0.17 to 0.29 a review.[^filter]
- **Cutting senior-code-reviewer in half lost serious bugs.**[^senior264] Two skills lost a fifth and two
  fifths of their words and stayed level.[^work][^naming]
- **The four reviewers find about as many serious bugs as a plain session.** On made-up cases they make
  fewer false findings. On the 20 real changes, senior-code-reviewer made about as many, but refused fewer
  sound changes.
- **Some bugs got past both senior-code-reviewer and the plain session.** On the 20 changes, neither found
  four of the 16 known bugs. Both missed every bug where a change broke other code that reads the same
  data.
- **A step reported as done may not be done well.** On the large changes, the text written as steps
  usually left changed files out of its own list. It sometimes wrote "matches" beside the connection
  that held the bug.

## Still open

- How to get a reviewer to report every bug it has worked out. One wording has been tried.
- Whether any of this holds on Codex or Grok, which were not run.[^agents]
- Whether the real-change results hold for other owners' code, with more sound changes, and when the
  reviewer can run the tests.

[^arms]: [`ARMS`](../../bench/harness.py) names the three arms `none`, `old` and `new`.
[^model]: [`REVIEW_MODEL`](../../bench/harness.py) fixes the model for every arm, while the `model`
    key in [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) says `sonnet`.
[^key]: [2026-12-21.json](../../bench/results/code-quality-reviewer/2026-12-21.json) records the
    unsafe fix under `q13_key_error`.
[^folder]: [`review()`](../../bench/harness.py) gives each review's folder a random name and keeps the case
    and the arm in the record.
[^early]: [`has_report()`](../../bench/harness.py) looks for the report template's `## ` heading and
    passes a prompt that has none; `review()` sets the 300-character limit.
[^rejudged]: [2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json) gives the old
    arm's `noise_per_run` for the final round and, under `earlier_rounds`, for the two before it.
[^filter]: [2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json) records both
    arms under `agents.claude.arms`, and under `notes` why 2 refusals count and not 3.
[^bar]: [2026-12-21b.json](../../bench/results/senior-code-reviewer/2026-12-21b.json) states under `notes` the bar one
    round had to pass, written before any grade was opened.
[^senior]: [2026-12-21b.json](../../bench/results/senior-code-reviewer/2026-12-21b.json) gives, under `by_run`, the
    serious findings, refusals and false findings of the round of 240 reviews.
[^senior55]: [2026-12-21d.json](../../bench/results/senior-code-reviewer/2026-12-21d.json) gives the refusals and false findings
    on claude-sonnet-5-5.
[^quality55]: [2026-12-21.json](../../bench/results/code-quality-reviewer/2026-12-21.json) gives both texts on eight cases, on
    claude-sonnet-5-5.
[^senior264]: [2026-12-21c.json](../../bench/results/senior-code-reviewer/2026-12-21c.json) gives the counts of 264 reviews under `totals`, the
    cents bug under `s02_integer_cents`, and under `notes` the overlap with the round of 240.
[^dry]: [2026-12-21.json](../../bench/results/dry-simplicity-reviewer/2026-12-21.json) gives, under `by_run`, the counts
    of each run, and under `notes` the folder names and what a search for them in saved sessions found.
[^quality]: [2026-12-21b.json](../../bench/results/code-quality-reviewer/2026-12-21b.json) gives, under `by_run`, the
    counts of the first round, with the items left to another reviewer counted apart.
[^quality2]: [2026-12-21c.json](../../bench/results/code-quality-reviewer/2026-12-21c.json) gives the counts of the second
    round and sorts the true problems outside the keys.
[^auditor]: [2026-12-21b.json](../../bench/results/test-coverage-auditor/2026-12-21b.json) gives, under `by_run`, the
    serious gaps found and the false gaps charged to the well-tested project.
[^reviewing]: [2026-12-22b.json](../../bench/results/reviewing-code/2026-12-22b.json) gives both rounds by run, with the released
    text as `old` and the bug bar as `new`.
[^github]: [2026-12-22.json](../../bench/results/managing-github/2026-12-22.json) gives the scores by case and, under
    `notes`, the runs dropped because the stand-in lost piped input.
[^perf]: [2026-12-22.json](../../bench/results/engineering-performance/2026-12-22.json) gives the scores and spread by case.
[^naming]: [2026-12-21.json](../../bench/results/naming-software-terms/2026-12-21.json) gives both rounds, and their means
    under `notes`.
[^work]: [2026-12-22.json](../../bench/results/managing-development-work/2026-12-22.json) gives the scores by case, the lines
    tried, and the means under `notes`.
[^debugging]: [2026-12-21b.json](../../bench/results/debugging-code/2026-12-21b.json) gives the line tried and both rounds.
[^testing]: [2026-12-22.json](../../bench/results/testing-code/2026-12-22.json) gives the means, the spread and the
    rare-input item under `notes`.
[^agents]: [2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json) marks both as
    not run.
