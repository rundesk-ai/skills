# Sources

Official documentation establishes the GitHub and GitHub CLI contracts below;
independent practitioner guidance supports issue and change-description quality. Operational conclusions
are labeled separately.

## Repository templates and security routes

- GitHub's [Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
  documents Markdown templates, YAML issue forms, `.github/ISSUE_TEMPLATE/config.yml`, and the
  default-branch requirement. This supports inspecting the target repository's current templates
  before a fallback.
- GitHub's [Creating a pull request template for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
  documents supported template locations and the information maintainers can request.
- GitHub's [About repository security advisories](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/about-repository-security-advisories)
  documents private collaboration for repository vulnerabilities. This supports routing a potential
  vulnerability away from a public issue.

## Issues and pull requests

- The current [`gh issue create` reference](https://cli.github.com/manual/gh_issue_create) documents
  body files, templates, labels, and issue types. GitHub CLI 2.83.1 has body/template/label support but no `--type` flag, while the current manual includes
  it. This observed version gap supports checking the installed command surface before requiring an
  issue type.
- The current [`gh issue comment` reference](https://cli.github.com/manual/gh_issue_comment) and
  [`gh issue close` reference](https://cli.github.com/manual/gh_issue_close) document body files,
  closure reasons, and duplicate selection. GitHub CLI 2.83.1 has comment body files and close reasons but no `--duplicate-of` flag. This supports
  treating each action as an authorized mutation, checking the installed surface, and using a
  canonical-link comment plus `not planned` only when direct duplicate selection is unavailable.
- The current [`gh pr create` reference](https://cli.github.com/manual/gh_pr_create) documents
  explicit base and head selection, body files, drafts, user-qualified fork heads, the lack of
  organization-qualified fork heads, and default-branch closing keywords.
- The current [`gh pr merge` reference](https://cli.github.com/manual/gh_pr_merge) documents explicit
  merge methods, merge-queue behavior, and `--match-head-commit`. GitHub CLI 2.95.0 exposes that head guard. This supports refusing a merge when the reviewed
  head moved instead of silently merging different content.
- The current [`gh pr review` reference](https://cli.github.com/manual/gh_pr_review) documents comment,
  approve, and request-changes decisions plus review bodies read from files. The current
  [`gh pr view` reference](https://cli.github.com/manual/gh_pr_view) documents hosted review,
  review-decision, check-rollup, merge-state, merge-time, base, and exact head fields. Together they
  support explicit review-effect selection, stored-state readback, and exact merged-head proof.
- GitHub's [About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
  distinguishes comments, approvals, and requests for changes and notes that later code-modifying
  commits can invalidate approvals under repository policy. This supports tying a technical review
  and submitted decision to the inspected head rather than treating a prior review as permanently
  current.
- GitHub's [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
  documents closing keywords and the requirement that the pull request target the default branch for
  automatic closure.
- Benjamin C. Haller's peer-reviewed practitioner article,
  [Ten simple rules for reporting a bug](https://pmc.ncbi.nlm.nih.gov/articles/PMC9562159/), draws on
  long software-development experience and recommends the correct reporting channel and template, a
  minimal reproducible example, expected behavior, relevant environment and output, and concise
  presentation. It is practitioner guidance, not a controlled comparison.
- Google's [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html)
  says a change description should explain what changed and why, preserve decisions the code cannot
  show, disclose shortcomings, and remain useful as history. This skill applies that judgment to a
  concise pull-request merge case rather than claiming Google's exact format is universal.
- Jeanette Sherman, *Why "Slop" Looks So Sloppy* (essay, cited by author and title) identifies
  abstractions acting as subjects, stock connective phrases and vague claims as the reliable tells of
  model-written prose. This supports writing pull-request bodies and release notes with the person
  or thing that acts as the subject, named changes instead of catch-alls, and no stock phrasing.

## Releases and versions

- The current [`gh release create` reference](https://cli.github.com/manual/gh_release_create)
  documents draft creation, existing-tag verification, generated notes, comparison start tags,
  prereleases, titles, and the no-new-commits guard.
- GitHub's [Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)
  says generated notes list merged pull requests, contributors and a link to the full changelog.
  A pull-request title records intent, not what reached users, so this skill treats generated
  notes as leads and writes the published body from the change between the two releases.
- The current [`gh release verify` reference](https://cli.github.com/manual/gh_release_verify) and
  [`gh release verify-asset` reference](https://cli.github.com/manual/gh_release_verify-asset)
  define attestation and asset-digest verification. They support the explicit warning that these
  commands do not prove unrelated release state or deployment outcomes.
- GitHub's [Immutable releases](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/immutable-releases)
  documents protection for published release tags and assets while drafts remain mutable. This
  supports staging and inspecting a draft before publication, not rewriting a published tag.
- [Semantic Versioning 2.0.0](https://semver.org/) defines major, minor, patch, and prerelease
  semantics for projects that adopt SemVer. This skill uses it only as a fallback when the target
  repository has no version policy or established scheme.

## Branch direction and protected delivery

- GitHub's [Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
  establishes that changes from the head are proposed into an explicit base branch.
- GitHub's [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
  documents required pull requests, reviews, status checks, and other merge gates. This supports
  routing production reconciliation through repository policy rather than bypassing it.
- Git's [`git worktree` reference](https://git-scm.com/docs/git-worktree.html) establishes that a
  repository has one main worktree and optional linked worktrees, that completed linked worktrees
  should be removed with `git worktree remove`, and that removal refuses an unclean worktree unless
  forced.
- Git's [`git branch` reference](https://git-scm.com/docs/git-branch) establishes that `-d` requires
  merged ancestry while `-D` forces deletion regardless of ancestry. This skill permits `-D` only
  after the stored merged pull request and exact head OID independently prove a disposable
  squash-merged head.

## Operational conclusions

- Applicable repository templates precede bundled fallbacks. The sources establish template
  locations and purpose; the precedence and line-by-line compliance check are safety conclusions for
  operating consistently across repositories.
- The fallback pull-request template's sections follow a reviewer-first shape set by maintainer direction: why the
  change is needed, what changed with the file to open first, at most three things to look out for,
  and how it was tested. This is a maintainer operating requirement, not a GitHub platform rule.
- User attestations remain unchecked until the user confirms them. A request to file is authority to
  file, not evidence that every policy or agreement statement is true.
- GitHub delivery stays with the agent responsible for the outcome. This prevents account,
  repository, authority, evidence, and follow-up context from fragmenting across a mutation boundary;
  it is an accountability design decision rather than a GitHub platform rule.
- An already-ready pull request takes a direct merge-and-release path while its recorded head OID
  remains unchanged. This reuses exact-head evidence and removes duplicate planning, delegation,
  validation, and review; it does not remove repository-required merge, default-branch, release,
  deployment, or reconciliation gates. This is a maintainer operating requirement, not a GitHub platform rule.
- Live deployment-branch reconciliation is conditional on the repository's documented deployment
  model. GitHub sources establish base/head direction and protected delivery, but no universal branch
  name or automatic back-merge policy.
- Post-merge cleanup is part of completing a merged feature or fix: remove its disposable local
  branch, remote branch, and linked worktree, while preserving default, production, release, and
  shared development branches and stopping on ambiguity or uncommitted work. This is a maintainer
  operating requirement, not a universal GitHub platform rule.
- Finishing a task includes cleaning up the whole workspace: the reconciliation, release-prep,
  and scratch branches, worktrees, temporary files, directories, and projects it created are
  removed, an earlier branch or worktree is removed only with proof that it merged or holds no
  commits, and any work still uncommitted, unpushed, or unmerged is reported by name instead of
  left without a word. This is a maintainer operating requirement,
  prompted by agents leaving reconciliation and release branches behind. It is not a GitHub
  platform rule.
- Waiting on a workflow happens in the background where the runtime allows, so the wait blocks
  neither other work nor incoming messages. This is a maintainer operating requirement.
- CI runs once for each change in content: a commit is promoted by fast-forward where policy
  allows, and an unchanged head is not updated or rerun just to get a fresh run. This is a maintainer
  operating requirement. The sources below establish that checks attach to a commit, so a new
  commit starts them again while the same commit carries them with it.

## CI evidence and content comparison

- GitHub's [Status checks](https://docs.github.com/en/pull-requests/reference/status-checks)
  documents that status checks and check runs belong to a specific commit. This supports promoting
  the commit that already passed rather than creating a new merge commit.
- GitHub's [Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
  documents that pull-request activity such as `opened` and `synchronize` triggers `pull_request`
  workflows. A new pull request can therefore run them again on an unchanged commit, so the skill
  says to report this rather than prevent it.
- Git's [`git diff` reference](https://git-scm.com/docs/git-diff) defines `A...B` as the changes on
  `B` since its merge base with `A`. An empty result proves the deployment branch holds no content
  that the canonical branch lacks.
