---
title: using-mysql
subtitle: MySQL and InnoDB schemas, keys and indexes, execution plans, locking and deadlocks, online DDL, replication lag, connection pools and partitioning
intent: |
  using-mysql exists so that a MySQL change an agent proposes is safe on the running server, is proved
  by that server's own evidence, and never drops or deletes data without a person's approval.
---

**`using-mysql`** is the catalog's skill for MySQL and InnoDB: creating or changing tables, columns,
indexes and queries, planning a schema migration or online DDL, reviewing an existing schema or a
claimed improvement, and diagnosing slow queries, bad plans, lock contention, deadlocks, replication
lag and connection exhaustion.[^description] Several of its rules changed between MySQL 5.7, 8.0 and
8.4, so using-mysql has an agent name the version first and define the workload.[^order] A change that
does not show up in the server's own evidence did not apply, so each change is proved with `EXPLAIN`,
lock and connection metrics, and the DDL algorithm the server chose.[^order] Deciding which
tables exist belongs to [designing-databases](designing-databases.md).[^opening][^designing]

## Scope

using-mysql covers the rules InnoDB adds to an engine-neutral data model: schema types and character
sets, primary keys and indexes, partitioning, queries and plans, transactions and locking, online
DDL, connections and replication.[^opening][^description] The rules are written against 8.4 LTS and
InnoDB.[^version] For production, an answer states the rollout, the rollback and the
post-deploy check.[^order]

## Neighboring work

using-mysql declines PostgreSQL, SQLite and engine-independent data modelling.[^description] The
nearby work has one owner each:

| Work | Owner |
|---|---|
| Which tables exist, what identifies a row, and how history and deletion are represented | [designing-databases](designing-databases.md)[^designing] |
| PostgreSQL schemas, indexes, policies and diagnosis | [using-postgres](using-postgres.md)[^postgres] |
| An application that stores data in SQLite | [using-sqlite](using-sqlite.md)[^sqlite] |
| Eager loading in application code through Eloquent | [using-laravel](using-laravel.md)[^laravel] |
| Eager loading and migrations through the Django ORM | [using-django](using-django.md)[^django] |
| The database host: packages, services, disk and memory | [using-ubuntu-server](using-ubuntu-server.md)[^server] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-mysql confirms the server version and storage engine, and names the version an answer assumes. | [Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order) | [validation](../../bench/using-mysql/validation.md) MYS-W07 |
| R2 | using-mysql proves a change with the server's evidence, `EXPLAIN` or `EXPLAIN ANALYZE` before and after, lock and connection metrics and the DDL algorithm chosen, and treats a change that does not show up in that evidence as not applied. | [Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order), [explain-analysis.md, EXPLAIN ANALYZE](../../skills/stacks/using-mysql/references/explain-analysis.md#explain-analyze) | [validation](../../bench/using-mysql/validation.md) MYS-W06 |
| R3 | using-mysql gets explicit human approval before any drop, delete, truncate or partition removal, and states the rollout, rollback and post-deploy check for production. | [Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order), [partitioning.md, Management Operations](../../skills/stacks/using-mysql/references/partitioning.md#management-operations) | Not yet measured |
| R4 | using-mysql gives a write-heavy table a narrow, monotonic primary key and keeps an external UUID in a secondary unique column. | [Schema](../../skills/stacks/using-mysql/SKILL.md#schema), [primary-keys.md, Avoid Random UUID as Clustered PK](../../skills/stacks/using-mysql/references/primary-keys.md#avoid-random-uuid-as-clustered-pk) | [validation](../../bench/using-mysql/validation.md) MYS-W01 |
| R5 | using-mysql uses `utf8mb4`, `DATETIME` for a value that can pass 2038-01-19, `DECIMAL` for money, and a lookup table over an `ENUM` whose set changes. | [Schema](../../skills/stacks/using-mysql/SKILL.md#schema), [data-types.md, Date/Time](../../skills/stacks/using-mysql/references/data-types.md#datetime), [character-sets.md, Always Use utf8mb4](../../skills/stacks/using-mysql/references/character-sets.md#always-use-utf8mb4) | [validation](../../bench/using-mysql/validation.md) MYS-W04 |
| R6 | using-mysql orders a composite index equality columns first, then the range or sort column, and counts the primary key carried by every secondary index. | [Indexing](../../skills/stacks/using-mysql/SKILL.md#indexing), [composite-indexes.md, Column Order: Equality First, Then Range/Sort](../../skills/stacks/using-mysql/references/composite-indexes.md#column-order-equality-first-then-rangesort) | Not yet measured |
| R7 | using-mysql makes an index invisible before dropping it, and treats `performance_schema` usage counters as reset on restart. | [Indexing](../../skills/stacks/using-mysql/SKILL.md#indexing), [index-maintenance.md, Find Unused Indexes](../../skills/stacks/using-mysql/references/index-maintenance.md#find-unused-indexes) | [validation](../../bench/using-mysql/validation.md) MYS-W08 |
| R8 | using-mysql refuses partitioning for a table that needs foreign keys or `FULLTEXT`, and includes the partition columns in every unique key. | [Partitioning](../../skills/stacks/using-mysql/SKILL.md#partitioning), [partitioning.md, Foreign Key Restrictions (InnoDB)](../../skills/stacks/using-mysql/references/partitioning.md#foreign-key-restrictions-innodb) | [validation](../../bench/using-mysql/validation.md) MYS-W05 |
| R9 | using-mysql keeps indexed columns bare in `WHERE`, pages by a cursor instead of a large `OFFSET`, and reads `EXPLAIN` flags as signals to investigate. | [Queries](../../skills/stacks/using-mysql/SKILL.md#queries), [query-optimization-pitfalls.md, Non-Sargable Predicates](../../skills/stacks/using-mysql/references/query-optimization-pitfalls.md#non-sargable-predicates) | Not yet measured |
| R10 | using-mysql stays on `REPEATABLE READ`, switches one session to `READ COMMITTED` only on confirmed gap-lock contention, fixes deadlocks with consistent access order and indexed `WHERE` columns, and retries error 1213 only when the transaction is safe to repeat. | [Transactions and locking](../../skills/stacks/using-mysql/SKILL.md#transactions-and-locking), [isolation-levels.md, Decision Guide](../../skills/stacks/using-mysql/references/isolation-levels.md#decision-guide), [deadlocks.md, Common Causes](../../skills/stacks/using-mysql/references/deadlocks.md#common-causes), [deadlocks.md, Retry Pattern (Error 1213)](../../skills/stacks/using-mysql/references/deadlocks.md#retry-pattern-error-1213) | [validation](../../bench/using-mysql/validation.md) MYS-W02 and MYS-W03 |
| R11 | using-mysql requests the DDL algorithm explicitly so the server fails instead of silently copying the table, and uses an online schema-change tool on very large or hot tables. | [Operations](../../skills/stacks/using-mysql/SKILL.md#operations), [online-ddl.md, Algorithm Spectrum](../../skills/stacks/using-mysql/references/online-ddl.md#algorithm-spectrum), [online-ddl.md, Large Tables (millions+ rows)](../../skills/stacks/using-mysql/references/online-ddl.md#large-tables-millions-rows) | Not yet measured |
| R12 | using-mysql sizes a connection pool from measurement rather than raising `max_connections`, and routes a read that must see a just-committed write to the primary or waits for its GTID. | [Operations](../../skills/stacks/using-mysql/SKILL.md#operations), [connection-management.md, Pool Sizing Formula](../../skills/stacks/using-mysql/references/connection-management.md#pool-sizing-formula), [replication-lag.md, Mitigation Strategies](../../skills/stacks/using-mysql/references/replication-lag.md#mitigation-strategies) | Not yet measured |
| R13 | using-mysql loads for MySQL and InnoDB behavior, including a request that never names MySQL, and stays out of engine-independent modeling and of work where no MySQL behavior is at stake, which MYS-T04 and MYS-T05 test. | [SKILL.md description](../../skills/stacks/using-mysql/SKILL.md) | [validation](../../bench/using-mysql/validation.md) MYS-T01, MYS-T02, MYS-T04, MYS-T05 and MYS-T06 |

## Protected requirements

using-mysql protects four requirements: two data-loss guards and two traps the skill teaches.

- **R3, approval before destroying data.** A data-loss guard:
  [Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order) requires explicit human approval before any drop,
  delete, truncate or partition removal, and gives no further reason.
- **R11, the DDL algorithm requested.** using-mysql's
  [online-ddl.md, Key Rule](../../skills/stacks/using-mysql/references/online-ddl.md#key-rule) gives the reason: a surprise `COPY` on a
  100-million-row table can lock writes for hours.
- **R7, an index made invisible before it is dropped.** [Indexing](../../skills/stacks/using-mysql/SKILL.md#indexing) gives the reason: counters reset on restart, so an index used only by a monthly job looks unused for weeks.
- **R5, `utf8mb4` and `DATETIME`.** [Schema](../../skills/stacks/using-mysql/SKILL.md#schema) gives the reason: MySQL's `utf8`
  cannot store emoji or many CJK characters, and `TIMESTAMP` ends at 2038-01-19.

## Benchmark history

using-mysql has no recorded benchmark: [Benchmark history](../reports/benchmarks.md#using-mysql) lists
none, and `bench/results/` holds no folder for using-mysql.[^validation]

## Known gaps

using-mysql's validation record defines trigger and workflow cases but marks none passed: the Claude
Code sample is pending and Codex has not been run.[^validation] No case runs against a live MySQL server, so the
cases grade the decision, the cited mechanism and the proof demanded rather than observed
plans.[^validation] R3, R6, R9, R11 and R12 are not yet measured: MYS-T01 and MYS-T06 grade only
whether using-mysql loads, not the query rules or the DDL algorithm.[^validation] MYS-W06 grades
rejecting a fluent assurance and MYS-W07 stopping to name an unknown version, which go beyond what
[Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order) instructs.[^validation][^order]
No case tests R13's PostgreSQL or SQLite exclusion.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-mysql/SKILL.md) loads the skill for
    creating, changing, reviewing or diagnosing MySQL tables, indexes, queries, DDL, locking,
    replication and connections, and declines PostgreSQL, SQLite and engine-independent modelling.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-mysql/SKILL.md#use-mysql) leaves
    engine-neutral modelling to an earlier decision and keeps what InnoDB adds to it.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-mysql/SKILL.md#work-in-this-order)
    confirms the version, defines the workload, proves a change with the server's evidence, and
    states rollout, rollback and the post-deploy check.
[^version]: [sources.md, Version scope](../../skills/stacks/using-mysql/references/sources.md#version-scope)
    writes the rules against 8.4 LTS and InnoDB.
[^designing]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for engine-neutral relational modelling and declines engine-specific SQL and index tuning.
[^postgres]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) loads for
    PostgreSQL and declines MySQL.
[^sqlite]: [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) loads for applications
    that store data in SQLite.
[^laravel]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for Laravel
    backend behavior including Eloquent query counts.
[^django]: [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md) loads for Django
    applications including ORM query counts and migrations.
[^server]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads for
    work on an Ubuntu or Debian server, databases on the host included.
[^validation]: [validation.md](../../bench/using-mysql/validation.md) lists cases MYS-T01, MYS-T02,
    MYS-T04 to MYS-T06 and MYS-W01 to MYS-W08, marks no case passed, and says under Limits that no case runs against a live MySQL server.
