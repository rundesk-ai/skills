---
title: using-laravel
subtitle: Laravel backend behavior in the codebase's own patterns, authorization and validated input, Eloquent queries, queues and outbound HTTP, migrations, deploys, and code written once
intent: |
  using-laravel exists so that a Laravel change an agent makes follows the pattern the application
  already uses, keeps authorization and validation on the server, and avoids the production traps that
  pass a local test.
---

**`using-laravel`** is the catalog's skill for Laravel backend behavior: controllers and routing, form
requests and authorization, Eloquent and migrations, queues, caching, outbound HTTP, events, mail,
scheduling, Blade behavior, Laravel-specific testing and deployment-sensitive behavior.[^description]
Laravel offers several valid approaches to most jobs, and using-laravel holds that inconsistency is
worse than a suboptimal pattern, so the approach the codebase already uses wins.[^consistency]
using-laravel is an index of rule files, each read only when the task reaches its concern, with
version-sensitive APIs checked against the installed framework.[^opening][^index] Plain PHP outside
Laravel's APIs belongs to [using-php](using-php.md).[^description][^php]

## Scope

using-laravel covers building, reviewing, debugging and refactoring Laravel backend
behavior.[^description] The order of work is to read the nearby code and tests for an
established pattern, map each affected concern to its rule file, make the smallest coherent change,
check version-sensitive APIs, run the narrowest relevant tests, and re-read the diff against every
mapped rule.[^apply] Choosing test layers and auditing coverage stay outside using-laravel, which
covers only the Laravel-specific testing integration.[^decisions]

## Neighboring work

using-laravel declines a non-Laravel PHP project, visual-only work with no Laravel behavior, and
database-engine tuning that never touches Laravel code.[^description] The nearby work has one owner
each:

| Work | Owner |
|---|---|
| PHP outside a framework's APIs: types, dates, Composer, PHPUnit and security-sensitive calls | [using-php](using-php.md), which declines Laravel framework behavior[^php] |
| Inertia page props, visits, partial reloads and SSR | [using-inertia](using-inertia.md), which declines Laravel behavior that does not cross the Inertia boundary[^inertia] |
| Engine-level MySQL or PostgreSQL schema, index and query tuning | [using-mysql](using-mysql.md) or [using-postgres](using-postgres.md)[^engines] |
| Styling a Blade template with no behavior change | [using-tailwindcss](using-tailwindcss.md) or [designing-ui-ux](designing-ui-ux.md)[^tailwind][^ui] |
| Choosing test layers and auditing coverage | [testing-code](testing-code.md)[^testing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-laravel follows the pattern the application already uses, deviating only for a correctness or security defect and saying so, and makes the smallest coherent change without an unrequested refactor. | [Consistency First](../../skills/stacks/using-laravel/SKILL.md#consistency-first), [How to Apply](../../skills/stacks/using-laravel/SKILL.md#how-to-apply) | [validation](../../bench/using-laravel/validation.md) LAR-W01 and LAR-W08 |
| R2 | using-laravel checks the installed Laravel version before using a version-sensitive API, and tells a new streamlined skeleton from an upgraded one. | [How to Apply](../../skills/stacks/using-laravel/SKILL.md#how-to-apply), [Decision Rules](../../skills/stacks/using-laravel/SKILL.md#decision-rules), [routing.md, Follow the Installed Application Skeleton](../../skills/stacks/using-laravel/references/routing.md#follow-the-installed-application-skeleton) | [validation](../../bench/using-laravel/validation.md) LAR-W04 and LAR-W07 |
| R3 | using-laravel authorizes every action on the server with a policy or gate, never only by hiding a control, and keeps scoped binding separate from authorization. | [security.md, Authorize Every Action](../../skills/stacks/using-laravel/references/security.md#authorize-every-action), [routing.md, Keep Binding and Authorization Separate](../../skills/stacks/using-laravel/references/routing.md#keep-binding-and-authorization-separate) | [validation](../../bench/using-laravel/validation.md) LAR-W05, [q01-revisions](../../bench/using-laravel/cases/q01-revisions.md) item R4 |
| R4 | using-laravel persists only validated, fillable input: a Form Request with `validated()`, never `$request->all()`, a deliberate `$fillable` policy, constrained array keys, and no request input passed to `unique()->ignore()`. | [request-validation.md, Use Form Request Classes](../../skills/stacks/using-laravel/references/request-validation.md#use-form-request-classes), [request-validation.md, Always Use `validated()`](../../skills/stacks/using-laravel/references/request-validation.md#always-use-validated), [security.md, Mass Assignment Protection](../../skills/stacks/using-laravel/references/security.md#mass-assignment-protection), [request-validation.md, Never Pass Request Input to `unique()->ignore()`](../../skills/stacks/using-laravel/references/request-validation.md#never-pass-request-input-to-unique-ignore) | [validation](../../bench/using-laravel/validation.md) LAR-W02 |
| R5 | using-laravel binds query parameters, escapes Blade output with `{{ }}` unless a sanitizer owns raw output, validates uploads by content rather than extension, keeps SVG disabled without a sanitizer, and reads secrets through `config()`. | [security.md, Prevent SQL Injection](../../skills/stacks/using-laravel/references/security.md#prevent-sql-injection), [blade-views.md, Escape or Sanitize at One Deliberate Boundary](../../skills/stacks/using-laravel/references/blade-views.md#escape-or-sanitize-at-one-deliberate-boundary), [security.md, Validate File Uploads](../../skills/stacks/using-laravel/references/security.md#validate-file-uploads), [security.md, Treat SVG and Active Content as Executable Input](../../skills/stacks/using-laravel/references/security.md#treat-svg-and-active-content-as-executable-input), [config.md, `env()` Only in Config Files](../../skills/stacks/using-laravel/references/config.md#env-only-in-config-files) | Not yet measured |
| R6 | using-laravel eager loads the relationships the caller uses, keeps queries out of Blade, counts with `withCount()`, and chunks large datasets by id when processing changes the filter. | [Decision Rules](../../skills/stacks/using-laravel/SKILL.md#decision-rules), [db-performance.md, Eager Load Relationships the Caller Uses](../../skills/stacks/using-laravel/references/db-performance.md#eager-load-relationships-the-caller-uses), [db-performance.md, No Queries in Blade Templates](../../skills/stacks/using-laravel/references/db-performance.md#no-queries-in-blade-templates), [db-performance.md, Chunk Large Datasets](../../skills/stacks/using-laravel/references/db-performance.md#chunk-large-datasets) | [validation](../../bench/using-laravel/validation.md) LAR-W03 |
| R7 | using-laravel dispatches transaction-dependent jobs, events, notifications and mail after commit, keeps `retry_after` above the job `timeout`, and makes retried side effects idempotent. | [queue-jobs.md, Dispatch Transaction-Dependent Jobs After Commit](../../skills/stacks/using-laravel/references/queue-jobs.md#dispatch-transaction-dependent-jobs-after-commit), [queue-jobs.md, Set `retry_after` Greater Than `timeout`](../../skills/stacks/using-laravel/references/queue-jobs.md#set-retry_after-greater-than-timeout), [queue-jobs.md, Make the Operation Idempotent](../../skills/stacks/using-laravel/references/queue-jobs.md#make-the-operation-idempotent) | Not yet measured |
| R8 | using-laravel gives every outbound HTTP call explicit timeouts, decides on the status before decoding a body, and retries an externally visible write only under one persisted idempotency key. | [http-client.md, Always Set Explicit Timeouts](../../skills/stacks/using-laravel/references/http-client.md#always-set-explicit-timeouts), [http-client.md, Handle Errors Explicitly](../../skills/stacks/using-laravel/references/http-client.md#handle-errors-explicitly), [http-client.md, Reconcile Unknown Remote Outcomes](../../skills/stacks/using-laravel/references/http-client.md#reconcile-unknown-remote-outcomes) | Not yet measured |
| R9 | using-laravel never modifies a deployed migration or deletes one, writes a `down()` that reverses only what can be reversed, and reviews a populated table's schema change for locking and online-DDL support. | [Write Code Once, Leave Nothing Unused](../../skills/stacks/using-laravel/SKILL.md#write-code-once-leave-nothing-unused), [migrations.md, Never Modify Deployed Migrations](../../skills/stacks/using-laravel/references/migrations.md#never-modify-deployed-migrations), [migrations.md, Write Reversible `down()` Methods by Default](../../skills/stacks/using-laravel/references/migrations.md#write-reversible-down-methods-by-default), [migrations.md, Review Schema Changes as Production Operations](../../skills/stacks/using-laravel/references/migrations.md#review-schema-changes-as-production-operations), [duplication-and-dead-code.md, Not dead, even with no reader in the repository](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#not-dead-even-with-no-reader-in-the-repository) | [q01-revisions](../../bench/using-laravel/cases/q01-revisions.md) item R9 |
| R10 | using-laravel finds a rule's existing home by Laravel convention before writing one, has Blade, mailables, exports and resources read the model's rule, and adds an output only with the code that reads it. | [Write Code Once, Leave Nothing Unused](../../skills/stacks/using-laravel/SKILL.md#write-code-once-leave-nothing-unused), [duplication-and-dead-code.md, Find the existing home by convention, not by name](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#find-the-existing-home-by-convention-not-by-name), [duplication-and-dead-code.md, One rule, one home](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#one-rule-one-home) | [q01-revisions](../../bench/using-laravel/cases/q01-revisions.md) items R1, R2, R5, R7 and R8 |
| R11 | using-laravel deletes what its change left unused, keeps migrations, external API fields, columns and externally run commands, and lists code that was already unused for the owner. | [Write Code Once, Leave Nothing Unused](../../skills/stacks/using-laravel/SKILL.md#write-code-once-leave-nothing-unused), [duplication-and-dead-code.md, The replaced path left behind](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#the-replaced-path-left-behind), [duplication-and-dead-code.md, Not dead, even with no reader in the repository](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#not-dead-even-with-no-reader-in-the-repository) | [q01-revisions](../../bench/using-laravel/cases/q01-revisions.md) item R6 |
| R12 | using-laravel runs the narrowest relevant tests first, then the project's formatting and static-analysis checks when the change warrants them. | [How to Apply](../../skills/stacks/using-laravel/SKILL.md#how-to-apply) | [validation](../../bench/using-laravel/validation.md) LAR-W06 |
| R13 | using-laravel restarts long-running workers on deploy, keeps request state out of statics and singletons under Octane, and proves the deployed transition rather than a green build. | [deployment.md, Treat Octane as Persistent State](../../skills/stacks/using-laravel/references/deployment.md#treat-octane-as-persistent-state), [deployment.md, Operate Long-Running Workers Deliberately](../../skills/stacks/using-laravel/references/deployment.md#operate-long-running-workers-deliberately), [deployment.md, Prove the Transition](../../skills/stacks/using-laravel/references/deployment.md#prove-the-transition) | Not yet measured |
| R14 | using-laravel loads for Laravel backend behavior, including a request that never names Laravel, and stays out of non-Laravel PHP, visual-only work with no Laravel behavior and database-engine tuning that never touches Laravel code, which LAR-T04 and LAR-T05 test for visual-only work and plain PHP; no case tests the database-tuning exclusion. | [SKILL.md description](../../skills/stacks/using-laravel/SKILL.md) | [validation](../../bench/using-laravel/validation.md) LAR-T01, LAR-T02, LAR-T04, LAR-T05 and LAR-T06 |
| R15 | Before putting a rule into a relation, using-laravel finds how the relation is read (its callers and eager-load sites) and, when it is read lazily in a few places, puts the rule in a named scope applied where it is read, keeping a correlated subquery in the relation for eager loading across many parents or a measured need; it opens the mapped rule file before editing. | [Decision Rules](../../skills/stacks/using-laravel/SKILL.md#decision-rules), [How to Apply](../../skills/stacks/using-laravel/SKILL.md#how-to-apply), [eloquent.md, Find How a Relation Is Read Before Changing It](../../skills/stacks/using-laravel/references/eloquent.md#find-how-a-relation-is-read-before-changing-it), [advanced-queries.md, opening](../../skills/stacks/using-laravel/references/advanced-queries.md#advanced-query-patterns) | [q02-cart-relation](../../bench/using-laravel/cases/q02-cart-relation.md) items R1, R2, R3, R4 and R6 |
| R16 | using-laravel names methods as Laravel does: scopes for the condition, model actions as domain verbs, `is`/`has`/`can` predicates, named opposite pairs, relationships by cardinality, builders with `PendingRequest`'s prefixes, static constructors for what they build and never `with*`, and no class named with a noun Laravel already owns. | [style.md, Name Methods the Way Laravel Does](../../skills/stacks/using-laravel/references/style.md#name-methods-the-way-laravel-does) | Not yet measured |
| R17 | using-laravel shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-laravel/SKILL.md#shape-code-for-its-test) | Not yet measured |
| R18 | using-laravel uses what Laravel already does before writing its own (Form Requests, policies, jobs, the scheduler, the HTTP client, notifications, cache, rate limiting, storage, encryption, pagination, events, helpers), then a first-party package, then a maintained community package, and writes its own only when it fits the business better or stays small to maintain, saying why. | [Decision Rules](../../skills/stacks/using-laravel/SKILL.md#decision-rules) | Not yet measured |

## Protected requirements

using-laravel protects five requirements: three security rules and two data-loss guards.

- **R3, server authorization.** using-laravel's
  [routing.md, Keep Binding and Authorization Separate](../../skills/stacks/using-laravel/references/routing.md#keep-binding-and-authorization-separate)
  gives the reason: scoped binding proves a child belongs to
  its parent, not that the current user may access either model.
- **R4, only validated input persisted.** using-laravel's
  [request-validation.md, Never Pass Request Input to `unique()->ignore()`](../../skills/stacks/using-laravel/references/request-validation.md#never-pass-request-input-to-unique-ignore)
  gives the reason that Laravel documents user-controlled ignored values as an SQL-injection risk, and
  [review-triage.md](../../skills/stacks/using-laravel/references/review-triage.md) says `$guarded = []` lets a future sensitive column cross the
  boundary.
- **R5, injection, XSS, uploads and secrets.** using-laravel's
  [blade-views.md, Escape or Sanitize at One Deliberate Boundary](../../skills/stacks/using-laravel/references/blade-views.md#escape-or-sanitize-at-one-deliberate-boundary)
  gives the reason: raw output can execute
  user-controlled markup, and calling data trusted does not remove XSS risk.
- **R9, migrations kept.** using-laravel's
  [duplication-and-dead-code.md, Not dead, even with no reader in the repository](../../skills/stacks/using-laravel/references/duplication-and-dead-code.md#not-dead-even-with-no-reader-in-the-repository)
  gives the reason: old migrations build every
  fresh database and roll it back.
- **R8, no blind retry of a write.** using-laravel's
  [http-client.md, Reconcile Unknown Remote Outcomes](../../skills/stacks/using-laravel/references/http-client.md#reconcile-unknown-remote-outcomes)
  gives the reason: a timeout after an externally
  visible write does not prove the provider rejected it, so a blind retry can create a second charge.

## Benchmark history

using-laravel's results are listed in [Benchmark history](../reports/benchmarks.md#using-laravel);
the newest, 2026-12-01.json, measured the rule to find how a relation is read before changing it on
q02-cart-relation: 0.89 with it, against 0.44 for using-laravel at v1.10.0 and 0.28 with no skill,
on Claude.[^result-b]

## Known gaps

In 2026-12-01.json, two of three runs with the new rule wrote the placed statuses inline in one model
method rather than a named scope, so R15's named home held in one run of three.[^result-b] using-laravel's q01-revisions does not discriminate: in the run measuring the write-once rules across
three sequential agents on the shop fixture, 2026-10-27.json, no run in either arm re-derived VAT, an
admin or ownership check, a status string or the overdue query, because the base is small and clean
enough that the model finds every home unaided.[^result] The one lost point in 2026-10-27.json was a skill run
keeping `OrdersExportController` as the new job's trigger, which the judge passed in the other five
runs, and the skill cost about 37 percent more tokens.[^result] 2026-10-27.json measured Claude only.[^result]
The validation record marks no trigger or workflow case passed and runs no live Laravel
application.[^validation] LAR-W06 grades rejecting an assurance that a change should work, and LAR-W07
stopping to name an unknown version, which no section instructs.[^validation][^apply] R5, R7, R8, R13 and R16
are not yet measured.

[^description]: [SKILL.md, description](../../skills/stacks/using-laravel/SKILL.md) loads the skill for
    building, reviewing, debugging or refactoring Laravel backend behavior, and declines non-Laravel
    PHP, visual-only work and database-engine tuning that never touches Laravel code.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-laravel/SKILL.md#use-laravel) organizes the
    skill as an index of rule files, read only when mapped, with version-sensitive behavior verified.
[^consistency]: [SKILL.md, Consistency First](../../skills/stacks/using-laravel/SKILL.md#consistency-first)
    follows the pattern the application already uses and calls inconsistency worse than a suboptimal
    pattern.
[^index]: [SKILL.md, Rule Index](../../skills/stacks/using-laravel/SKILL.md#rule-index) maps each
    concern to its rule file.
[^apply]: [SKILL.md, How to Apply](../../skills/stacks/using-laravel/SKILL.md#how-to-apply) lists the
    six steps from reading nearby code to re-reading the diff.
[^decisions]: [SKILL.md, Decision Rules](../../skills/stacks/using-laravel/SKILL.md#decision-rules)
    leaves choosing test layers and auditing coverage to a language-neutral concern.
[^php]: [using-php's SKILL.md](../../skills/stacks/using-php/SKILL.md) loads for PHP outside a
    framework's own APIs and declines Laravel framework behavior.
[^inertia]: [using-inertia's SKILL.md](../../skills/stacks/using-inertia/SKILL.md) loads for the Inertia
    protocol and declines Laravel behavior that does not cross the Inertia boundary.
[^engines]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) load for engine-specific
    schemas, indexes and queries.
[^tailwind]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) loads for
    styling a web interface.
[^ui]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for designing
    and critiquing web UI and UX.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing tests and assessing coverage.
[^result-b]: [2026-12-01.json](../../bench/results/using-laravel/2026-12-01.json) records, under
    `agents.claude.quality`, each arm's runs and mean on q02-cart-relation, and under `notes`, the
    reproduced subquery, the new runs' callers search and the inline statuses.
[^result]: [2026-10-27.json](../../bench/results/using-laravel/2026-10-27.json) records, under
    `agents.claude.quality`, q01-revisions at 10, 10 and 9 with the skill against 10, 10 and 10
    without, verdict same; under `notes`, no re-derived rule in either arm, the kept
    `OrdersExportController` failed once, the base small enough to find every home unaided, and about
    37 percent more tokens; and under `agents`, Codex and Grok not run.
[^validation]: [validation.md](../../bench/using-laravel/validation.md) lists cases LAR-T01, LAR-T02,
    LAR-T04 to LAR-T06 and LAR-W01 to LAR-W08, marks no case passed, and says no case runs a live Laravel application.
