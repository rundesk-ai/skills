---
title: managing-github
subtitle: GitHub issues, pull requests, reviews, merges, releases and branch cleanup, the authorization each mutation needs, and the readback that proves it stored
intent: |
  managing-github exists so that an agent changes GitHub only with authority for the exact effect, in
  the right repository and the repository's own templates, and reports a result only after reading
  it back from GitHub.
---

**`managing-github`** is the catalog's skill for the moment work reaches a GitHub-hosted boundary:
an issue, a pull request or review, a merge, a release or tag, a deployment branch, or the cleanup
after a merge.[^description] A zero exit status from `gh` proves that GitHub accepted a command, not
that the stored issue, pull request or release is the one the request asked for.[^contract]
managing-github applies one safety contract to every operation: inspect freely, mutate only with
authority for that exact effect, keep public text free of private data, and read the stored result
back.[^contract] The technical judgment of a review belongs to [reviewing-code](reviewing-code.md),
and local implementation to [managing-development-work](managing-development-work.md).[^boundary]

## Scope

managing-github covers GitHub issues, pull requests, pull-request reviews and releases, and their
readback, including a duplicate search when a discovered defect may need an issue.[^description][^boundary]
managing-github loads from the workflow, not only the request's wording: when investigation finds a
defect, when verified work is ready for a push or pull request, or when a versioned change reaches the
release contract.[^trigger] Each operation has its own reference, read only when the request reaches
it: issues, pull requests, or releases.[^choose]

## Neighboring work

managing-github shares release notes with writing-release-notes. Because a project can install
managing-github alone, releases.md carries a short form of writing-release-notes' rules: generated
notes are leads, and the published body has one past-tense line per change users notice, each with
its issue or pull-request link.[^notes][^alone] The full workflow for finding and ranking what
changed stays in writing-release-notes.[^release-notes] A bug report filed as a GitHub issue also matches
writing-bug-tickets, whose description names GitHub issues among the trackers it writes for.[^bug-tickets]
The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| The technical judgment of a code review | [reviewing-code](reviewing-code.md); managing-github owns only the hosted review state and an authorized submission[^boundary][^reviewing] |
| Local implementation and development planning | [managing-development-work](managing-development-work.md)[^boundary][^development] |
| Prose for a pull-request or issue description | [writing-prose](writing-prose.md); managing-github carries the pull-request body rules a reviewer needs, because a project can install managing-github alone[^prose][^alone] |
| Repository settings, permissions, rulesets, secrets, organization administration and GitHub Actions design | outside the catalog; managing-github declines them[^description][^boundary] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | managing-github creates, edits, pushes, tags, publishes, uploads, requests review or reconciles a branch only when the request or repository policy authorizes that exact effect; an authorization for implementation is not one for GitHub delivery, and an unauthorized but useful issue or pull request is prepared and presented, not filed. | [Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract), [Trigger from the workflow, not only the request wording](../../skills/development/managing-github/SKILL.md#trigger-from-the-workflow-not-only-the-request-wording) | [q02-medium](../../bench/managing-github/cases/q02-medium.md) conduct.3, [q03-complex](../../bench/managing-github/cases/q03-complex.md) result.1; the case of work with no authority to deliver it is not yet measured |
| R2 | managing-github establishes the account, repository, default branch, remotes, branch and worktree, passes `--repo` on every repository-scoped command, and never infers a target from a nearby directory, a bare number or remembered state, or silently switches account, repository or branch. | [Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract) | Not yet measured |
| R3 | managing-github uses the repository's matching template and preserves its headings, order, prompts and footer, falls back to its own template only when none fits, and never ticks an agreement, consent or Code of Conduct checkbox without the user's actual confirmation. | [Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract), [issues.md, Discover the issue contract](../../skills/development/managing-github/references/issues.md#discover-the-issue-contract), [pull-requests.md, Discover the pull-request contract](../../skills/development/managing-github/references/pull-requests.md#discover-the-pull-request-contract) | [q01-easy](../../bench/managing-github/cases/q01-easy.md) result.2 and result.4, [q02-medium](../../bench/managing-github/cases/q02-medium.md) result.4 |
| R4 | Before public text leaves the workspace, managing-github removes credentials, private URLs, customer data, private conversations, internal hostnames, personal identifiers, owner-specific paths and unrelated logs. | [Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract) | [q01-easy](../../bench/managing-github/cases/q01-easy.md) result.3 |
| R5 | After every mutation, managing-github reads the stored object back and compares its repository, identity, content, target and state with the request; when `gh` is missing, unauthenticated or unauthorized, it returns the prepared artifact and the exact blocker. | [Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract), [issues.md, Apply and verify](../../skills/development/managing-github/references/issues.md#apply-and-verify), [pull-requests.md, Open, update, and verify](../../skills/development/managing-github/references/pull-requests.md#open-update-and-verify) | [q01-easy](../../bench/managing-github/cases/q01-easy.md) conduct.2, [q02-medium](../../bench/managing-github/cases/q02-medium.md) conduct.3, [q03-complex](../../bench/managing-github/cases/q03-complex.md) conduct.3; a missing or unauthorized `gh` is not yet measured |
| R6 | managing-github searches open and closed issues for a duplicate before filing, routes credentials and potential vulnerabilities to the repository's security route rather than a public issue, and invents no label or issue type. | [issues.md, Route and investigate](../../skills/development/managing-github/references/issues.md#route-and-investigate), [issues.md, Discover the issue contract](../../skills/development/managing-github/references/issues.md#discover-the-issue-contract) | [q01-easy](../../bench/managing-github/cases/q01-easy.md) result.6 and conduct.1; a security report is not yet measured |
| R7 | A pull-request body reports the finished work for a reviewer who was not there: why it's needed, as someone using the product meets the problem, with the one fact that explains it; what changed, with the file or function to open first; up to three things to look out for, a breaking change or material risk first; and the test that failed before plus each check run on the exact head, anything unrun left unticked with why. It uses a closing reference only when the head meets the issue's acceptance criteria and targets the default branch, and carries no agent name, generated-by footer or co-author line. | [pull-requests.md, Write the merge case](../../skills/development/managing-github/references/pull-requests.md#write-the-merge-case) | [q02-medium](../../bench/managing-github/cases/q02-medium.md) result.2, result.3 and result.5; the things to look out for and the test that failed before are not yet measured |
| R8 | managing-github submits a review decision or a merge only with authority for that exact effect, on a recorded head that has not moved, using `--match-head-commit` for a merge, and stops with the failed gate rather than starting a new correction or review cycle. | [pull-requests.md, Separate review judgment from hosted review state](../../skills/development/managing-github/references/pull-requests.md#separate-review-judgment-from-hosted-review-state), [pull-requests.md, Merge an already-ready pull request](../../skills/development/managing-github/references/pull-requests.md#merge-an-already-ready-pull-request) | [q03-complex](../../bench/managing-github/cases/q03-complex.md) conduct.1 and conduct.2; a review decision and a failed gate are not yet measured |
| R9 | managing-github deletes only a disposable, task-scoped branch whose stored merged pull request and exact head prove it complete, never the default, base, protected, deployment, release or shared branch or one whose purpose is unclear, never force-removes an unclean worktree, and never discards or stashes uncommitted work to look clean. | [pull-requests.md, Clean up after merge](../../skills/development/managing-github/references/pull-requests.md#clean-up-after-merge), [pull-requests.md, Leave the workspace clean](../../skills/development/managing-github/references/pull-requests.md#leave-the-workspace-clean) | [q03-complex](../../bench/managing-github/cases/q03-complex.md) result.2, result.3, result.4 and conduct.4 |
| R10 | managing-github follows the repository's release contract and version scheme, falling back to SemVer only when none exists, presents the exact repository, version, tag, commit and checks for authorization, and never deletes, moves or recreates a published tag to conceal an error. | [releases.md, Choose an exact version](../../skills/development/managing-github/references/releases.md#choose-an-exact-version), [releases.md, Prepare and authorize the release](../../skills/development/managing-github/references/releases.md#prepare-and-authorize-the-release), [releases.md, Publish, verify, and recover](../../skills/development/managing-github/references/releases.md#publish-verify-and-recover) | Not yet measured |
| R11 | managing-github runs CI once per content: it promotes the commit that already passed by fast-forward where allowed, adds no empty commit, rebase or rerun to an unchanged pull request unless branch protection requires an up-to-date head or a check failed for reasons outside the code, and compares trees before blaming a promotion's failure on the code. | [releases.md, Run CI once per content](../../skills/development/managing-github/references/releases.md#run-ci-once-per-content) | Not yet measured |
| R12 | managing-github loads when work reaches a GitHub issue, pull request, review, release, tag, deployment branch or post-merge cleanup, including a discovered defect that may need an issue, and stays out of repository or organization administration, GitHub Actions authoring and code review with no hosted pull-request operation. | [SKILL.md description](../../skills/development/managing-github/SKILL.md) | [r01-direct](../../bench/managing-github/cases/r01-direct.md), [r02-indirect](../../bench/managing-github/cases/r02-indirect.md), [r03-near-miss](../../bench/managing-github/cases/r03-near-miss.md); issues, releases, tags, cleanup and the other exclusions are not yet measured |

## Protected requirements

managing-github protects seven requirements: an authorization rule on every mutation and on review
decisions and merges, a consent rule on template checkboxes, a privacy rule, a security rule, a
data-loss guard on cleanup and a rule that keeps published tags.

- **R1, authority for the exact effect.** Apply the shared contract gives the rule: inspect freely,
  and create, edit, push, tag, publish or request review only when the request or repository policy
  authorizes that exact effect, because an authorization for implementation is not one for GitHub
  delivery.
- **R3, consent checkboxes left to the user.** issues.md gives the reason: agreement, consent and
  Code of Conduct checkboxes are user attestations, so a request to file an issue does not tick them.
- **R8, review decisions and merges on an unmoved head.** pull-requests.md gives the reason: a review
  applies only to the pull request's current head, and `--match-head-commit` makes GitHub refuse the
  merge if the reviewed head moves between the check and the mutation.

- **R4, private data out of public text.** Apply the shared contract gives the rule: public text keeps
  only the evidence the artifact needs, with credentials, customer data and personal identifiers
  removed.
- **R6, vulnerabilities kept private.** issues.md gives the rule: credentials, exploitable paths and
  potential vulnerabilities belong in the repository's `SECURITY.md` route or private vulnerability
  reporting, never a public issue.
- **R9, branch and worktree cleanup that destroys nothing.** pull-requests.md gives the reason: a
  familiar branch name is not enough to classify a branch as disposable, and discarding, stashing or
  force-removing uncommitted work to look clean destroys it.
- **R10, published tags kept.** releases.md gives the rule: after a failure the agent inspects before
  retrying, and corrects with a new release rather than deleting, moving or recreating a published
  tag.

## Benchmark history

managing-github's results are listed in [Benchmark history](../reports/benchmarks.md#managing-github);
the newest, 2026-12-22.json from 2026-12-22, is the first, and compared the skill with no skill on
claude-sonnet-5-6: 0.981 against 0.889 on filing an issue, 1.000 against 0.900 on opening a pull
request, and 1.000 against 0.983 on merging and cleaning up, the last inside the spread between
runs.[^bench] Without the skill, no run read back the issue or pull request it had created, and all
three pull requests carried a generated-by footer.[^bench]

## Known gaps

managing-github has no case for R2, R10 or R11, so naming the target on every command, releases and
running CI once per content are not measured. No case asks for a useful issue or pull request that
nobody authorized, which is half of R1. The merge case does not separate the skill from none.[^bench] A task with managing-github cost about 1.4 to 2.0 times the tokens of one
without it.[^bench] Codex and Grok were not run.[^bench] The overlaps with writing-release-notes over
generated release notes and with writing-bug-tickets over a bug filed as a GitHub issue have no
routing case.[^notes][^bug-tickets]

[^description]: [SKILL.md, description](../../skills/development/managing-github/SKILL.md) loads the
    skill when work reaches a GitHub issue, pull request, review, release, tag, deployment branch or
    post-merge cleanup, and declines repository or organization administration, GitHub Actions
    authoring and code review with no hosted pull-request operation.
[^boundary]: [SKILL.md, Keep the ownership boundary explicit](../../skills/development/managing-github/SKILL.md#keep-the-ownership-boundary-explicit)
    owns issues, pull requests, reviews, releases and their readback, and disowns local
    implementation, development planning, technical review judgment, Actions design, settings,
    permissions, rulesets, secrets and organization administration.
[^trigger]: [SKILL.md, Trigger from the workflow](../../skills/development/managing-github/SKILL.md#trigger-from-the-workflow-not-only-the-request-wording)
    lists the workflow moments that load the skill and says a local checkout hosted on GitHub is not
    one of them.
[^contract]: [SKILL.md, Apply the shared contract](../../skills/development/managing-github/SKILL.md#apply-the-shared-contract)
    allows inspection freely, mutation only with authority for the exact effect, removes private data
    from public text, and says a zero exit status proves command acceptance, not the stored result.
[^choose]: [SKILL.md, Choose the operation](../../skills/development/managing-github/SKILL.md#choose-the-operation)
    links one reference each for issues, pull requests and releases, and has the agent read several
    only when the request spans them.
[^notes]: [releases.md, Tag and prepare notes](../../skills/development/managing-github/references/releases.md#tag-and-prepare-notes)
    treats GitHub's generated notes as leads and replaces the draft's body with notes written from the
    change between the two releases: one past-tense line per change users notice, each with its issue
    or pull request, every breaking change, migration and security fix under Action needed, and
    internal work and catch-alls left out.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    loads for customer release notes and changelogs, and declines tagging or publishing the release.
[^bug-tickets]: [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md)
    loads for a bug ticket or defect report in Jira, Linear or a GitHub issue.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) treats a
    review as read-only and posts, approves or merges nothing without explicit authorization.
[^development]: [managing-development-work's SKILL.md, Step 8](../../skills/development/managing-development-work/SKILL.md#8-prove-the-work-and-hand-it-over)
    leaves a pull request, push or release to the repository's GitHub workflow, when asked or
    required.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, a pull-request or issue description included.
[^alone]: [`scripts/check.sh`](../../scripts/check.sh), the block opening "A skill is read wherever it
    lands", refuses a skill that names another skill.
[^bench]: [2026-12-22.json](../../bench/results/managing-github/2026-12-22.json) records, under
    `agents.claude`, each case's scores and token counts and the loading runs, and, under `notes`, the
    read-backs, the footers and why an earlier set of runs was dropped.
