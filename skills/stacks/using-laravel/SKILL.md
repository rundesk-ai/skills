---
name: using-laravel
description: Use when building, reviewing, debugging, or refactoring Laravel backend behavior, including controllers and routing, form requests and authorization, Eloquent and migrations, queues, caching, outbound HTTP, events, mail, scheduling, Blade behavior, Laravel-specific testing, and deployment-sensitive behavior. It supplies version-aware, example-driven Laravel rules and production traps. Do not use for a non-Laravel PHP project, for visual-only work with no Laravel behavior, or for database-engine tuning that never touches Laravel code.
---

# Use Laravel

Laravel backend rules, organized as an index of rule files. Each rule file teaches what to do and
why.

Read only the files mapped to the current task. Verify exact API syntax and version-sensitive
behavior against the installed framework or the official documentation for the installed version.

## Consistency First

Before applying any rule, check what the application already does. Laravel offers multiple valid
approaches, and the best choice is the one the codebase already uses, even if another pattern would
be theoretically better. Inconsistency is worse than a suboptimal pattern.

Check sibling files, related controllers, models, or tests for established patterns. If one exists,
follow it. Don't introduce a second way. These rules are defaults for when no pattern exists yet,
not overrides.

## How to Apply

1. Check the changed files, nearby code, project configuration, and relevant tests for established
   patterns. Deviate only for a correctness or security defect, and call the deviation out.
2. Map every affected concern to the rule index below, and open each mapped rule file before
   editing. This page only names the files; the rules are in them, so loading this page is not
   having read them. Skip unrelated rule files.
3. Make the smallest coherent change. Keep the application's architecture and naming instead of
   introducing a second pattern for the same job.
4. Verify version-sensitive Laravel APIs against the installed framework or the documentation for
   that exact version.
5. Run the narrowest relevant tests first, then the project's formatting and static-analysis checks
   when the change warrants them.
6. Re-read the diff against every mapped rule before finishing.

## Rule Index

Cross-cutting changes often need more than one rule file.

| Concern | Read |
| --- | --- |
| Query count, eager loading, indexes, large datasets | [`references/db-performance.md`](references/db-performance.md) |
| Subqueries, aggregates, complex ordering and query plans | [`references/advanced-queries.md`](references/advanced-queries.md) |
| Models, relationships, scopes, casts | [`references/eloquent.md`](references/eloquent.md) |
| Authentication, authorization, input safety, secrets, uploads | [`references/security.md`](references/security.md) |
| Form Requests and validation rules | [`references/request-validation.md`](references/request-validation.md) |
| Controllers, route binding, resources, middleware | [`references/routing.md`](references/routing.md) |
| Schema changes, columns, foreign keys, indexes | [`references/migrations.md`](references/migrations.md) |
| Jobs, retries, uniqueness, batches, Horizon | [`references/queue-jobs.md`](references/queue-jobs.md) |
| Cache lifetime, invalidation, locks, memoization | [`references/caching.md`](references/caching.md) |
| Outbound requests, retries, timeouts, fakes | [`references/http-client.md`](references/http-client.md) |
| Exceptions, reporting, rendering, log context | [`references/error-handling.md`](references/error-handling.md) |
| Events and notifications | [`references/events-notifications.md`](references/events-notifications.md) |
| Mailables and mail assertions | [`references/mail.md`](references/mail.md) |
| Scheduled tasks and overlap protection | [`references/scheduling.md`](references/scheduling.md) |
| Collections, lazy iteration, bulk operations | [`references/collections.md`](references/collections.md) |
| Blade components, attributes, composers | [`references/blade-views.md`](references/blade-views.md) |
| Environment values and application configuration | [`references/config.md`](references/config.md) |
| Pest/PHPUnit patterns, factories, fakes | [`references/testing.md`](references/testing.md) |
| Naming of classes, methods, scopes and builders; helpers, file boundaries, PHP style | [`references/style.md`](references/style.md) |
| Actions, services, dependencies, application structure | [`references/architecture.md`](references/architecture.md) |
| Production caches, Octane, deploy transitions, workers | [`references/deployment.md`](references/deployment.md) |
| Code-review triage across Laravel concerns | [`references/review-triage.md`](references/review-triage.md) |
| Finding an existing rule before writing one; removing what a change left unused | [`references/duplication-and-dead-code.md`](references/duplication-and-dead-code.md) |

## Shape Code for Its Test

A rule written inside a controller, an Eloquent query or a model event can only be tested with a
feature test, so its edges go untested and the suite is slow. Where the application already has
a pattern for rules (actions, services, value objects), put them there.

- **Put each rule in a plain method** on an action, service or value object that takes values and
  returns a result: no query, `now()`, `config()` or facade call inside it.
- **Keep Eloquent at the edge,** in the controller, job or action that loads, calls the rule and
  saves; one feature test per route, command or job proves the wiring.
- **Pass in the time and configuration** as arguments, read once at the edge.
- **Test the rule in `tests/Unit`** with plain values or unsaved models, booting nothing, unless
  the model's casts or accessors need the app.

## Write Code Once, Leave Nothing Unused

Duplication and dead code arrive one reasonable change at a time, often from different agents each
revising code they did not write, and every copy is a place the next fix misses:

- **Before writing a rule, find its existing home by convention, not by name.** A scope is called as
  `->active()`, an accessor read as `$order->total_with_vat_cents`, a view, route, config key, policy or
  translation by its string. Found, call it; not found, give it one home: a scope, accessor or model
  method, a policy, a backed enum, a Form Request, a config key.
- **Never copy a method or a rule array to change one value**; take the difference as a parameter.
  Copies that already disagree are a bug: decide which is right and prove it with a test.
- **Blade, mailables, exports, resources and front-end code call the model's rule and read its state**;
  they never re-derive a price, a status check, an ownership test or a list of statuses, or keep their
  own copy of a model's state.
- **Add an output in the same change as the code that reads it**: a view variable, appended accessor,
  event, job, config key or translation nothing reads is dead on arrival, and a test that only
  exercises it is not a reader.
- **A comment names only what exists in this repository**: no task or phase id, no document from
  another project, no class that is not there.
- **Leave nothing your change made unused.** When new code replaces old, delete the old in the same
  change, then every route, view, component, config key, translation, asset and test only it used,
  until nothing new is unused. Never delete a migration. Anything that was already unused, list in your
  hand-off for the owner to decide rather than deleting it: it may be kept on purpose.

Two or three repeated lines, or one number meaning two things, are not duplication. Read
[`references/duplication-and-dead-code.md`](references/duplication-and-dead-code.md) for where each
kind of reader appears and the paired examples.

## Decision Rules

- **Before putting a rule into a relation, find how the relation is read.** Search for its callers
  and eager-load sites (`->subscription`, `subscription()`, `with('subscription')`, `load(…)`,
  `whereHas(…)`, resources). Read lazily in a few places, the rule goes in a named scope applied
  where the relation is read, and the relation keeps its meaning. A correlated subquery inside the
  relation is for a relation eager-loaded across many parents, or a measured query count or plan.
  Open [`references/eloquent.md`](references/eloquent.md) first.
- **Use what Laravel already does before writing your own,** because a hand-built version
  repeats bugs the framework fixed and is yours to maintain: Form Requests for validation,
  policies for authorization, jobs and the scheduler, `Http::` with `retry()`, notifications and
  mail, the cache and `RateLimiter`, `Storage`, `Crypt` and `Hash`, pagination, events, and the
  `Str`, `Arr`, collection and Carbon helpers. Then a first-party package (Sanctum, Cashier,
  Socialite, Scout, Horizon), then a maintained community package. Write your own only when it
  fits the business better or stays small to maintain, and say why in the reply.
- Prefer existing application abstractions over new helpers or dependencies.
- Avoid speculative abstractions. Extract code when it creates a clear domain boundary, removes
  meaningful duplication, or makes behavior independently testable.
- Keep database access out of Blade views and prevent hidden N+1 queries across controllers,
  resources, jobs, and serialization.
- Check the installed framework version before using a rule's version-sensitive API. New Laravel
  11+ applications use streamlined configuration, while upgraded applications may retain older
  kernel and exception-handler boundaries.
- Beyond "Shape Code for Its Test", choosing test layers and auditing coverage is a separate,
  language-neutral concern; this skill
  covers only the Laravel-specific testing integration in its testing rule file.
- Read [`references/sources.md`](references/sources.md) only when auditing or changing a factual
  claim or example.
