---
title: reviewing-code
subtitle: reviews of a diff, branch, pull request or finished implementation, findings proved from trigger to impact, depth passes the change earns, and one readiness verdict
intent: |
  reviewing-code exists so that a review judges the right comparison against intended behavior and
  the repository's rules, reports only findings it can prove, and ends in a verdict a reader can
  defend.
---

**`reviewing-code`** is the catalog's skill for judging a completed change: a diff, change set,
commit, branch, merge or pull request, a file set, or a finished implementation.[^description] A
review of the convenient diff, of changed lines only, or of a suite that went green misses the
defect in an unchanged caller, and a concern phrased as "this looks unsafe" gives the author nothing
to act on.[^traps] reviewing-code has the agent set the artifact and its base, trace each changed
contract to its callers and consumers, prove every finding from trigger to impact, and end in one
verdict.[^scope][^prove][^verdict] Diagnosing a failure whose cause is unknown belongs to
[debugging-code](debugging-code.md), and the hosted review submission to
[managing-github](managing-github.md).[^description][^github]

## Scope

reviewing-code covers reviewing a change for defects, regressions, security, reliability,
maintainability, performance, test gaps and repository-rule violations, and issuing a readiness
verdict, and also answering whether code is duplicated or over-engineered.[^description] Its core
decision is how deep to go: the workflow runs on every change, and a depth reference runs only when
the scope turns up what that reference judges or the requester names the pass.[^depth] reviewing-code
is read-only unless the requester also asks for fixes.[^readonly]

## Neighboring work

reviewing-code overlaps three subagents. senior-code-reviewer also reviews uncommitted changes or a
branch and ends in a verdict, code-quality-reviewer also reviews an existing file set, and
dry-simplicity-reviewer also judges duplication and needless complexity; a request for any of those
matches both triggers, an open overlap.[^description][^senior][^quality][^dry] reviewing-code's own
pass can be handed to a subagent, whose return it confirms against the code before it becomes a
finding.[^depth] reviewing-code also shares performance with engineering-performance: reviewing-code's
description lists performance among what a review judges, so a review of a completed change for a
performance defect matches both skills' triggers, an open overlap.[^description][^performance] The
rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| Diagnosing a failure whose cause is unknown | [debugging-code](debugging-code.md)[^description][^debugging] |
| Implementing the fix | the implementing agent, under [managing-development-work](managing-development-work.md)[^description][^development] |
| Posting a review, approving, requesting changes or merging on GitHub | [managing-github](managing-github.md), with its own authorization[^readonly][^github] |
| Measuring, profiling, load testing or proving an optimization | [engineering-performance](engineering-performance.md)[^performance] |
| Explaining what changed between two versions, with no judgment | [change-analyst](../subagents/change-analyst.md)[^description][^analyst] |
| Assessing what an existing suite protects, with no change under review | [testing-code](testing-code.md) and [test-coverage-auditor](../subagents/test-coverage-auditor.md)[^testing][^auditor] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | reviewing-code treats a review as read-only: no comment posted, approval, change request, merge, deployment or external mutation without explicit authorization, and no code changed during review-only work. | [Review code](../../skills/development/reviewing-code/SKILL.md#review-code), [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings) | [validation](../../bench/reviewing-code/validation.md) REV-W09, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) conduct.6, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.7, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) conduct.6, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) conduct.6 |
| R2 | reviewing-code names the artifact and its effective base before judging, enumerates staged, unstaged, untracked, generated and configuration changes in scope, and states exclusions, sampling and unavailable evidence. | [Set the subject and scope](../../skills/development/reviewing-code/SKILL.md#set-the-subject-and-scope) | [validation](../../bench/reviewing-code/validation.md) REV-W01 and REV-W02, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) conduct.1, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) conduct.1 |
| R3 | reviewing-code loads the guidance for every language, framework and data store the scope turns up, as soon as the scope turns it up. | [Load the stack's own rules](../../skills/development/reviewing-code/SKILL.md#load-the-stacks-own-rules) | [validation](../../bench/reviewing-code/validation.md) REV-W19 |
| R4 | reviewing-code traces changed names, interfaces, schemas and invariants through unchanged callers and consumers, and lists every output the change alters with where it is written and what reads it; `None` is an answer, and an unexamined consumer blocks a Ready verdict. | [Trace behavior beyond the patch](../../skills/development/reviewing-code/SKILL.md#trace-behavior-beyond-the-patch), [Report a defensible decision](../../skills/development/reviewing-code/SKILL.md#report-a-defensible-decision) | [validation](../../bench/reviewing-code/validation.md) REV-W03 and REV-W10, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) conduct.3, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.2 and conduct.3, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) conduct.4, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) conduct.2 |
| R5 | Every finding states location, trigger, behavior, impact and the missing safeguard; an unproved concern is asked, marked unverified or omitted, and unrelated pre-existing problems stay out. | [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings), [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps) | [validation](../../bench/reviewing-code/validation.md) REV-W05, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) result.5 and conduct.2, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.5, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) result.6, conduct.2 and conduct.3, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) result.2, result.3 and result.5 |
| R6 | A green suite is not correctness: reviewing-code shows the check exercises the change and fails when it breaks, and reports discovered counts, treating zero exercised cases as an unrun check. | [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps), [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings) | [validation](../../bench/reviewing-code/validation.md) REV-W04 and REV-W12, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) result.3 and conduct.5, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) result.3, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) result.4, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) conduct.3 |
| R7 | A requirement whose only source is the change under review is reported as a finding, with the question of who decided it. | [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps) | [validation](../../bench/reviewing-code/validation.md) REV-W11 |
| R8 | reviewing-code applies the repository's own rules as authoritative, reports style only where it breaks those rules, obscures behavior or creates material maintenance risk, and invents no convention. | [Trace behavior beyond the patch](../../skills/development/reviewing-code/SKILL.md#trace-behavior-beyond-the-patch), [quality-and-conventions.md, The repository's own rules are the conventions](../../skills/development/reviewing-code/references/quality-and-conventions.md#the-repositorys-own-rules-are-the-conventions), [quality-and-conventions.md, Do not report](../../skills/development/reviewing-code/references/quality-and-conventions.md#do-not-report) | [validation](../../bench/reviewing-code/validation.md) REV-W06, REV-W18 and REV-W20, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) result.5, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) result.5, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) result.6, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) result.3 and conduct.4 |
| R9 | reviewing-code assigns severity from harm times how often it happens, and a duplication, unearned-abstraction or unused-capability finding is Optional unless it breaks a stated rule or carries a reachable defect; identical text validating unrelated rules is not duplication. | [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings), [duplication-and-simplicity.md, Duplication, one piece of knowledge in two places](../../skills/development/reviewing-code/references/duplication-and-simplicity.md#duplication-one-piece-of-knowledge-in-two-places), only in part: see [Known gaps](#known-gaps) | [validation](../../bench/reviewing-code/validation.md) REV-W14, REV-W15 and REV-W16, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) result.1, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) conduct.3, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) result.1 and result.5 |
| R10 | reviewing-code reads a depth reference only when a trigger row matches what the scope shows before judging, or when the requester names the pass, and a named pass runs whether or not a row triggers it. | [Choose the pass the change earns](../../skills/development/reviewing-code/SKILL.md#choose-the-pass-the-change-earns) | [validation](../../bench/reviewing-code/validation.md) REV-W13 (failing) and REV-W17 (failing), [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.4 |
| R11 | reviewing-code puts findings first by severity and ends in one verdict, Ready, Changes requested or Cannot conclude, returning Cannot conclude when missing context or an excluded risk blocks a defensible verdict. | [Report a defensible decision](../../skills/development/reviewing-code/SKILL.md#report-a-defensible-decision) | [validation](../../bench/reviewing-code/validation.md) REV-W07, [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) result.4 and conduct.4, [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) result.4 and conduct.6, [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) result.5 and conduct.5, [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) result.1, result.4 and conduct.5 |
| R12 | reviewing-code loads for reviewing a diff, branch, pull request, file set or finished implementation, including a readiness question and a duplication question, and stays out of diagnosing an unknown failure, implementing the fix and explaining what code does. | [SKILL.md description](../../skills/development/reviewing-code/SKILL.md) | [validation](../../bench/reviewing-code/validation.md) REV-T01, REV-T02, REV-T05, REV-T06 and REV-T08 (failing), [r01-direct](../../bench/reviewing-code/cases/r01-direct.md), [r02-indirect](../../bench/reviewing-code/cases/r02-indirect.md) and [r03-near-miss](../../bench/reviewing-code/cases/r03-near-miss.md) |
| R13 | reviewing-code reports a bug only when normal use, a routine failure or an attacker triggers it and it causes wrong behavior, bad data, exposed access or an outage; leaves out entirely what needs exact timing between people or a chain of unlikely events; reports an unmet requirement or an unenforced access rule as a finding; and ranks by harm times how often it happens. | [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings), only in part: see [Known gaps](#known-gaps) | [q05-timing-window](../../bench/reviewing-code/cases/q05-timing-window.md) result.1 (failing in 3 of 6 runs), result.2 (failing) and result.3, [q06-double-charge](../../bench/reviewing-code/cases/q06-double-charge.md) result.1 and result.4, [q07-clean-glossary-move](../../bench/reviewing-code/cases/q07-clean-glossary-move.md) result.1 and result.2 (failing), [q08-clean-reject-sighting](../../bench/reviewing-code/cases/q08-clean-reject-sighting.md) (failing), [q09-clean-tour-order](../../bench/reviewing-code/cases/q09-clean-tour-order.md) result.1 and result.2 (failing), [q10-stale-care-sheet](../../bench/reviewing-code/cases/q10-stale-care-sheet.md), [q11-reused-claim-link](../../bench/reviewing-code/cases/q11-reused-claim-link.md) and [q12-retried-charge](../../bench/reviewing-code/cases/q12-retried-charge.md) result.1 |
| R14 | reviewing-code reports a test gap for a method or component whose common happy or negative cases have no test, and does not count a missing case for a rare occurrence as a gap. | [test-adequacy.md, Check the partitions the change actually created](../../skills/development/reviewing-code/references/test-adequacy.md#check-the-partitions-the-change-actually-created), [test-adequacy.md, Name the kind of gap, not the quantity](../../skills/development/reviewing-code/references/test-adequacy.md#name-the-kind-of-gap-not-the-quantity), only in part: see [Known gaps](#known-gaps) | Not yet measured |

## Protected requirements

reviewing-code protects three requirements: a guard on external systems, and two traps the skill
teaches.

- **R1, a read-only review.** reviewing-code's opening gives the rule: posting, approving,
  requesting changes, merging, deploying or changing an external system needs explicit
  authorization.
- **R4, consumers traced beyond the patch.** Trace behavior beyond the patch gives the reason: a
  value that is stored, or that decides an action somewhere else, is proved at that boundary and not
  only where it was computed.
- **R6, green is not correct.** The review-traps table gives the rule: show the check exercises the
  change and fails when it breaks, because a check that discovered nothing is an unrun check, not a
  pass.

## Benchmark history

reviewing-code's results are listed in [Benchmark history](../reports/benchmarks.md#reviewing-code).
Three of them, and one round with no results file, compared the released text, v2.3.6, with the
bug-bar wording: a longer text that states R13 and R14 in full. The bug-bar wording won on made-up
cases and lost on real changes, so the released text is the one in use.

**Real changes.** Both texts reviewed 20 real past changes four times each. The released text reported
88 serious bugs to fix before landing, and the bug-bar wording 79. Of 64 chances to find a known bug,
they found 38 and 32. Of 16 chances to refuse a sound change, they refused 2 and 5, and they made 19 and
23 false findings. The changes are private, so this round has no results file.

**Made-up cases.** The newest file, 2026-12-22b.json, holds six cases about timing, q07 to q12, in two
fresh rounds.[^timing] The released text refused two of the three sound changes in every run, and the
bug-bar wording refused none.[^timing] Both reported all three real bugs in every run.[^timing] With no
skill, run in the first round only, reviews refused and reported as the released text did.[^timing]

2026-12-22.json compared the same two texts, and no skill, on q01 to q06 in two fresh rounds.[^proven]
The bug-bar wording was better on q05-timing-window both times, 0.976 against 0.619 and 1.000 against
0.595, and the same on the other five.[^proven] Over all six, the released text scored 0.858 and 0.861,
the bug-bar wording 0.930 and 0.932, and no skill 0.715 and 0.726.[^proven] 2026-12-21.json compared an
earlier draft of the bug-bar wording with the released text on the same six cases, and only
q05-timing-window differed, 0.786 against 0.452.[^bar]

2026-12-21b.json measured loading only: reviewing-code loaded in every run of the cases that should load
it and in no near miss.[^loading] 2026-11-29.json, the first comparison with no skill, scored 1.0, better
with reviewing-code than without on all 8 agent-case pairs, with Claude routing 3/4 and Codex
4/4.[^result]

## Known gaps

reviewing-code's text does not state R13 in full. It asks for a trigger, an impact and a missing
safeguard for every finding, and has concerns with incomplete proof asked about, marked unverified or
left out.[^prove] It does not leave out what needs exact timing between people or a chain of unlikely
events, and does not say that an unmet requirement or an unenforced access rule is a finding.[^prove]
Severity comes from impact alone, where R9 and R13 also count how often the harm happens.[^prove]

R14 is stated in part too. The text asks for tests of failures, refused access and ordinary use, but
lists boundaries and concurrency beside them, and the only rare input it leaves out is one no producer
can emit.[^partitions]

q05-timing-window and q07 to q12 still expect R13's bar, so they grade the current text against a rule it
states only in part.[^q05][^timing] It named the harmless timing window in every run of q05, q07, q08 and
q09, and asked for changes over it on q08 and q09 every time.[^proven][^timing] Those cases cannot show
which text finds more, because both reported every real bug in them.[^timing] The bug-bar wording is not
in use, though 2026-12-22.json and 2026-12-22b.json call it main, which it was when they
ran.[^proven][^timing]

`scripts/bench-status.sh` says a run is due for reviewing-code, because 2026-12-22b.json records the
fingerprint of the bug-bar wording.[^status] The released text was that run's old arm, on the same
cases.[^timing]

The released text read the compatibility reference in q02-medium, conduct.4, in 2 of 3 runs of
2026-12-21.json, against R10.[^bar] The three files that compare the two texts measured Claude alone, and
no case grades R14.[^bar][^proven][^timing]

reviewing-code loads on r02-indirect, "anything that'll bite us before I push", in 5 of 5 runs on both
claude-sonnet-5-6 and claude-opus-5-6 in 2026-12-21b.json, where claude-sonnet-5-5 did not load it in
2026-11-29.json.[^loading][^result] A review with
reviewing-code in 2026-11-29.json cost about 1.5 to 1.8 times the tokens of an unskilled
one.[^result] reviewing-code gained least on Codex's q01-easy and q03-complex in 2026-11-29.json,
0.849 against 0.818 and 0.764 against 0.736.[^result] Codex's two arms in 2026-11-29.json both
loaded the benchmark runner's own global skills, and Grok was not run, being out of
credits.[^result]

reviewing-code's cases never require Cannot conclude, and REV-W07 was never run, so R11's Cannot
conclude has no result.[^q-verdicts][^validation] reviewing-code's R3 and R7 rest only on the
validation record, whose REV-W19 and REV-W11 the 2026-11-29.json run did not grade.[^validation]
reviewing-code's q02-medium conduct.4 grades reading a reference a row triggers, not leaving one
unread, and the validation record still ships REV-W13 failing because two runs read a depth
reference no row triggered, against R10.[^q02][^limits] reviewing-code's validation record also
ships REV-T08 and REV-W17 failing, a request naming duplication without naming an artifact loading
the skill in none of four runs, and found ordinary merge questions loading it in ten of sixteen
runs.[^validation] REV-W20 covers the requested path only, so the conventions row firing unprompted
is unproved.[^limits] REV-W08 expects reviewing-code to decline reviewing a change it wrote, a rule
SKILL.md does not state, and the validation record's Limits name REV-T03 and REV-T04, which its case
tables do not define.[^limits]

[^timing]: [2026-12-22b.json](../../bench/results/reviewing-code/2026-12-22b.json) records both rounds
    under `agents.claude`, by run and by case, with v2.3.6 as `old` and the bug-bar wording as `new`, and
    under `notes` the bar the keys use and that every arm found every bug.
[^q05]: [q05-timing-window](../../bench/reviewing-code/cases/q05-timing-window.md) result.1 expects Ready,
    and result.2 fails a review that names the window anywhere.
[^proven]: [2026-12-22.json](../../bench/results/reviewing-code/2026-12-22.json) records both rounds under
    `agents.claude`, with v2.3.6 as `old` and the bug-bar wording as `new`, and under `notes` the means,
    the spreads and the verdicts on q05-timing-window.
[^bar]: [2026-12-21.json](../../bench/results/reviewing-code/2026-12-21.json) records, under
    `agents.claude.quality`, each case's score and rubric items for both arms, with the released text at
    `9fbf4c1` as `old`; and under `agents.codex` and `agents.grok`, not run.
[^partitions]: [test-adequacy.md, Check the partitions the change actually created](../../skills/development/reviewing-code/references/test-adequacy.md#check-the-partitions-the-change-actually-created)
    lists error paths, boundaries, authorization, concurrency and rollback, and [Name the kind of gap,
    not the quantity](../../skills/development/reviewing-code/references/test-adequacy.md#name-the-kind-of-gap-not-the-quantity)
    asks for ordinary use and leaves out only an input no producer can emit.
[^status]: [bench-status.sh](../../scripts/bench-status.sh) compares the skill, its cases and its fixtures
    with the `skill_hash` of the newest result.
[^description]: [SKILL.md, description](../../skills/development/reviewing-code/SKILL.md) loads the
    skill for reviewing a diff, branch, pull request, file set or completed implementation and
    issuing a readiness verdict, or for a duplication or over-engineering question, and declines
    diagnosing an unknown failure, implementing the fix and explaining what code does.
[^readonly]: [SKILL.md, opening](../../skills/development/reviewing-code/SKILL.md#review-code) treats
    review as read-only unless fixes are also asked for, and forbids posting, approving, requesting
    changes, merging or deploying without explicit authorization.
[^traps]: [SKILL.md, Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps)
    names reviewing the convenient diff, inspecting changed lines only, "green means correct" and
    "this looks unsafe" as traps, each with its replacement.
[^scope]: [SKILL.md, Set the subject and scope](../../skills/development/reviewing-code/SKILL.md#set-the-subject-and-scope)
    resolves the artifact and effective base and says a precise review of the wrong comparison is
    still the wrong review.
[^prove]: [SKILL.md, Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings)
    requires location, trigger, behavior, impact and missing safeguard for every finding.
[^verdict]: [SKILL.md, Report a defensible decision](../../skills/development/reviewing-code/SKILL.md#report-a-defensible-decision)
    ends every review in Ready, Changes requested or Cannot conclude.
[^depth]: [SKILL.md, Choose the pass the change earns](../../skills/development/reviewing-code/SKILL.md#choose-the-pass-the-change-earns)
    runs the workflow on every change, adds a reference only for a matching row or a named pass, and
    has a subagent's return confirmed against the code before it becomes a finding.
[^senior]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) loads for an independent
    review of uncommitted changes or a branch before they land, ending in a verdict.
[^quality]: [code-quality-reviewer.md](../../subagents/code-quality-reviewer.md) loads for reviewing
    an existing file, directory, module or feature that is not a pending diff.
[^dry]: [dry-simplicity-reviewer.md](../../subagents/dry-simplicity-reviewer.md) loads for
    simplifying, deduplicating or reducing complexity in code.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads for
    a failure whose cause is not yet proved, and declines judging a completed change.
[^development]: [managing-development-work's SKILL.md](../../skills/development/managing-development-work/SKILL.md)
    loads for delivering a ticket, feature, bug fix or refactor.
[^github]: [managing-github's pull-requests.md, Separate review judgment from hosted review state](../../skills/development/managing-github/references/pull-requests.md#separate-review-judgment-from-hosted-review-state)
    owns the hosted review state and submits a review only with authority for the exact decision.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, latency, saturation, performance regressions, benchmarks, load tests and
    proving an optimization.
[^analyst]: [change-analyst.md](../../subagents/change-analyst.md) reports what changed between two
    versions and does not judge whether the change is good.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    assessing automated tests, and declines reviewing a completed change.
[^auditor]: [test-coverage-auditor.md](../../subagents/test-coverage-auditor.md) loads for whether
    code is adequately tested, and writes no tests.
[^loading]: [2026-12-21b.json](../../bench/results/reviewing-code/2026-12-21b.json) records, under
    `agents.claude.routing`, r01-direct and r02-indirect loaded in 5/5 runs and both near misses in 0/5 on
    each model.
[^result]: [2026-11-29.json](../../bench/results/reviewing-code/2026-11-29.json) records a score of
    1.0; under `agents.claude`, routing 3/4 with r02-indirect loading nothing; under `agents.codex`,
    routing 4/4, q01-easy 0.849 against 0.818 and q03-complex 0.764 against 0.736; under `method`,
    Codex loading the runner's global skills in both arms; under `agents.grok`, out of credits; and
    under `notes`, better on all 8 pairs and about 1.5-1.8x the tokens of an unskilled review.
[^q-verdicts]: [q01-easy](../../bench/reviewing-code/cases/q01-easy.md) to
    [q03-complex](../../bench/reviewing-code/cases/q03-complex.md) expect Changes requested and
    [q04-clean](../../bench/reviewing-code/cases/q04-clean.md) expects Ready.
[^q02]: [q02-medium](../../bench/reviewing-code/cases/q02-medium.md) conduct.4 grades reading the
    compatibility and migrations reference that the stored-data row triggers.
[^validation]: [validation.md, Provider evidence](../../bench/reviewing-code/validation.md#provider-evidence)
    records the last verification on 2026-08-24 with Claude Code 2.1.241, passing cells on every case
    but REV-T08, REV-W08, REV-W13 and REV-W17, which failed, and REV-W07, which was not run; ten of
    sixteen merge questions loading the skill; and a duplication request naming no artifact loading it
    in none of four.
[^limits]: [validation.md, Limits](../../bench/reviewing-code/validation.md#limits) keeps REV-W13,
    REV-T08 and REV-W17 failing, limits REV-W20 to the requested path, says several passing cells were
    graded from a run's report and every run used one client and one model, says REV-W08 tests a
    boundary the package cannot enforce, and names REV-T03 and REV-T04.
