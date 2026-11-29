---
title: using-sqlite
subtitle: SQLite as a file-backed, dynamically typed, single-writer engine, its connection settings, live backups, migrations and query plans
intent: |
  using-sqlite exists so that an application storing data in SQLite keeps its file, its constraints
  and its backups intact, by following the rules of an embedded single-writer engine instead of
  treating it as a small client/server database.
---

**`using-sqlite`** is the catalog's skill for an application that stores its data in
SQLite.[^description] using-sqlite treats SQLite as an embedded engine working on files, so its file
lifecycle, connection settings, dynamic typing and single-writer model decide what a safe design
is.[^opening] Which tables exist and what identifies a row are decided before using-sqlite loads, by
engine-neutral modelling in [designing-databases](designing-databases.md).[^opening][^modelling]

## Scope

using-sqlite covers designing, querying, reviewing, migrating, tuning, backing up, verifying and
diagnosing a SQLite database: the embedded file lifecycle, type affinity and strict tables, foreign
keys, transactions, WAL and single-writer behavior, integrity checks, full-text search, lock
contention, and filesystem constraints.[^description] using-sqlite keeps each area's detail in its own
reference file and has the agent load only the depth the work needs.[^depth]

## Neighboring work

using-sqlite stops at a client/server database and at engine-independent data modelling.[^description]
The nearby work has one owner each:

| Work | Owner |
|---|---|
| Tables, keys, relationships and history before the engine is chosen | [designing-databases](designing-databases.md)[^modelling] |
| PostgreSQL schemas, policies, pooling and plans | [using-postgres](using-postgres.md)[^postgres] |
| MySQL and InnoDB schemas, indexes and operations | [using-mysql](using-mysql.md)[^mysql] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-sqlite confirms SQLite fits the workload, choosing a client/server database when many machines need direct access or concurrent writers cannot wait, and never puts a WAL database on a network filesystem. | [Confirm SQLite fits](../../skills/stacks/using-sqlite/SKILL.md#confirm-sqlite-fits) | [validation](../../bench/using-sqlite/validation.md) SQL-W08 |
| R2 | using-sqlite reads the running library's version and the database's settings with `sqlite_version()` and `PRAGMA` queries before changing the schema or code, and states the minimum version for any syntax it uses. | [Inspect before changing](../../skills/stacks/using-sqlite/SKILL.md#inspect-before-changing) | [validation](../../bench/using-sqlite/validation.md) SQL-W05 and SQL-W07 |
| R3 | using-sqlite sets `foreign_keys = ON` and a `busy_timeout` on every new connection, pooled ones included, and verifies both. | [Apply the connection contract](../../skills/stacks/using-sqlite/SKILL.md#apply-the-connection-contract), [schema-and-types.md, Enforce foreign keys completely](../../skills/stacks/using-sqlite/references/schema-and-types.md#enforce-foreign-keys-completely) | [validation](../../bench/using-sqlite/validation.md) SQL-W02 |
| R4 | using-sqlite explains that a declared column type selects an affinity rather than rejecting other values, and offers `STRICT` tables where the runtime is SQLite 3.37 or newer. | [schema-and-types.md, Design for SQLite's type system](../../skills/stacks/using-sqlite/references/schema-and-types.md#design-for-sqlites-type-system) | [validation](../../bench/using-sqlite/validation.md) SQL-W01 |
| R5 | using-sqlite keeps write transactions short and uses `BEGIN IMMEDIATE` for a read-then-write unit, because one writer per file is the limit and a larger pool adds no write throughput. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants), [transactions-and-wal.md, Work with one writer](../../skills/stacks/using-sqlite/references/transactions-and-wal.md#work-with-one-writer) | [validation](../../bench/using-sqlite/validation.md) SQL-W03 |
| R6 | using-sqlite binds every value and takes runtime-selected identifiers and sort directions from exact allow-lists. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants) | Not yet measured |
| R7 | using-sqlite never moves, renames, deletes or copies the database, journal, WAL or shared-memory files under open connections, and backs up a live database through the online backup API or `VACUUM INTO`. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants), [operations-and-backups.md, Back up through SQLite](../../skills/stacks/using-sqlite/references/operations-and-backups.md#back-up-through-sqlite) | [validation](../../bench/using-sqlite/validation.md) SQL-W04 |
| R8 | using-sqlite proves a backup by opening it independently and running `quick_check`, `foreign_key_check` and row checks, and rehearses a restore into a new path. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants), [operations-and-backups.md, Verify and restore deliberately](../../skills/stacks/using-sqlite/references/operations-and-backups.md#verify-and-restore-deliberately) | [validation](../../bench/using-sqlite/validation.md) SQL-W06 |
| R9 | using-sqlite runs destructive schema work only from a verified backup, through the documented table-rebuild sequence, with foreign-key and integrity checks before it reports success. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants), [migrations-and-integrity.md, Rebuild a table with the safe sequence](../../skills/stacks/using-sqlite/references/migrations-and-integrity.md#rebuild-a-table-with-the-safe-sequence) | Not yet measured |
| R10 | using-sqlite measures a query change with representative data and `EXPLAIN QUERY PLAN`, and adds no index or `PRAGMA` only because it is commonly recommended. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants), [queries-and-indexes.md, Read the plan, not just timing](../../skills/stacks/using-sqlite/references/queries-and-indexes.md#read-the-plan-not-just-timing) | Not yet measured |
| R11 | using-sqlite loads for an application storing data in SQLite, including a `database is locked` error and a live backup, and stays out of a PostgreSQL pool and engine-free modelling. | [SKILL.md description](../../skills/stacks/using-sqlite/SKILL.md) | [validation](../../bench/using-sqlite/validation.md) SQL-T01, SQL-T02, SQL-T03, SQL-T04 and SQL-T05 |
| R12 | using-sqlite indexes every child-key column, because SQLite does not create those indexes. | [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants) | Not yet measured |

## Protected requirements

using-sqlite protects five requirements: four data-loss guards and one security rule.

- **R1, no WAL database on a network filesystem.** A data-loss guard:
  [Confirm SQLite fits](../../skills/stacks/using-sqlite/SKILL.md#confirm-sqlite-fits) and using-sqlite's
  [transactions-and-wal.md, Choose rollback journal or WAL intentionally](../../skills/stacks/using-sqlite/references/transactions-and-wal.md#choose-rollback-journal-or-wal-intentionally)
  forbid it and give no further reason.
- **R7, no file touched under open connections.** using-sqlite's
  [operations-and-backups.md, Back up through SQLite](../../skills/stacks/using-sqlite/references/operations-and-backups.md#back-up-through-sqlite)
  gives the reason: copying
  the main file alone can lose committed data or produce a corrupt snapshot.
- **R8, a backup proved by restore.** using-sqlite's
  [operations-and-backups.md, Verify and restore deliberately](../../skills/stacks/using-sqlite/references/operations-and-backups.md#verify-and-restore-deliberately)
  gives the reason: an untested backup
  is only a file.
- **R9, destructive schema work from a verified backup.** A data-loss guard: [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants) requires a
  verified backup and gives no further reason, and using-sqlite's
  [migrations-and-integrity.md, Rebuild a table with the safe sequence](../../skills/stacks/using-sqlite/references/migrations-and-integrity.md#rebuild-a-table-with-the-safe-sequence)
  keeps the original database and the backup until the post-migration checks and the application's
  smoke checks pass.
- **R6, bound values and allow-listed identifiers.** [Preserve the engine invariants](../../skills/stacks/using-sqlite/SKILL.md#preserve-the-engine-invariants) gives the reason:
  parameters cannot represent SQL syntax.

## Benchmark history

using-sqlite has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-sqlite): `bench/results/using-sqlite/` holds no
file, and the validation record lists Claude Code as pending and Codex as not run.[^validation]

## Known gaps

using-sqlite has never been measured: no case in the validation record is marked passed, and no case
runs against a live filesystem under contention, so SQL-W03 and SQL-W08 grade only the decision and
the limitation named.[^validation] R6, R9, R10 and R12 have no case, and the cases carry one
expected behavior each rather than rubric items.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-sqlite/SKILL.md) loads using-sqlite
    for an application that stores data in SQLite, lists the areas it covers, and declines a
    client/server database and engine-independent modelling.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-sqlite/SKILL.md#use-sqlite) treats SQLite as
    an embedded engine on files and leaves engine-neutral modelling to be decided first.
[^depth]: [SKILL.md, Load only the needed depth](../../skills/stacks/using-sqlite/SKILL.md#load-only-the-needed-depth)
    names the reference file for each area.
[^modelling]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for an engine-neutral relational model and declines engine-specific SQL and operations.
[^postgres]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) loads for
    PostgreSQL tables, policies, pooling and SQL, and declines SQLite.
[^mysql]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) loads for MySQL and InnoDB
    work, and declines SQLite.
[^validation]: [validation.md](../../bench/using-sqlite/validation.md) lists trigger cases SQL-T01 to
    T05 and workflow cases SQL-W01 to W08, each with one expected behavior; under Provider evidence,
    Claude Code pending, Codex not run and no case marked passed; and
    under Limits, no case run against a live filesystem under contention.
