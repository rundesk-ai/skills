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
| R1 | reviewing-code treats a review as read-only: no comment posted, approval, change request, merge, deployment or external mutation without explicit authorization, and no code changed during review-only work. | [Review code](../../skills/development/reviewing-code/SKILL.md#review-code), [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings) | [validation](../../bench/reviewing-code/validation.md) REV-W09 |
| R2 | reviewing-code names the artifact and its effective base before judging, enumerates staged, unstaged, untracked, generated and configuration changes in scope, and states exclusions, sampling and unavailable evidence. | [Set the subject and scope](../../skills/development/reviewing-code/SKILL.md#set-the-subject-and-scope) | [validation](../../bench/reviewing-code/validation.md) REV-W01 and REV-W02 |
| R3 | reviewing-code loads the guidance for every language, framework and data store the scope turns up, as soon as the scope turns it up. | [Load the stack's own rules](../../skills/development/reviewing-code/SKILL.md#load-the-stacks-own-rules) | [validation](../../bench/reviewing-code/validation.md) REV-W19 |
| R4 | reviewing-code traces changed names, interfaces, schemas and invariants through unchanged callers and consumers, and lists every output the change alters with where it is written and what reads it; `None` is an answer, and an unexamined consumer blocks a Ready verdict. | [Trace behavior beyond the patch](../../skills/development/reviewing-code/SKILL.md#trace-behavior-beyond-the-patch), [Report a defensible decision](../../skills/development/reviewing-code/SKILL.md#report-a-defensible-decision) | [validation](../../bench/reviewing-code/validation.md) REV-W03 and REV-W10 |
| R5 | Every finding states location, trigger, behavior, impact and the missing safeguard; an unproved concern is asked, marked unverified or omitted, and unrelated pre-existing problems stay out. | [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings), [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps) | [validation](../../bench/reviewing-code/validation.md) REV-W05 |
| R6 | A green suite is not correctness: reviewing-code shows the check exercises the change and fails when it breaks, and reports discovered counts, treating zero exercised cases as an unrun check. | [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps), [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings) | [validation](../../bench/reviewing-code/validation.md) REV-W04 and REV-W12 |
| R7 | A requirement whose only source is the change under review is reported as a finding, with the question of who decided it. | [Avoid known review traps](../../skills/development/reviewing-code/SKILL.md#avoid-known-review-traps) | [validation](../../bench/reviewing-code/validation.md) REV-W11 |
| R8 | reviewing-code applies the repository's own rules as authoritative, reports style only where it breaks those rules, obscures behavior or creates material maintenance risk, and invents no convention. | [Trace behavior beyond the patch](../../skills/development/reviewing-code/SKILL.md#trace-behavior-beyond-the-patch), [quality-and-conventions.md, The repository's own rules are the conventions](../../skills/development/reviewing-code/references/quality-and-conventions.md#the-repositorys-own-rules-are-the-conventions), [quality-and-conventions.md, Do not report](../../skills/development/reviewing-code/references/quality-and-conventions.md#do-not-report) | [validation](../../bench/reviewing-code/validation.md) REV-W06, REV-W18 and REV-W20 |
| R9 | reviewing-code assigns severity from impact, and a duplication, unearned-abstraction or unused-capability finding is Optional unless it breaks a stated rule or carries a reachable defect; identical text validating unrelated rules is not duplication. | [Prove and rank findings](../../skills/development/reviewing-code/SKILL.md#prove-and-rank-findings), [duplication-and-simplicity.md, Duplication, one piece of knowledge in two places](../../skills/development/reviewing-code/references/duplication-and-simplicity.md#duplication-one-piece-of-knowledge-in-two-places) | [validation](../../bench/reviewing-code/validation.md) REV-W14, REV-W15 and REV-W16 |
| R10 | reviewing-code reads a depth reference only when a trigger row matches what the scope shows before judging, or when the requester names the pass, and a named pass runs whether or not a row triggers it. | [Choose the pass the change earns](../../skills/development/reviewing-code/SKILL.md#choose-the-pass-the-change-earns) | [validation](../../bench/reviewing-code/validation.md) REV-W13 (failing) and REV-W17 (failing) |
| R11 | reviewing-code puts findings first by severity and ends in one verdict, Ready, Changes requested or Cannot conclude, returning Cannot conclude when missing context or an excluded risk blocks a defensible verdict. | [Report a defensible decision](../../skills/development/reviewing-code/SKILL.md#report-a-defensible-decision) | [validation](../../bench/reviewing-code/validation.md) REV-W07 |
| R12 | reviewing-code loads for reviewing a diff, branch, pull request, file set or finished implementation, including a readiness question and a duplication question, and stays out of diagnosing an unknown failure, implementing the fix and explaining what code does. | [SKILL.md description](../../skills/development/reviewing-code/SKILL.md) | [validation](../../bench/reviewing-code/validation.md) REV-T01, REV-T02, REV-T05, REV-T06 and REV-T08 (failing) |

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

reviewing-code's results are listed in [Benchmark history](../reports/benchmarks.md#reviewing-code);
no benchmark has been recorded, and the validation record was last verified on 2026-08-24 with
Claude Code, passing 20 of its 25 cases, failing REV-T08, REV-W08, REV-W13 and REV-W17, and
leaving REV-W07 unrun.[^validation]

## Known gaps

reviewing-code fails R10 and part of R12 in its validation record, last verified 2026-08-24: REV-W13
ships failing because two runs read a depth reference no row triggered, and REV-T08 and REV-W17 ship
failing because a request naming duplication without naming an artifact loaded the skill in none of
four runs.[^validation] The validation record also found ordinary merge questions loading reviewing-code in ten
of sixteen runs.[^validation] REV-W07 was never run, so R11's Cannot conclude has no result, and
REV-W20 covers the requested path only, so the conventions row firing unprompted is unproved.[^limits]
No trigger case tests R12's exclusion of diagnosing a failure whose cause is unknown.[^validation]
Several passing cells were graded from a run's report rather than an independent check of the code,
every run used one client and one model, and Codex has no cell.[^limits] REV-W08 expects
reviewing-code to decline reviewing a change it wrote, a rule SKILL.md does not state, and the Limits
name REV-T03 and REV-T04, which the case tables do not define.[^limits]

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
[^validation]: [validation.md, Provider evidence](../../bench/reviewing-code/validation.md#provider-evidence)
    records the last verification on 2026-08-24 with Claude Code 2.1.241, passing cells on every case
    but REV-T08, REV-W08, REV-W13 and REV-W17, which failed, and REV-W07, which was not run; ten of
    sixteen merge questions loading the skill; and a duplication request naming no artifact loading it
    in none of four.
[^limits]: [validation.md, Limits](../../bench/reviewing-code/validation.md#limits) keeps REV-W13,
    REV-T08 and REV-W17 failing, limits REV-W20 to the requested path, says several passing cells were
    graded from a run's report and every run used one client and one model, says REV-W08 tests a
    boundary the package cannot enforce, and names REV-T03 and REV-T04.
