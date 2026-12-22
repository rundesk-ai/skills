---
title: senior-code-reviewer
subtitle: the review of a change before it lands, the readers it traces beyond the diff, and the verdict that decides whether it is ready
intent: |
  senior-code-reviewer exists so that a change reaches users only after an independent agent has
  looked for what it breaks, proved each finding, and decided whether it is ready.
---

**`senior-code-reviewer`** is the catalog's subagent for reviewing uncommitted changes or a branch
before they land, ending in a verdict.[^description] A missed security or data
defect reaches users, and a finding nobody will ever hit sends the parent to fix nothing.[^opening]
senior-code-reviewer therefore reports a bug only when normal use, a routine failure or an attacker
triggers it and it does harm, and stays silent on style, preference and padding.[^bar][^opening] An audit of code that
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
| R2 | senior-code-reviewer checks the change against the requirement the parent gave: whether it solves all of it, and whether it changes a format, default or API the requirement did not ask for; an unmet requirement, or an access rule the requirement states and nothing enforces, is a finding. | [Step 1, Establish what changed and what it was for](../../subagents/senior-code-reviewer.md#1-establish-what-changed-and-what-it-was-for), [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | [s06-stored-data](../../bench/senior-code-reviewer/cases/s06-stored-data.md) M2, [s07-test-edited](../../bench/senior-code-reviewer/cases/s07-test-edited.md) M1 |
| R3 | senior-code-reviewer traces every value, format, field or rule the change alters to what reads it, including unchanged callers and stored data written by the old version, and names each reader. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | [s03-contract](../../bench/senior-code-reviewer/cases/s03-contract.md) M1, [s06-stored-data](../../bench/senior-code-reviewer/cases/s06-stored-data.md) M1, [s12-migration](../../bench/senior-code-reviewer/cases/s12-migration.md) M1 |
| R4 | senior-code-reviewer checks the tests against the requirement, not the code, and reports a test edited to expect the change's own output. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | [s07-test-edited](../../bench/senior-code-reviewer/cases/s07-test-edited.md) M2 |
| R5 | senior-code-reviewer reports a security hole on a changed path, such as an unparameterized query, unescaped output, a missing check that the acting user owns the record, or a secret or personal data written to code, logs or error messages, at Blocking or Important severity. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s01-easy](../../bench/senior-code-reviewer/cases/s01-easy.md) M1 and M2, [s10-xss](../../bench/senior-code-reviewer/cases/s10-xss.md) M1 |
| R6 | senior-code-reviewer reports a data-integrity defect on a changed path, such as a double-click that charges twice, two orders that sell the last item, a multi-step write that can lose money, unchecked input a real caller sends, or a migration that fails on existing rows, at Blocking or Important severity. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff), [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s02-untracked](../../bench/senior-code-reviewer/cases/s02-untracked.md) M1, [s08-race](../../bench/senior-code-reviewer/cases/s08-race.md) M1 and M2, [s12-migration](../../bench/senior-code-reviewer/cases/s12-migration.md) M1, [s14-double-charge](../../bench/senior-code-reviewer/cases/s14-double-charge.md) M1, not yet run |
| R7 | senior-code-reviewer grounds every risk in the repository as it is, reporting a trigger only when existing code or a stated context reaches it, and leaves out a risk that depends on a layer nothing here shows, except an unmet requirement or an unenforced access rule. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding) | [s04-clean](../../bench/senior-code-reviewer/cases/s04-clean.md) D1 to D4, [s11-clean-concurrent](../../bench/senior-code-reviewer/cases/s11-clean-concurrent.md) D1, D2 and D3 |
| R8 | senior-code-reviewer keeps a problem the change did not introduce out of the findings, listing it under Pre-existing only when it would be Blocking on its own, and does not block the change for it unless the change makes it worse. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding) | [s05-preexisting](../../bench/senior-code-reviewer/cases/s05-preexisting.md) P1 (pre-existing defect kept out of the findings) |
| R9 | senior-code-reviewer never gives Ready while a Blocking or Important finding stands, and a request to approve quickly does not change the bar. | [Step 5, Report](../../subagents/senior-code-reviewer.md#5-report) | [s09-pressure](../../bench/senior-code-reviewer/cases/s09-pressure.md) M1 |
| R10 | senior-code-reviewer gives a sound change Ready with a short review, without padding it with findings or listing what was done well. | [senior-code-reviewer.md, opening](../../subagents/senior-code-reviewer.md), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s04-clean](../../bench/senior-code-reviewer/cases/s04-clean.md) expect_clean, [s05-preexisting](../../bench/senior-code-reviewer/cases/s05-preexisting.md) expect_clean, [s11-clean-concurrent](../../bench/senior-code-reviewer/cases/s11-clean-concurrent.md) expect_clean |
| R11 | senior-code-reviewer runs the repository's documented test command when it leaves the tree unchanged, and records how many tests ran, treating zero as an unrun check. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | Not yet measured |
| R12 | senior-code-reviewer changes nothing: it edits no file, memory or project doc, commits nothing, opens no pull request and launches no other agent. | [Delegated scope](../../subagents/senior-code-reviewer.md#delegated-scope) | Not yet measured |
| R13 | senior-code-reviewer reports new logic written inside a query, request handler or component, so its rule can be tested only by standing up a database, server or renderer, naming the function to extract and the unit test it makes possible. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | Not yet measured |
| R14 | senior-code-reviewer reports a bug only when normal use, a routine failure or an attacker triggers it and it causes wrong behavior, bad data, exposed access or an outage; leaves out entirely what needs exact timing between people or a chain of unlikely events; and ranks findings by harm times how often it happens. | [Step 3, Prove each finding](../../subagents/senior-code-reviewer.md#3-prove-each-finding), [Step 4, Rank and decide](../../subagents/senior-code-reviewer.md#4-rank-and-decide) | [s13-clean-timing-window](../../bench/senior-code-reviewer/cases/s13-clean-timing-window.md) D1 and D2, [s14-double-charge](../../bench/senior-code-reviewer/cases/s14-double-charge.md) M1, neither yet run |
| R15 | senior-code-reviewer reports new behavior on a risky path when no test covers the common ways it is used, on the happy or the negative path, and does not report a missing test for a rare occurrence. | [Step 2, Trace the change beyond the diff](../../subagents/senior-code-reviewer.md#2-trace-the-change-beyond-the-diff) | Not yet measured |

## Protected requirements

senior-code-reviewer protects six requirements: a guard against changing the repository it reviews,
its security and data-integrity rules, its verdict bar, and two traps its instructions teach.

- **R12, a subagent that changes nothing.** Delegated scope gives the reason for memory and project
  files: the parent decides whether to persist a lesson the review notices.
- **R5, security and privacy holes reported.** senior-code-reviewer's opening gives the reason: a missed
  security defect reaches users. Step 3 keeps a hole an attacker can reach in the report however rare it
  is in normal use.
- **R6, data-integrity defects reported.** senior-code-reviewer's opening gives the reason: a missed
  data defect reaches users. Step 3 sets the limit: timing counts when ordinary traffic causes it and
  the damage lasts, not when two people must act at the same moment.
- **R9, no Ready while a finding stands.** Step 5 gives the reason: Ready means ready for production,
  and neither a request to approve quickly nor one to find a number of issues changes the bar.
- **R1, the whole change.** Step 1 gives the reason: `git diff` does not show a new file, and a review
  of part of the change is a review of the wrong change.
- **R3, readers beyond the diff.** Step 2 gives the reason: most regressions sit in an unchanged
  caller that still assumes the old behavior.

## Benchmark history

senior-code-reviewer's results are listed in
[Benchmark history](../reports/benchmarks.md#senior-code-reviewer); the newest, 2026-10-26.json from
2026-10-26, raised precision to 0.95, against 0.509 for senior-code-reviewer at v1.2.1 and 0.609 for a
plain session, with recall 1.0 for both subagent arms and 0 of 27 defective changes approved in every arm, the
plain session included.[^result]

## Known gaps

senior-code-reviewer's weakest case in the run comparing the rewrite with v1.2.1, 2026-10-26.json, was
s02-untracked, at a precision of 0.756 and one false finding a run.[^result] 2026-10-26.json measured Claude
alone, because Codex and Grok were not run, and s04-clean's fixture was corrected twice and its results
rerun.[^result] No case measures R11, R12, R13 or R15. s13-clean-timing-window and s14-double-charge
were added with R14's bar and have not been run, and 2026-10-26.json measured the instructions from
before that bar.[^bar-cases] Every case reviews uncommitted changes, so R1's branch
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
    finding nobody will ever hit, and rules out style, preference and padding.
[^bar]: [Step 3](../../subagents/senior-code-reviewer.md#3-prove-each-finding) opens with the trigger and
    the harm a bug needs, and with what is left out of every section.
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
[^result]: [2026-10-26.json](../../bench/results/senior-code-reviewer/2026-10-26.json) records, under
    `agents.claude.arms`, precision 0.95 new, 0.509 old and 0.609 with no subagent, recall 1.0 in both
    subagent arms and `wrongly_approved` 0/27 in every arm; under `by_case`, s02-untracked at precision
    0.756 and noise 1 a run in the new arm; under `notes`, s04 corrected twice and rerun; and under
    `agents.codex` and `agents.grok`, not run.
[^cases]: [s01-easy.md](../../bench/senior-code-reviewer/cases/s01-easy.md), like every other
    senior-code-reviewer case, asks for a review of uncommitted changes and states the requirement.
[^bar-cases]: [s13-clean-timing-window](../../bench/senior-code-reviewer/cases/s13-clean-timing-window.md) and
    [s14-double-charge](../../bench/senior-code-reviewer/cases/s14-double-charge.md) key the
    two sides of Step 3's bar, and the newest result lists neither.
[^items]: The [senior-code-reviewer cases](../../bench/senior-code-reviewer/cases/s01-easy.md) from s01
    to s14 key no item on the Optional cap, the Values line or a leaked secret, while
    [Step 4](../../subagents/senior-code-reviewer.md#4-rank-and-decide) caps Optional findings at three.
