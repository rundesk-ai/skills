---
title: using-postgres
subtitle: PostgreSQL schemas, indexes, row-level security, privileges, pooling, locking, migrations and vacuum
intent: |
  using-postgres exists so that SQL and schema changes an agent makes on PostgreSQL keep tenants
  apart, never block a live table, and come with the plan or timing that proves the change worked.
---

**`using-postgres`** is the catalog's skill for PostgreSQL itself: tables and types, migrations,
indexes, row-level-security policies, privileges, connection limits and poolers, and the SQL that
runs on them.[^description] Each Postgres rule is paired with the incorrect SQL, the
correct SQL, and the planner or server behavior that makes the difference.[^opening] Which tables
exist and what identifies a row are decided before using-postgres loads, by engine-neutral modelling
in [designing-databases](designing-databases.md).[^opening][^modelling]

## Scope

using-postgres covers creating and altering PostgreSQL tables, choosing types, writing migrations,
designing indexes, writing policies and grants, configuring connections, and writing SQL, along with
the review of an existing schema, index set or policy.[^description] Diagnosis is covered too: slow queries, bad `EXPLAIN` plans, timeouts, connection exhaustion, lock contention, bloat
and vacuum problems, and rows visible to the wrong tenant.[^description] Each rule lives in its own
reference file, and the file name's prefix (`query-`, `conn-`, `security-`, `schema-`, `lock-`,
`data-`, `monitor-`, `advanced-`) names its area.[^order]

## Neighboring work

using-postgres stops at MySQL, SQLite and engine-independent data modelling, each owned by another
skill.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Which tables exist, keys, relationships, history and deletion, before the engine is chosen | [designing-databases](designing-databases.md)[^modelling] |
| MySQL and InnoDB schemas, indexes, queries and operations | [using-mysql](using-mysql.md)[^mysql] |
| An application storing its data in a SQLite file | [using-sqlite](using-sqlite.md)[^sqlite] |
| Django ORM query counts, transactions and migrations written through the ORM | [using-django](using-django.md)[^django] |
| A PostgreSQL server's packages, service and disk on an Ubuntu or Debian host | [using-ubuntu-server](using-ubuntu-server.md)[^ubuntu] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-postgres confirms the server's major version with `select version()` and states the major an answer assumes. | [Work in this order](../../skills/stacks/using-postgres/SKILL.md#work-in-this-order) | [validation](../../bench/using-postgres/validation.md) PGS-W07 |
| R2 | using-postgres measures a change before and after with `explain (analyze, buffers)` on the real query with real parameters, and wraps a write it explains in `begin; … rollback;`. | [Work in this order](../../skills/stacks/using-postgres/SKILL.md#work-in-this-order), [monitor-explain-analyze.md, Use EXPLAIN ANALYZE to Diagnose Slow Queries](../../skills/stacks/using-postgres/references/monitor-explain-analyze.md#use-explain-analyze-to-diagnose-slow-queries) | [validation](../../bench/using-postgres/validation.md) PGS-W06 |
| R3 | using-postgres gets explicit human approval before a drop, a truncate, an unbounded delete, or DDL that is not lock-safe on a live table. | [Work in this order](../../skills/stacks/using-postgres/SKILL.md#work-in-this-order) | Not yet measured |
| R4 | using-postgres enforces tenant isolation in the database: row-level security enabled and forced for the table owner, a policy scoped to the application's role, and the tenant set inside each transaction with `set_config(…, true)`. | [Security and RLS](../../skills/stacks/using-postgres/SKILL.md#security-and-rls-security-), [security-rls-basics.md, Enable Row Level Security for Multi-Tenant Data](../../skills/stacks/using-postgres/references/security-rls-basics.md#enable-row-level-security-for-multi-tenant-data) | [validation](../../bench/using-postgres/validation.md) PGS-W01 |
| R5 | using-postgres wraps a row-independent function call in a policy as `(select …)`, so it runs once per statement rather than once per row. | [Security and RLS](../../skills/stacks/using-postgres/SKILL.md#security-and-rls-security-), [security-rls-performance.md, Optimize RLS Policies for Performance](../../skills/stacks/using-postgres/references/security-rls-performance.md#optimize-rls-policies-for-performance) | [validation](../../bench/using-postgres/validation.md) PGS-W02 |
| R6 | using-postgres grants an application role only the privileges it needs and revokes the defaults `PUBLIC` starts with. | [Security and RLS](../../skills/stacks/using-postgres/SKILL.md#security-and-rls-security-), [security-privileges.md, Apply Principle of Least Privilege](../../skills/stacks/using-postgres/references/security-privileges.md#apply-principle-of-least-privilege) | Not yet measured |
| R7 | using-postgres changes a live table with lock-safe DDL: `create index concurrently` outside a transaction block with an invalid index dropped and rebuilt, `not valid` then `validate` for constraints, and a `lock_timeout` on every migration. | [Schema and migrations](../../skills/stacks/using-postgres/SKILL.md#schema-and-migrations-schema-), [schema-safe-migrations.md, Change a Live Schema Without Blocking It](../../skills/stacks/using-postgres/references/schema-safe-migrations.md#change-a-live-schema-without-blocking-it) | [validation](../../bench/using-postgres/validation.md) PGS-W05 |
| R8 | using-postgres indexes every foreign key column and says that Postgres does not create that index. | [Schema and migrations](../../skills/stacks/using-postgres/SKILL.md#schema-and-migrations-schema-), [schema-foreign-key-indexes.md, Index Foreign Key Columns](../../skills/stacks/using-postgres/references/schema-foreign-key-indexes.md#index-foreign-key-columns) | [validation](../../bench/using-postgres/validation.md) PGS-W03 |
| R9 | using-postgres sizes `max_connections` from memory and `work_mem`, which is per sort or hash operation, puts a pooler in front, and keeps session state out of transaction-mode pooling. | [Connection management](../../skills/stacks/using-postgres/SKILL.md#connection-management-conn-), [conn-limits.md, Set Appropriate Connection Limits](../../skills/stacks/using-postgres/references/conn-limits.md#set-appropriate-connection-limits), [conn-pooling.md, Use Connection Pooling for All Applications](../../skills/stacks/using-postgres/references/conn-pooling.md#use-connection-pooling-for-all-applications) | [validation](../../bench/using-postgres/validation.md) PGS-W04 |
| R10 | using-postgres keeps an index-only scan's dependence on vacuum in view: pages not marked all-visible are still fetched from the table. | [Monitoring and diagnostics](../../skills/stacks/using-postgres/SKILL.md#monitoring-and-diagnostics-monitor-), [query-covering-indexes.md, Use Covering Indexes to Avoid Table Lookups](../../skills/stacks/using-postgres/references/query-covering-indexes.md#use-covering-indexes-to-avoid-table-lookups) | [validation](../../bench/using-postgres/validation.md) PGS-W08 |
| R11 | using-postgres keeps transactions short and makes network calls outside them. | [Concurrency and locking](../../skills/stacks/using-postgres/SKILL.md#concurrency-and-locking-lock-), [lock-short-transactions.md, Keep Transactions Short to Reduce Lock Contention](../../skills/stacks/using-postgres/references/lock-short-transactions.md#keep-transactions-short-to-reduce-lock-contention) | Not yet measured |
| R12 | using-postgres loads for PostgreSQL behavior, including a report of rows visible to another account, and stays out of engine-independent modeling and work with no PostgreSQL behavior, which PGS-T04 and PGS-T05 test; no case tests the MySQL or SQLite exclusion. | [SKILL.md description](../../skills/stacks/using-postgres/SKILL.md) | [validation](../../bench/using-postgres/validation.md) PGS-T01, PGS-T02, PGS-T04, PGS-T05 and PGS-T06 |

## Protected requirements

using-postgres protects five requirements: two data-loss guards, two security rules, and the lock
trap its migration rule teaches.

- **R3, approval before destructive or blocking operations.** A data-loss guard:
  [Work in this order](../../skills/stacks/using-postgres/SKILL.md#work-in-this-order) requires explicit human approval before a drop, a
  truncate, an unbounded delete or DDL that is not lock-safe on a live table, and gives no further
  reason.
- **R2, a write explained inside a rolled-back transaction.** using-postgres'
  [monitor-explain-analyze.md](../../skills/stacks/using-postgres/references/monitor-explain-analyze.md#use-explain-analyze-to-diagnose-slow-queries)
  gives the reason: `analyze` executes the statement, so an `insert`, `update` or `delete` explained outside
  one changes the data.
- **R4, tenant isolation in the database.** using-postgres'
  [security-rls-basics.md](../../skills/stacks/using-postgres/references/security-rls-basics.md#enable-row-level-security-for-multi-tenant-data)
  gives the reason: application-only
  filtering exposes every row on one bug, and behind a transaction-mode pooler a bare `SET` hands one
  tenant's value to the next client.
- **R6, least privilege.** using-postgres'
  [security-privileges.md](../../skills/stacks/using-postgres/references/security-privileges.md#apply-principle-of-least-privilege) gives the
  reason: with broad grants, any SQL
  injection becomes catastrophic.
- **R7, lock-safe DDL.** using-postgres'
  [schema-safe-migrations.md](../../skills/stacks/using-postgres/references/schema-safe-migrations.md#change-a-live-schema-without-blocking-it)
  gives the reason: a migration queued behind one
  long transaction holds its place in the lock queue, and every query that arrives after it queues
  too.

## Benchmark history

using-postgres has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-postgres): `bench/results/using-postgres/` holds
no file, and the validation record lists Claude Code as pending and Codex as not run.[^validation]

## Known gaps

using-postgres has never been measured: no case in the validation record is marked passed, and none
runs against a live PostgreSQL server.[^validation] R3, R6 and R11 have no case at all, and no case tests R12's MySQL or SQLite exclusion.[^validation] The
validation cases carry no rubric items, only an expected behavior per case, so a run grades each
requirement on one line of expectation.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-postgres/SKILL.md) loads
    using-postgres for PostgreSQL schemas, migrations, indexes, policies, privileges, pooling and SQL,
    for reviewing them and for diagnosing slow queries, locks, bloat and tenant leaks, and declines
    MySQL, SQLite and engine-independent modelling.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-postgres/SKILL.md#use-postgresql) gives each
    reference the rule, the incorrect and correct SQL and the planner or server behavior, and leaves
    engine-neutral modelling to be decided first.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-postgres/SKILL.md#work-in-this-order)
    has the agent read only the reference for the rule at hand, named by its file-name prefix.
[^modelling]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for an engine-neutral relational model and declines engine-specific SQL, index tuning and
    database operations.
[^mysql]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) loads for MySQL and
    InnoDB tables, indexes, queries and operations, and declines PostgreSQL.
[^sqlite]: [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) loads for an
    application that stores data in SQLite, and declines a client/server database.
[^django]: [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md) loads for Django
    models, migrations and ORM query counts, and declines SQL and index tuning that never touches the
    ORM.
[^ubuntu]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads
    for work on an Ubuntu or Debian server from a shell, databases on the host included.
[^validation]: [validation.md](../../bench/using-postgres/validation.md) lists trigger cases PGS-T01,
    T02, T04, T05 and T06 and workflow cases PGS-W01 to W08, each with one expected behavior; under
    Provider evidence, Claude Code pending, Codex not run and no case
    marked passed; and under Limits, no case run against a live server.
