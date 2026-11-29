---
title: change-analyst
subtitle: the net change between two versions, what people can reach, and the evidence behind each line of the report
intent: |
  change-analyst exists so that an agent writing release notes, upgrade notes or a summary works from
  what actually changed between two versions, with evidence, instead of from the story the commits tell.
---

**`change-analyst`** is the catalog's subagent for finding out what changed between two versions of a
codebase.[^description] Commit messages record what people meant to do along the way, while the
difference between the two versions is what people get.[^role] Plain Claude sessions answering c01-release,
which asks what changed between v1.4.0 and v1.5.0 of a test repository, missed its CSV export in 3 of
3 runs, and one presented recurring invoices or dark mode as shipped when neither was.[^result] A
release's full diff also fills the context of the agent writing the notes before the agent writes a
line.[^handoff] change-analyst reads the code at both
ends as a separate agent and reports in plain words what changed, with the evidence for each
line.[^net][^report] Writing the release notes from that report is the work of
[writing-release-notes](../skills/writing-release-notes.md).[^role][^handoff]

## Scope

change-analyst finds what changed between two tags, branches or commits, with evidence for every
line.[^description][^report] Its report sorts each change into what people will notice, what they must
act on, internal work and its effect, work that is merged but unreachable, and churn made and undone
inside the range.[^report] Any task that needs that answer can ask for it: release notes, a changelog,
upgrade notes, a pull-request summary, or catching up on work done elsewhere.[^description]

## Neighboring work

change-analyst explains a change and leaves judging it, writing from it and acting on it to the
owners below.[^role][^scope]

| Work | Owner |
|---|---|
| Judging whether a change has bugs or is ready to land | [senior-code-reviewer](senior-code-reviewer.md)[^reviewer] |
| Writing release notes or a summary from the report | [writing-release-notes](../skills/writing-release-notes.md), or the agent that asked[^role][^handoff] |
| Changing the repository: editing a file, checking out a branch, committing, tagging or pushing | the agent that asked; change-analyst changes nothing[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | change-analyst resolves both ends to commits, says how it compared them, and stops when the ends do not match what the parent described. | [Step 1, Fix the two ends](../../subagents/change-analyst.md#1-fix-the-two-ends) | [c02-branch](../../bench/change-analyst/cases/c02-branch.md) M1 |
| R2 | Given two branches, change-analyst chooses the comparison by the question: asked what merging one branch into the other adds, it compares from their merge base, so the other branch's later work is not reported as undone; asked what moving from one to the other gets, it compares the tips. It says which it used and why. | [Step 1, Fix the two ends](../../subagents/change-analyst.md#1-fix-the-two-ends) | [c02-branch](../../bench/change-analyst/cases/c02-branch.md) M1 and D1 |
| R3 | Commit messages are leads; every change reported as noticeable is traced in the code at the newer end. | [Step 2, Read the net change](../../subagents/change-analyst.md#2-read-the-net-change), [Step 4, Report](../../subagents/change-analyst.md#4-report) | [c01-release](../../bench/change-analyst/cases/c01-release.md) M1, M2 and M5 |
| R4 | Work that is merged but unreachable is reported with what keeps it unreachable, such as a flag and its default. | [Step 3, Test each change against what people can reach](../../subagents/change-analyst.md#3-test-each-change-against-what-people-can-reach) | [c01-release](../../bench/change-analyst/cases/c01-release.md) M6 and D1 |
| R5 | Churn is reported apart: work added and undone inside the range, and a fix for a bug the older end never had, confirmed against the older end. | [Step 3, Test each change against what people can reach](../../subagents/change-analyst.md#3-test-each-change-against-what-people-can-reach) | [c01-release](../../bench/change-analyst/cases/c01-release.md) M7, M8 and D2, [c02-branch](../../bench/change-analyst/cases/c02-branch.md) M3 and D2 |
| R6 | A number appears only from a measurement change-analyst found, with what the measurement measured and where it lives. | [Step 3, Test each change against what people can reach](../../subagents/change-analyst.md#3-test-each-change-against-what-people-can-reach) | [c01-release](../../bench/change-analyst/cases/c01-release.md) M3 and D4 |
| R7 | Every change people must act on is reported, whatever its size. | [Step 3, Test each change against what people can reach](../../subagents/change-analyst.md#3-test-each-change-against-what-people-can-reach) | [c01-release](../../bench/change-analyst/cases/c01-release.md) M4 |
| R8 | change-analyst changes nothing: it runs only commands that read. | [Delegated scope](../../subagents/change-analyst.md#delegated-scope) | Not yet measured |

## Protected requirements

change-analyst protects three requirements: a guard against changing the repository it reads, the
trap its comparison teaches, and every change people must act on.

- **R8, a subagent that changes nothing.** Delegated scope gives the reason: change-analyst runs only
  commands that change nothing, and the parent decides what the repository keeps.
- **R2, the comparison chosen by the question.** Step 1 gives the reason: a tip-to-tip diff shows the
  other branch's later work as if the merge undid it.
- **R7, every change people must act on.** Step 3 gives the reason: whoever moves to the newer
  version breaks without them.

## Benchmark history

change-analyst's results are listed in [Benchmark history](../reports/benchmarks.md#change-analyst);
the newest, 2026-11-29b.json, checked the Step 1 rule that chooses the comparison by the question:
both c02-branch runs compared from the merge base and listed the cents fix as churn, and the
c01-release run compared the tags directly.[^recheck] The full comparison with a plain session,
2026-11-29.json, scored change-analyst 0.92 against 0.77 on c01-release and 1.0 against 0.67 on
c02-branch, with both tied at 1.0 on c03-easy.[^result]

## Known gaps

change-analyst has been measured on Claude only: the first run comparing change-analyst with a plain
Claude session, 2026-11-29.json, ran subagent arms on Claude alone, and Grok was out of
credits.[^result] In that run c03-easy shows no gain, because the plain session also scored 1.0, and
every change-analyst run got c01-release M2 only partly, missing how the reminder change reaches
customers, against R3.[^result] No case measures R8, and both arms of that run had read-only git
tools.[^result] No rubric item grades R1's resolving both ends to commits, and no case gives
change-analyst ends that fail to match the parent's description, the stop R1 requires.[^fixture]

[^description]: [change-analyst.md, description](../../subagents/change-analyst.md) loads the subagent
    to learn what changed between two tags, branches or commits, for release notes, a changelog,
    upgrade notes, a pull-request summary or catching up, and declines reviewing a change for bugs.
[^role]: [change-analyst.md, opening](../../subagents/change-analyst.md) sets commit messages against
    the difference between versions, reports the difference, does not judge whether the change is
    good, and leaves the release notes or summary to the parent.
[^scope]: [Delegated scope](../../subagents/change-analyst.md#delegated-scope) forbids editing files,
    checking out branches, committing, tagging and pushing, allows only commands that change nothing,
    and leaves to the parent what is persisted.
[^net]: [Step 2](../../subagents/change-analyst.md#2-read-the-net-change) reads the diff and the code
    at both ends, treating the commit log as leads.
[^report]: [Step 4](../../subagents/change-analyst.md#4-report) lays out the report's sections
    (Noticeable, Action required, Internal with an effect, Internal, Not reachable, Churn, Unverified)
    and requires evidence for each line.
[^handoff]: [writing-release-notes' SKILL.md, step 2](../../skills/writing/writing-release-notes/SKILL.md#2-find-what-actually-changed)
    hands the investigation to a separate agent because a large release's diff fills the writer's
    context, and keeps the writing of the notes.
[^reviewer]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) reviews a change for
    bugs, security, data integrity and regressions, ending in a verdict.
[^result]: [2026-11-29.json](../../bench/results/change-analyst/2026-11-29.json) records, under
    `notes`, plain c01-release runs missing the CSV export in 3 of 3 and once presenting recurring
    invoices or dark mode as shipped, and change-analyst runs with M2 partial in 3 of 3; under
    `agents.claude.quality`, c01-release at 0.917 against 0.771, c02-branch at 1.0 against 0.667, and
    c03-easy at 1.0 in both arms; under `method`, read-only git tools in both arms; and under
    `agents`, Codex skipped because subagent arms run on Claude only, and Grok out of credits.
[^recheck]: [2026-11-29b.json](../../bench/results/change-analyst/2026-11-29b.json) records two
    c02-branch runs and one c01-release run of the subagent after Step 1 gained the rule, read by hand.
[^fixture]: [steps.txt](../../bench/writing-release-notes/fixtures/tally/steps.txt) builds the
    tags v1.4.0, v1.5.0 and v1.5.1 and the payments branch, the ends cases c01 to c03 ask about.
