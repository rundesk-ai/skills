---
title: designing-databases
subtitle: engine-neutral relational modeling, from normalization, keys and constraints to history, deletion, sensitive data and proving a shape at volume
intent: |
  designing-databases exists so that the tables an agent designs hold the truth by themselves,
  survive the queries and growth they must serve, and outlive the engine they first run on.
---

**`designing-databases`** is the catalog's skill for shaping or reviewing a relational data model
before or across the choice of engine.[^description] A schema survives every migration run on
it, because the application is written against its shape, so a modeling mistake outlives the engine
it was made on.[^opening]
designing-databases gives an agent engine-neutral modeling rules, the trade-off each shape makes,
and how to prove a shape before committing to it.[^description] Engine work, from index types to
online DDL, belongs to the engine's own skill, such as [using-postgres](using-postgres.md).[^scope][^engines]

## Scope

designing-databases covers the model: what the tables are, what identifies a row, which
relationships exist, and how time and deletion are represented.[^opening] Its rules reach
normalization, keys, relationships, constraints, polymorphic, hierarchical and temporal data, audit
trails, soft deletes, optimistic locking, keyset pagination, JSON columns, and the choice of a shape
against the queries and growth it must survive.[^description] When a modeling decision has an index
or locking consequence, designing-databases names the consequence and leaves how the engine serves
it to the engine.[^scope]

## Neighboring work

designing-databases declines engine-specific SQL, index tuning and database operations.[^description]
Naming is shared: naming-software-terms' description lists naming a table, while
designing-databases' naming reference owns the forms of tables, columns, keys, indexes, constraints
and stored enum values and leaves cross-layer terminology to wider naming guidance, so a request to
name a table matches both skills' triggers, an open overlap.[^naming-terms][^schema-naming] The rest
of the nearby work has one owner each:

| Work | Owner |
|---|---|
| PostgreSQL types, indexes, row-level security, plans and pooling | [using-postgres](using-postgres.md)[^engines] |
| MySQL indexes, online DDL, locking and replication | [using-mysql](using-mysql.md)[^engines] |
| SQLite affinity, WAL, the single writer and the database file | [using-sqlite](using-sqlite.md)[^engines] |
| Migrations and models written in a framework's ORM | the framework's skill, such as [using-laravel](using-laravel.md) or [using-django](using-django.md)[^frameworks] |
| The HTTP API that exposes the data | [designing-apis](designing-apis.md)[^apis] |
| Terms that cross the schema, the code and the interface | [naming-software-terms](naming-software-terms.md)[^naming-terms] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-databases starts at third normal form, turns a repeating group or a list in a column into a table, and splits a wide, mostly null table by dependency. | [Normalization](../../skills/design/designing-databases/SKILL.md#normalization), [Common Mistakes](../../skills/design/designing-databases/SKILL.md#common-mistakes) | [validation](../../bench/designing-databases/validation.md) DBD-W01 |
| R2 | designing-databases denormalizes only from a measurement, and declares a derived value as derived, with its freshness and the job or trigger that keeps it true, tested against a recount. | [Normalization](../../skills/design/designing-databases/SKILL.md#normalization), [design-for-performance.md, Separate the read shape from the write shape deliberately](../../skills/design/designing-databases/references/design-for-performance.md#separate-the-read-shape-from-the-write-shape-deliberately), [advanced-patterns.md, Denormalization](../../skills/design/designing-databases/references/advanced-patterns.md#denormalization) | [validation](../../bench/designing-databases/validation.md) DBD-W02 |
| R3 | designing-databases names each column as one fact about one row, qualifies a generic word such as `status` or `type`, and follows the stack's conventions without mixing two in one schema. | [Naming](../../skills/design/designing-databases/SKILL.md#naming), [naming.md, Columns](../../skills/design/designing-databases/references/naming.md#columns), [naming.md, Follow the stack, then be consistent](../../skills/design/designing-databases/references/naming.md#follow-the-stack-then-be-consistent) | [validation](../../bench/designing-databases/validation.md) DBD-W03 |
| R4 | designing-databases gives every table a primary key, keeps the surrogate key apart from a unique business key, and keeps a required random UUID in its own unique column beside a narrow, ordered internal key. | [Keys and Identity](../../skills/design/designing-databases/SKILL.md#keys-and-identity), [design-for-performance.md, Choose keys for what they do to every other structure](../../skills/design/designing-databases/references/design-for-performance.md#choose-keys-for-what-they-do-to-every-other-structure) | [validation](../../bench/designing-databases/validation.md) DBD-W04 |
| R5 | designing-databases puts a foreign key with a chosen `ON DELETE` action on every reference, a junction table under every many-to-many relationship, and `NOT NULL`, `UNIQUE` and `CHECK` constraints in the database rather than only in application code. | [Relationships](../../skills/design/designing-databases/SKILL.md#relationships), [Constraints](../../skills/design/designing-databases/SKILL.md#constraints) | Not yet measured |
| R6 | designing-databases states the trade-off of each polymorphic shape, including that a type-and-id pair has no foreign key and moves integrity into application code. | [Polymorphism and Inheritance](../../skills/design/designing-databases/SKILL.md#polymorphism-and-inheritance), [advanced-patterns.md, Polymorphic Associations](../../skills/design/designing-databases/references/advanced-patterns.md#polymorphic-associations) | [validation](../../bench/designing-databases/validation.md) DBD-W05 |
| R7 | designing-databases enforces one current version with a partial unique index rather than `UNIQUE(key, valid_to)`, keeps an audit log apart from a version history, models a soft delete as `deleted_at` with a decision on its unique values, and meets an erasure request with real deletion or anonymization. | [History and Time](../../skills/design/designing-databases/SKILL.md#history-and-time), [Deletion](../../skills/design/designing-databases/SKILL.md#deletion), [security-examples.md, Retention and Erasure](../../skills/design/designing-databases/references/security-examples.md#retention-and-erasure) | Not yet measured |
| R8 | designing-databases pages a growing list by keyset over a total sort order, the sort column and the primary key together, never by `OFFSET`. | [Pagination](../../skills/design/designing-databases/SKILL.md#pagination), [advanced-patterns.md, Pagination](../../skills/design/designing-databases/references/advanced-patterns.md#pagination) | Not yet measured |
| R9 | designing-databases designs from the queries the schema must serve and proves the shape at representative volume by reading the plans, stating the assumption when no measurement exists yet. | [Guardrails](../../skills/design/designing-databases/SKILL.md#guardrails), [design-for-performance.md, Start from the access paths, not the entities](../../skills/design/designing-databases/references/design-for-performance.md#start-from-the-access-paths-not-the-entities), [design-for-performance.md, Prove the shape before committing to it](../../skills/design/designing-databases/references/design-for-performance.md#prove-the-shape-before-committing-to-it) | [validation](../../bench/designing-databases/validation.md) DBD-W06 |
| R10 | designing-databases keeps the model engine-neutral, names the consequence a decision has on the engine without answering it, and surfaces that a planned partition key constrains the primary key from the first migration. | [Scope](../../skills/design/designing-databases/SKILL.md#scope), [design-for-performance.md, Let time and volume into the design](../../skills/design/designing-databases/references/design-for-performance.md#let-time-and-volume-into-the-design) | [validation](../../bench/designing-databases/validation.md) DBD-T07, DBD-W07 and DBD-W08 |
| R11 | designing-databases sequences a schema change so every intermediate state is valid for the code running against it, and gets explicit human approval before a migration that drops a column or table or rewrites data, or one run without a tested restore. | [Guardrails](../../skills/design/designing-databases/SKILL.md#guardrails), [advanced-patterns.md, Schema Change](../../skills/design/designing-databases/references/advanced-patterns.md#schema-change) | Not yet measured |
| R12 | designing-databases stores a slow password hash and never a plaintext password, a hash of each session token, a processor token in place of a card number, and scopes every unique constraint in a multi-tenant schema to the tenant. | [security-examples.md, Credentials](../../skills/design/designing-databases/references/security-examples.md#credentials), [security-examples.md, PII](../../skills/design/designing-databases/references/security-examples.md#pii), [security-examples.md, Tenant Isolation](../../skills/design/designing-databases/references/security-examples.md#tenant-isolation) | Not yet measured |
| R13 | designing-databases models optimistic locking as a `version` column checked in the `WHERE` clause, leaves pessimistic locking to the engine, stores money in integer minor units or an exact decimal, and stores timestamps in UTC with a zone. | [Concurrency in the Model](../../skills/design/designing-databases/SKILL.md#concurrency-in-the-model), [Common Mistakes](../../skills/design/designing-databases/SKILL.md#common-mistakes) | Not yet measured |
| R14 | designing-databases loads for engine-independent modeling, including a comma-separated tag column and adding an audit trail and soft deletes, and stays out of renaming an interface label backed by a database. | [SKILL.md description](../../skills/design/designing-databases/SKILL.md) | [validation](../../bench/designing-databases/validation.md) DBD-T01, DBD-T02, DBD-T05 and DBD-T06 |

## Protected requirements

designing-databases protects three requirements: a data-loss guard, a security and privacy rule,
and a trap the skill teaches.

- **R11, approval before destructive migrations.** The Guardrails section requires explicit human
  approval before any migration that drops a column, drops a table or rewrites data, and the Schema
  Change section gives the reason: a column dropped in the release that stopped using it has no
  rollback, because the data is gone.
- **R12, credentials, card data and tenant scope.** security-examples.md gives the reason: a schema
  with a `password` column has already lost, whatever the application does, and an unscoped
  `UNIQUE(slug)` lets one tenant's data collide with another's.
- **R7, one current version and real erasure.** The History and Time section gives the reason for
  the trap: `UNIQUE(business_key, valid_to)` does not enforce one current version, because nulls do
  not collide; and the Deletion section requires real deletion or anonymization for an erasure
  request, not a flag.

## Benchmark history

designing-databases' results are listed in
[Benchmark history](../reports/benchmarks.md#designing-databases); no benchmark has been recorded,
and its validation record marks no case as passed.[^validation]

## Known gaps

designing-databases has never been run against its cases: the validation record lists every case as
pending on Claude Code and not run on Codex.[^validation] R5, R7, R8, R11, R12 and R13 are marked Not
yet measured, because no workflow case grades constraints, history and deletion, pagination, schema
change and its approval, sensitive data, or concurrency, money and timestamps; DBD-T06 checks only that the skill loads for an audit
trail and soft deletes. DBD-T07 expects the skill to compose with the engine's skill, which only a
run with both installed can show. The validation record grades the model decision, not the SQL
dialect.[^validation]

[^description]: [SKILL.md, description](../../skills/design/designing-databases/SKILL.md) loads the
    skill for shaping or reviewing a relational data model before or across engine choice, supplies
    engine-neutral rules, trade-offs and proof, and declines engine-specific SQL, index tuning and
    database operations.
[^opening]: [SKILL.md, opening](../../skills/design/designing-databases/SKILL.md#design-databases)
    names the tables, row identity, relationships, time and deletion as decisions that outlive the
    engine.
[^scope]: [SKILL.md, Scope](../../skills/design/designing-databases/SKILL.md#scope) leaves index
    types, locking, online DDL, pools and row-level security to the engine, and names a decision's
    engine consequence without answering it.
[^schema-naming]: [naming.md](../../skills/design/designing-databases/references/naming.md#naming-schema-objects)
    covers the forms a schema needs and leaves one canonical term across code, API and interface to
    wider naming guidance.
[^validation]: [validation.md](../../bench/designing-databases/validation.md) lists trigger cases
    DBD-T01, DBD-T02 and DBD-T05 to DBD-T07 and workflow cases DBD-W01 to DBD-W08, records Claude
    Code as pending and Codex as not run, marks no case passed, and grades the model decision rather
    than dialect.
[^engines]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md),
    [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) load for each engine's
    tables, indexes, migrations and diagnosis, and each declines engine-independent data modeling.
[^frameworks]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for
    Eloquent and migrations, and [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md)
    for Django models and migrations.
[^apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) loads for designing
    an HTTP API and leaves the data model behind it to others.
[^naming-terms]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for naming a field, table, endpoint, event or status and for one term per concept across
    layers.
