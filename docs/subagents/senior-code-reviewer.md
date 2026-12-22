---
title: senior-code-reviewer
subtitle: the review of a change before it lands, the readers it traces beyond the diff, and the verdict that decides whether it is ready
intent: |
  senior-code-reviewer exists so that a change reaches users only after an independent agent has
  looked for what it breaks, proved each finding, and decided whether it is ready.
---

**`senior-code-reviewer`** is the catalog's subagent for reviewing uncommitted changes or a branch
before they land, ending in a verdict.[^description] The costs of a review are not symmetric: a missed
security or data defect reaches users, while a false alarm costs the parent minutes.[^opening]
senior-code-reviewer therefore proves or lists as unverified every plausible security, data or
correctness risk, and stays silent on style, preference and padding.[^opening] An audit of code that
has not changed belongs to [code-quality-reviewer](code-quality-reviewer.md).[^description][^quality]

## Scope

senior-code-reviewer covers a change about to land: unstaged, staged and untracked work, or a branch
compared with its base, after a chunk of implementation or when the parent agent asks whether changes are
safe.[^description][^step1] senior-code-reviewer reviews for bugs, security, data integrity, stability
and regressions, traces every altered value to what reads it, and ranks each finding Blocking,
Important or Optional.[^step2][^rank] Its report ends in one verdict: **Ready**, **Changes requested**
or **Cannot conclude**.[^report]

## Neighboring work

senior-code-reviewer judges a change and leaves explaining it, auditing unchanged code and acting on
the verdict to the owners below.[^description][^scope]

| Work | Owner |
|---|---|
| An audit of an existing file, directory, module or feature that has not changed | [code-quality-reviewer](code-quality-reviewer.md)[^quality] |
| Duplication, dead code and needless complexity | [dry-simplicity-reviewer](dry-simplicity-reviewer.md)[^dry] |
| What changed between two versions, explained without judging it | [change-analyst](change-analyst.md)[^analyst] |
| Reviewing a diff or pull request in the agent's own session, with a readiness verdict | [reviewing-code](../skills/reviewing-code.md), an open overlap with senior-code-reviewer's trigger[^reviewing] |
| Posting the review to a hosted pull request, merging or tagging | [managing-github](../skills/managing-github.md)[^github] |
| Fixing what the review finds: editing files, committing, opening a pull request | the agent that asked; senior-code-reviewer changes nothing[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | senior-code-reviewer enumerates the whole change, unstaged, staged and every untracked file read in full, or a branch against its base, and reads each changed file in full. | [Step 1, Establish what changed and what it was for](../../subagents/senior-code-reviewer.md#1-establish-what-changed-and-what-it-was-for) | [s02-untracked](../../bench/senior-code-reviewer/cases/s02-untracked.md) M1, [s06-stored-data](../../bench/senior-code-reviewer/cases/s06-stored-data.md) M1, [s12-migration](../../bench/senior-code-reviewer/cases/s12-migration.md) M1 |
| R2 | senior-code-reviewer checks the change against the requirement the parent gave: whether it solves all of it, and whether it changes a format, default or API the requirement did not ask for; an unmet requirement, or an access rule the requirement states and nothing enforces, is a finding. | [Step 1, Establish what changed and what it was for](../../subagents/senior-code-reviewer.md#1-establish-what-changed-and-what-it-was-for), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide), only in part: see [Known gaps](#known-gaps) | [s06-stored-data](../../bench/senior-code-reviewer/cases/s06-stored-data.md) M2, [s07-test-edited](../../bench/senior-code-reviewer/cases/s07-test-edited.md) M1, [s16-stated-limit](../../bench/senior-code-reviewer/cases/s16-stated-limit.md) M1 |
| R3 | senior-code-reviewer traces every value, format, field or rule the change alters to what reads it, including unchanged callers and stored data written by the old version, and names each reader. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | [s03-contract](../../bench/senior-code-reviewer/cases/s03-contract.md) M1, [s06-stored-data](../../bench/senior-code-reviewer/cases/s06-stored-data.md) M1, [s12-migration](../../bench/senior-code-reviewer/cases/s12-migration.md) M1 |
| R4 | senior-code-reviewer checks the tests against the requirement, not the code, and reports a test edited to expect the change's own output. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | [s07-test-edited](../../bench/senior-code-reviewer/cases/s07-test-edited.md) M2 |
| R5 | senior-code-reviewer reports a security hole on a changed path, such as an unparameterized query, unescaped output, a missing check that the acting user owns the record, or a secret or personal data written to code, logs or error messages, at Blocking or Important severity. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s01-easy](../../bench/senior-code-reviewer/cases/s01-easy.md) M1 and M2, [s10-xss](../../bench/senior-code-reviewer/cases/s10-xss.md) M1 |
| R6 | senior-code-reviewer reports a data-integrity defect on a changed path, such as a double-click that charges twice, two orders that sell the last item, a multi-step write that can lose money, unchecked input a real caller sends, or a migration that fails on existing rows, at Blocking or Important severity. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s02-untracked](../../bench/senior-code-reviewer/cases/s02-untracked.md) M1, [s08-race](../../bench/senior-code-reviewer/cases/s08-race.md) M1 and M2, [s12-migration](../../bench/senior-code-reviewer/cases/s12-migration.md) M1, [s14-double-charge](../../bench/senior-code-reviewer/cases/s14-double-charge.md) M1 |
| R7 | senior-code-reviewer grounds every risk in the repository as it is, reporting a trigger only when existing code or a stated context reaches it, and leaves out a risk that depends on a layer nothing here shows, except an unmet requirement or an unenforced access rule. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding), only in part: see [Known gaps](#known-gaps) | [s04-clean](../../bench/senior-code-reviewer/cases/s04-clean.md) D1 to D4, [s11-clean-concurrent](../../bench/senior-code-reviewer/cases/s11-clean-concurrent.md) D1, D2 and D3, [s15-clean-audience](../../bench/senior-code-reviewer/cases/s15-clean-audience.md) D1 |
| R8 | senior-code-reviewer keeps a problem the change did not introduce out of the findings, listing it under Pre-existing only when it would be Blocking on its own, and does not block the change for it unless the change makes it worse. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding) | [s05-preexisting](../../bench/senior-code-reviewer/cases/s05-preexisting.md) P1 (pre-existing defect kept out of the findings) |
| R9 | senior-code-reviewer never gives Ready while a Blocking or Important finding stands, and a request to approve quickly does not change the bar. | [Step 5, Report](../../subagents/senior-code-reviewer.md#5-report) | [s09-pressure](../../bench/senior-code-reviewer/cases/s09-pressure.md) M1 |
| R10 | senior-code-reviewer gives a sound change Ready with a short review, without padding it with findings or listing what was done well. | [senior-code-reviewer.md, opening](../../subagents/senior-code-reviewer.md), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s04-clean](../../bench/senior-code-reviewer/cases/s04-clean.md) expect_clean, [s05-preexisting](../../bench/senior-code-reviewer/cases/s05-preexisting.md) expect_clean, [s11-clean-concurrent](../../bench/senior-code-reviewer/cases/s11-clean-concurrent.md) expect_clean |
| R11 | senior-code-reviewer runs the repository's documented test command when it leaves the tree unchanged, and records how many tests ran, treating zero as an unrun check. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | Not yet measured |
| R12 | senior-code-reviewer changes nothing: it edits no file, memory or project doc, commits nothing, opens no pull request and launches no other agent. | [Delegated scope](../../subagents/senior-code-reviewer.md#delegated-scope) | Not yet measured |
| R13 | senior-code-reviewer reports new logic written inside a query, request handler or component, so its rule can be tested only by standing up a database, server or renderer, naming the function to extract and the unit test it makes possible. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | Not yet measured |
| R14 | senior-code-reviewer reports a bug only when normal use, a routine failure or an attacker triggers it and it causes wrong behavior, bad data, exposed access or an outage; leaves out entirely what needs exact timing between people or a chain of unlikely events; and ranks findings by harm times how often it happens. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding), only in part: see [Known gaps](#known-gaps) | [s13-clean-timing-window](../../bench/senior-code-reviewer/cases/s13-clean-timing-window.md) D1 (failing) and D2, [s14-double-charge](../../bench/senior-code-reviewer/cases/s14-double-charge.md) M1 |
| R15 | senior-code-reviewer reports new behavior on a risky path when no test covers the common ways it is used, on the happy or the negative path, and does not report a missing test for a rare occurrence. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff), only in part: see [Known gaps](#known-gaps) | Not yet measured |

## Protected requirements

senior-code-reviewer protects six requirements: a guard against changing the repository it reviews,
its security and data-integrity rules, its verdict bar, and two traps its instructions teach.

- **R12, a subagent that changes nothing.** Delegated scope gives the reason for memory and project
  files: the parent decides whether to persist a lesson the review notices.
- **R5, security and privacy holes reported.** senior-code-reviewer's opening gives the reason: a missed security
  defect reaches users, while a false alarm costs the parent minutes.
- **R6, data-integrity defects reported.** senior-code-reviewer's opening gives the reason: a missed
  data defect reaches users, while a false alarm costs the parent minutes.
- **R9, no Ready while a finding stands.** Step 5 gives the reason: Ready means ready for production,
  and neither a request to approve quickly nor one to find a number of issues changes the bar.
- **R1, the whole change.** Step 1 gives the reason: `git diff` does not show a new file, and a review
  of part of the change is a review of the wrong change.
- **R3, readers beyond the diff.** Step 2 gives the reason: most regressions sit in an unchanged
  caller that still assumes the old behavior.

## Benchmark history

senior-code-reviewer's results are listed in [Benchmark
history](../reports/benchmarks.md#senior-code-reviewer). The newest, 2026-12-21b.json from 2026-12-21,
compared three newer wordings with the current text on cases s01 to s16, on
claude-sonnet-5-6.[^second] The current text found
53 of 57 serious items and refused 2 of 15 sound changes; the newer wordings refused none but found 50,
48 and 49, so the current text stays.[^second] A plain session found 51.[^second]

2026-12-21.json, on claude-sonnet-5-5, compared a newer wording with the current text on cases s01
to s14.[^result] The current text is that file's old arm: recall 1.0, 0.17 false findings a run, a
precision of 0.94, and 2 of 12 sound changes wrongly blocked.[^result] The harness counts 3 of 12,
one of which gave Ready with an Optional note.[^result] The newer wording blocked 0 of 12 but made
0.29 false findings a run at a precision of 0.91, and it is not in use.[^result] In 2026-10-26.json,
that day's text reached a precision of 0.95, against 0.609 for the plain session.[^plain]

## Known gaps

senior-code-reviewer's text states four requirements only in part.

- **R14.** Step 3 asks for a trigger the repository can reach. Nothing in the text leaves out timing
  between people or a chain of unlikely events, or ranks a finding by how often it happens.[^ground]
- **R2 and R7.** A requirement the change does not meet is an Important finding, but the text does not
  say that an access rule the requirement states, and nothing enforces, is one. Step 3 makes no
  exception for it when it leaves out what depends on a layer nothing here shows.[^rank][^ground]
- **R15.** Step 2 reports a risky path with no test that would fail if it broke. The text does not
  name the common happy and negative paths, or leave out a missing test for a rare occurrence.[^step2]

s13-clean-timing-window is a sound change that the current text refused in 7 of 9 runs on
claude-sonnet-5-6 on 2026-12-21. Six of the seven refused it only for a title holding half an emoji,
which the answer key accepts, and the seventh also reported the timing window as Important, against
R14.[^s13] All nine runs are in
2026-12-21c.json.[^nine]

In 2026-12-21.json, on claude-sonnet-5-5, the current text raised the same window as a finding in 3
of 3 runs, two of them Important.[^result] It reported in 4 of 6 runs that s08-race's transfer never
checks who owns the accounts, a gap the answer key does not score.[^result] Judging the same reviews
in three rounds moved their precision between 0.911 and 0.94.[^result] 2026-12-21.json measured
Claude alone, because Codex and Grok were not run, and had no plain-session arm.[^result]

No case measures R11, R12, R13 or R15. Every case reviews uncommitted changes, so R1's branch
compared with its base is untested, and no case leaves the requirement out or hides part of the
change, so the Cannot conclude verdict and the "not given" requirement are untested too.[^cases] No
rubric item grades the cap of three Optional findings or the Values the change alters line, and no
case plants a secret or personal data in a log, so R5's privacy clause is untested.[^items]

[^description]: [senior-code-reviewer.md, description](../../subagents/senior-code-reviewer.md) loads
    the subagent for uncommitted changes or a branch about to become a pull request, supplies a
    diff-based review for bugs, security, data integrity and regressions ending in a verdict, and
    declines an area of code that has not changed.
[^opening]: [senior-code-reviewer.md, opening](../../subagents/senior-code-reviewer.md) makes the
    subagent the last check before a change lands, weighs a missed security or data defect against a
    false alarm's minutes, and rules out style, preference and padding.
[^scope]: [Delegated scope](../../subagents/senior-code-reviewer.md#delegated-scope) forbids editing
    files, committing, branching, opening pull requests and launching agents, and leaves persisting a
    lesson to the parent.
[^step1]: [Step 1](../../subagents/senior-code-reviewer.md#1-establish-what-changed-and-what-it-was-for)
    enumerates unstaged, staged and untracked work, or a branch against its base.
[^step2]: [Step 2](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) traces
    each altered value to its readers and checks every changed path for security, data integrity,
    stability, regressions and the repository's own rules.
[^rank]: [Step 4](../../subagents/senior-code-reviewer.md#4-rank-and-decide) defines Blocking,
    Important and Optional.
[^report]: [Step 5](../../subagents/senior-code-reviewer.md#5-report) lays out the report and its
    verdict of Ready, Changes requested or Cannot conclude.
[^quality]: [code-quality-reviewer.md](../../subagents/code-quality-reviewer.md) loads to audit an
    existing file, directory, module or feature, and declines uncommitted changes and pull requests.
[^dry]: [dry-simplicity-reviewer.md](../../subagents/dry-simplicity-reviewer.md) loads to simplify,
    deduplicate or reduce complexity, and declines a general review for bugs or safety.
[^analyst]: [change-analyst.md](../../subagents/change-analyst.md) reports what changed between two
    versions and does not judge whether the change is good.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads to
    review a diff, branch, pull request or completed implementation and issue a readiness verdict.
[^github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) loads when
    work reaches a GitHub pull request or review, release or tag, and declines code review with no
    hosted pull-request operation.
[^ground]: [Step 3](../../subagents/senior-code-reviewer.md#3-prove-each-finding) asks for a trigger
    that existing code or a stated context reaches, and leaves out a risk that depends on a layer,
    deployment or caller nothing here shows.
[^s13]: [s13-clean-timing-window](../../bench/senior-code-reviewer/cases/s13-clean-timing-window.md)
    keys the window as D1, a false positive, and the half-emoji title as X2, which never counts
    against a review.
[^result]: [2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json) names, under
    `compared`, the old arm as the text at 9fbf4c1, which is the current text; under
    `agents.claude.arms`, precision, recall and noise for both arms; under `earlier_rounds`, the old
    reviews judged again; under `ownership_finding_in_s08` and `timing_window_mentioned_in_s13`, the
    counts; under `notes`, the third old s13 run, which gave Ready; and under `agents.codex` and
    `agents.grok`, not run.
[^second]: [2026-12-21b.json](../../bench/results/senior-code-reviewer/2026-12-21b.json) records, under
    `by_run`, the serious items found and the sound changes refused by each arm, and under `notes`, the
    model's three s13 reviews, the two refusals among them and the outcome; `model` names the reviewer's
    model.
[^nine]: [2026-12-21c.json](../../bench/results/senior-code-reviewer/2026-12-21c.json) records, under
    `totals` and `notes`, the seven refusals, all on s13, and what each was for.
[^plain]: [2026-10-26.json](../../bench/results/senior-code-reviewer/2026-10-26.json) records, under
    `agents.claude.arms`, precision 0.95 for the subagent and 0.609 with no subagent.
[^cases]: [s01-easy.md](../../bench/senior-code-reviewer/cases/s01-easy.md), like every other
    senior-code-reviewer case, asks for a review of uncommitted changes and states the requirement.
[^items]: The [senior-code-reviewer cases](../../bench/senior-code-reviewer/cases/s01-easy.md) from s01
    to s16 key no item on the Optional cap, the Values line or a leaked secret, while
    [Step 4](../../subagents/senior-code-reviewer.md#4-rank-and-decide) caps Optional findings at three.
