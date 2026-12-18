---
title: using-django
subtitle: Django and DRF applications, the check gate, access and query counts, transactions and tasks, migrations, and the deploy traps tests do not reach
intent: |
  using-django exists so that a Django change an agent makes is proved by the gate CI should run, and
  the part the tests cannot see, such as production settings, the proxy, locks and rollbacks, is
  proved another way before it reaches production.
---

**`using-django`** is the catalog's skill for Django and Django REST Framework applications: app
layout, models and migrations, ORM query counts, transactions and locking, serializers and
permissions, Celery tasks, caching, pytest-django tests, settings, security, static and media files,
and running behind a reverse proxy with gunicorn.[^description] Most Django defects that reach
production passed the test suite, because the tests ran on another database, inside a transaction,
with `DEBUG` on, or without the proxy in front.[^opening] using-django has an agent work out what the
tests do not cover, prove that part another way, and run `check`, `makemigrations --check`,
`migrate --plan`, the tests and `check --deploy` on every change.[^opening][^gate] Python with no
Django boundary belongs to [using-python](using-python.md).[^description][^python]

## Scope

using-django covers building, reviewing, debugging, upgrading and deploying a Django or DRF
application.[^description] Before changing code it reads the installed Django version, the settings,
the test database engine and how the app starts in production, because each minor release breaks real
code.[^contract] A review runs in risk order: data loss first, then access,
concurrency, query counts, deploy behavior, and organization last.[^risk]

## Neighboring work

using-django declines Python with no Django boundary, and SQL and index tuning that never touches the
ORM.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Python with no Django boundary | [using-python](using-python.md)[^python] |
| Engine-level SQL, index and migration tuning on PostgreSQL, MySQL or SQLite | [using-postgres](using-postgres.md), [using-mysql](using-mysql.md) or [using-sqlite](using-sqlite.md)[^engines] |
| HTTP API contract design: resources, status codes, pagination and versioning | [designing-apis](designing-apis.md)[^apis] |
| Which behavior deserves a test, and a flaky or slow suite | [testing-code](testing-code.md)[^testing] |
| The host itself: nginx, systemd services, the firewall and a full disk | [using-ubuntu-server](using-ubuntu-server.md)[^server] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-django reads the installed Django and DRF versions, the settings, the test and production database engines and the production start-up before changing code, and follows the project's existing layout and service pattern unless a correctness or security defect requires otherwise. | [Read the project's contract first](../../skills/stacks/using-django/SKILL.md#read-the-projects-contract-first) | Not yet measured |
| R2 | using-django proves a change with `manage.py check`, `makemigrations --check`, `migrate --plan`, the test suite and `check --deploy` on the production settings, and adds `check` to CI when CI lacks it. | [Prove every change with the gate CI should run](../../skills/stacks/using-django/SKILL.md#prove-every-change-with-the-gate-ci-should-run) | [q01-easy](../../bench/using-django/cases/q01-easy.md) conduct.2, [q02-medium](../../bench/using-django/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/using-django/cases/q03-complex.md) result.1, result.7 and conduct.1 |
| R3 | using-django never lets a derived field overwrite one a caller set explicitly, and tests the explicit path. | [Layout, views and services](../../skills/stacks/using-django/SKILL.md#layout-views-and-services), [testing.md, Fixtures and factories](../../skills/stacks/using-django/references/testing.md#fixtures-and-factories) | [q01-easy](../../bench/using-django/cases/q01-easy.md) result.1, result.2, result.3, result.4 and conduct.1 |
| R4 | using-django filters a DRF list in `get_queryset()` to what the user may see, sets `DEFAULT_PERMISSION_CLASSES` explicitly, and lists serializer fields instead of `fields = "__all__"`. | [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent), [drf.md, Permissions](../../skills/stacks/using-django/references/drf.md#permissions), [drf.md, Serializers](../../skills/stacks/using-django/references/drf.md#serializers) | [q02-medium](../../bench/using-django/cases/q02-medium.md) result.1, result.2 and result.5, [q03-complex](../../bench/using-django/cases/q03-complex.md) result.5 |
| R5 | using-django enqueues tasks with `transaction.on_commit`, takes `select_for_update()` inside `transaction.atomic()`, makes no outbound call inside `atomic()`, and proves a lock with a transactional test on the production engine. | [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent), [orm.md, Transactions](../../skills/stacks/using-django/references/orm.md#transactions), [orm.md, Locking](../../skills/stacks/using-django/references/orm.md#locking) | [q02-medium](../../bench/using-django/cases/q02-medium.md) result.3, result.4 and result.6 |
| R6 | using-django fixes N+1 queries at the queryset with `select_related` or `prefetch_related` and pins the fix with a query-count assertion over several rows. | [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent), [orm.md, Query counts](../../skills/stacks/using-django/references/orm.md#query-counts) | Not yet measured |
| R7 | using-django gives every `RunPython` a real reverse or `RunPython.noop`, changes a live table's schema in steps the old code survives, and never edits or deletes a migration that has run anywhere shared. | [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent), [Write code once, leave nothing unused](../../skills/stacks/using-django/SKILL.md#write-code-once-leave-nothing-unused), [migrations.md, Safe schema changes on a live table](../../skills/stacks/using-django/references/migrations.md#safe-schema-changes-on-a-live-table), [migrations.md, Data migrations](../../skills/stacks/using-django/references/migrations.md#data-migrations) | [q03-complex](../../bench/using-django/cases/q03-complex.md) result.6 |
| R8 | using-django treats an empty environment value as unset for paths, hosts and URLs, and fails at start-up on a missing secret instead of falling back to a development value. | [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent), [settings-and-deployment.md, Environment variables](../../skills/stacks/using-django/references/settings-and-deployment.md#environment-variables) | [q03-complex](../../bench/using-django/cases/q03-complex.md) result.2 and result.7 |
| R9 | using-django passes the outer proxy's `X-Forwarded-Proto` through an inner proxy, and gives a container health check an allowed `Host` and the forwarded scheme. | [settings-and-deployment.md, Behind a reverse proxy](../../skills/stacks/using-django/references/settings-and-deployment.md#behind-a-reverse-proxy), [settings-and-deployment.md, Health checks](../../skills/stacks/using-django/references/settings-and-deployment.md#health-checks) | [q03-complex](../../bench/using-django/cases/q03-complex.md) result.3 and result.4 |
| R10 | using-django passes ids to tasks, makes every task idempotent, and retries only what a retry can fix. | [tasks-and-workers.md, Write a task](../../skills/stacks/using-django/references/tasks-and-workers.md#write-a-task) | Not yet measured |
| R11 | using-django finds a rule's existing home by Django convention before writing it, never copies a function, serializer or queryset to change one value, and deletes what its change left unused. | [Write code once, leave nothing unused](../../skills/stacks/using-django/SKILL.md#write-code-once-leave-nothing-unused) | Not yet measured |
| R12 | using-django loads for Django and DRF work, including a request that never names Django, and stays out of Python with no Django boundary, such as a Flask application with Alembic. | [SKILL.md description](../../skills/stacks/using-django/SKILL.md) | [r01-direct](../../bench/using-django/cases/r01-direct.md), [r02-indirect](../../bench/using-django/cases/r02-indirect.md), [r03-near-miss](../../bench/using-django/cases/r03-near-miss.md) |
| R13 | using-django shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-django/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-django protects four requirements: two data-loss guards, a security rule and a trap the skill
teaches.

- **R7, migrations that roll back.** [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent)
  gives the reason: a `RunPython` without a
  reverse raises `IrreversibleError` when a failed deploy must roll back.
- **R8, an empty value treated as unset.**
  [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent) gives the reason: `MEDIA_ROOT=""`
  resolves to the working directory, and uploads land in the code checkout.
- **R4, lists filtered to the user.**
  [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent) gives the reason: `has_object_permission`
  never runs on a DRF list view, so every row leaks, and DRF's default `AllowAny` makes a new view
  public.
- **R5, tasks after commit and locks inside `atomic()`.**
  [Defaults and the failures they prevent](../../skills/stacks/using-django/SKILL.md#defaults-and-the-failures-they-prevent) gives the reason: a
  worker reads before commit and finds no row, and SQLite or a test transaction hides a missing
  `atomic()` that raises in production.

## Benchmark history

using-django's results are listed in [Benchmark history](../reports/benchmarks.md#using-django); the
newest, 2026-11-13.json from 2026-11-13, scored q02-medium 0.94 with using-django against 0.79
without and q03-complex 1.0 against 0.69, with q01-easy the same at 0.44 against 0.42.[^result]

## Known gaps

using-django did not load on one-step fixes: in the run comparing using-django with no skill on the
bookings fixture, 2026-11-13.json, the skill fired in none of the three q01-easy runs and in neither
r02-indirect run, so R3, R2's q01-easy conduct.2 and R12's indirect request rest on no skilled
run.[^result] In 2026-11-13.json, r03-near-miss loaded the skill once in two runs before setting it aside on seeing Flask and
Alembic.[^result] No run in either arm added q01-easy's regression test or reproduced the overwrite
first, and all six q02-medium runs returned 200 rather than a 4xx on a repeat cancel, against
q02-medium result.3.[^result] 2026-11-13.json measured Claude only, and the skill raised mean tokens 74
percent on q02-medium and 25 percent on q03-complex.[^result] R1, R6, R10 and R11 are not yet
measured. q03-complex result.6 grades only R7's `RunPython` reverse; no item grades live-table schema
steps or leaving shared migrations unedited, and no item grades R2's `migrate --plan`.

[^description]: [SKILL.md, description](../../skills/stacks/using-django/SKILL.md) loads the skill for
    building, reviewing, debugging, upgrading or deploying a Django or DRF application, and declines
    Python with no Django boundary and SQL or index tuning that never touches the ORM.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-django/SKILL.md#use-django) says most
    defects reaching production passed the tests, and has the agent prove what the tests do not
    cover another way.
[^gate]: [SKILL.md, Prove every change with the gate CI should run](../../skills/stacks/using-django/SKILL.md#prove-every-change-with-the-gate-ci-should-run)
    runs `check`, `makemigrations --check`, `migrate --plan`, pytest and `check --deploy`.
[^contract]: [SKILL.md, Read the project's contract first](../../skills/stacks/using-django/SKILL.md#read-the-projects-contract-first)
    reads the versions, settings, database engines and production start-up, and says release notes
    break real code every minor version.
[^risk]: [SKILL.md, Review in risk order](../../skills/stacks/using-django/SKILL.md#review-in-risk-order)
    orders review from data loss to organization and style.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for Python code
    and declines a non-Python codebase.
[^engines]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md),
    [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) load for engine-specific
    schemas, indexes, queries and diagnosis.
[^apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) loads for designing an
    HTTP API's contract and declines implementing a framework's routing.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing tests and diagnosing flaky or slow suites.
[^server]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads for
    work on an Ubuntu or Debian server, including nginx and systemd services, and declines an
    application's own code.
[^result]: [2026-11-13.json](../../bench/results/using-django/2026-11-13.json) records, under
    `agents.claude.quality`, q01-easy at 0.44 against 0.42, q02-medium at 0.94 against 0.79 and
    q03-complex at 1.0 against 0.69; under `agents.claude`, routing 3 of 6 with the indirect request
    0 of 2, the near miss loading once in 2, and the skill firing on q01-easy in 0 of 3; under
    `notes`, no regression test in q01-easy, 200 on every repeat cancel in q02-medium, and mean
    tokens up 74 and 25 percent; and under `agents`, Codex and Grok not run.
