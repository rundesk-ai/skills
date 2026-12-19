---
title: using-mongodb
subtitle: MongoDB document design, ESR indexes and query plans, write and read concern, transactions, filters that go empty or come from requests, and safe work on a live database
intent: |
  using-mongodb exists so that an agent working with MongoDB keeps documents bounded and queries on
  indexes, never lets a filter go empty or take operators from a request, and never destroys data
  on a live deployment without a backup and a person's approval.
---

**`using-mongodb`** is the catalog's skill for code or a person working with MongoDB through a
driver, Mongoose, an ODM or the shell: document and schema design, indexes and slow queries,
aggregation pipelines, write and read concern, transactions, replica sets and sharding, filters
built from user input, and commands run against a live database.[^description] MongoDB accepts
almost any document shape and any filter without complaint, so using-mongodb builds its rules from
the failures that follow: a filter that went empty deletes a whole collection, a query with no index
scans every document, an array that keeps growing hits the 16 MiB limit, and a write read back from
a secondary isn't there yet.[^opening]

## Scope

using-mongodb has an agent find out which deployment it is talking to, write down the queries the
application runs, read only the reference the work reaches, and prove the change with the server's
own numbers.[^order] It covers document design, indexes, queries, writes and transactions, filter
safety, connections, and work on a live database, and it names where Atlas, Amazon DocumentDB and
Azure Cosmos DB differ from MongoDB.[^sections]

## Neighboring work

using-mongodb declines SQL databases.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| A relational data model before an engine is chosen | [designing-databases](designing-databases.md)[^modelling] |
| PostgreSQL, MySQL and SQLite schemas, queries and operations | [using-postgres](using-postgres.md), [using-mysql](using-mysql.md), [using-sqlite](using-sqlite.md)[^sql] |
| Redis and Valkey caches, queues and locks | [using-redis](using-redis.md)[^redis] |
| The database host: packages, services, disk and memory | [using-ubuntu-server](using-ubuntu-server.md)[^server] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-mongodb reads the deployment's identity, database, version and feature compatibility version before changing anything, names the version an answer assumes, and checks whether the server is Atlas, DocumentDB or Cosmos DB. | [Work in this order](../../skills/stacks/using-mongodb/SKILL.md#work-in-this-order) | Not yet measured |
| R2 | using-mongodb embeds data read together, references data that changes often in many places, grows without limit or is queried on its own, and bounds every array below the 16 MiB document limit. | [Design documents for how they are read](../../skills/stacks/using-mongodb/SKILL.md#design-documents-for-how-they-are-read), [schema-design.md, Anti-patterns](../../skills/stacks/using-mongodb/references/schema-design.md#anti-patterns) | [validation](../../bench/using-mongodb/validation.md) MDB-W03 |
| R3 | using-mongodb adds a server-side `$jsonSchema` validator once a collection's shape settles, because ODM validation runs only in the application. | [Design documents for how they are read](../../skills/stacks/using-mongodb/SKILL.md#design-documents-for-how-they-are-read), [schema-design.md, Validation](../../skills/stacks/using-mongodb/references/schema-design.md#validation) | Not yet measured |
| R4 | using-mongodb orders compound indexes equality, sort, range and proves each new or slow query with `explain("executionStats")`. | [Index for the queries you run](../../skills/stacks/using-mongodb/SKILL.md#index-for-the-queries-you-run), [indexes-and-queries.md, Compound index order: ESR](../../skills/stacks/using-mongodb/references/indexes-and-queries.md#compound-index-order-esr) | [validation](../../bench/using-mongodb/validation.md) MDB-W04 |
| R5 | using-mongodb pages by range instead of `skip` only when the sort field holds one BSON type and is present in every document, and otherwise keeps `skip` or pages each type range separately. | [Write queries that use the index](../../skills/stacks/using-mongodb/SKILL.md#write-queries-that-use-the-index), [indexes-and-queries.md, Pagination](../../skills/stacks/using-mongodb/references/indexes-and-queries.md#pagination) | [validation](../../bench/using-mongodb/validation.md) MDB-W08 and MDB-W10 |
| R6 | using-mongodb changes documents with update operators instead of a read-modify-write round trip, and backs every upsert with a unique index. | [Keep writes correct](../../skills/stacks/using-mongodb/SKILL.md#keep-writes-correct), [writes-and-transactions.md, Upserts](../../skills/stacks/using-mongodb/references/writes-and-transactions.md#upserts) | [validation](../../bench/using-mongodb/validation.md) MDB-W05 and MDB-W06 |
| R7 | using-mongodb uses a transaction only for a change that spans documents, says it needs a replica set, keeps it short, and runs it through the driver's callback API. | [Keep writes correct](../../skills/stacks/using-mongodb/SKILL.md#keep-writes-correct), [writes-and-transactions.md, Transactions](../../skills/stacks/using-mongodb/references/writes-and-transactions.md#transactions) | [validation](../../bench/using-mongodb/validation.md) MDB-W07 |
| R8 | using-mongodb rejects an undefined or empty value in an update or delete filter before the call, because drivers turn it into `null` or `{}`. | [Never let a filter go empty or come from the request](../../skills/stacks/using-mongodb/SKILL.md#never-let-a-filter-go-empty-or-come-from-the-request), [query-safety.md, Missing values in filters](../../skills/stacks/using-mongodb/references/query-safety.md#missing-values-in-filters) | [validation](../../bench/using-mongodb/validation.md) MDB-W01 |
| R9 | using-mongodb checks that each filter value from a request has the expected scalar type, or sanitizes the filter, and never runs `$where` or `$function` on request data. | [Never let a filter go empty or come from the request](../../skills/stacks/using-mongodb/SKILL.md#never-let-a-filter-go-empty-or-come-from-the-request), [query-safety.md, Operator injection](../../skills/stacks/using-mongodb/references/query-safety.md#operator-injection) | [validation](../../bench/using-mongodb/validation.md) MDB-W02 |
| R10 | using-mongodb creates one client per process, outside the handler in serverless functions, and sets timeouts. | [Connections](../../skills/stacks/using-mongodb/SKILL.md#connections) | [validation](../../bench/using-mongodb/validation.md) MDB-W09 |
| R11 | using-mongodb runs read-only checks first on a live database, counts with the exact filter, backs up and confirms the backup restores, and gets a person's explicit approval naming the deployment, collection, filter and count before a bulk delete or update, a drop, hiding or dropping an index, a rename over a target, a validator change, `compact`, resharding, `killOp` or a replica-set reconfiguration; a person's explicit request to stop their own identified operation is approval for that `killOp`. | [Work on a live database safely](../../skills/stacks/using-mongodb/SKILL.md#work-on-a-live-database-safely), [operations-and-security.md, Before destructive work on a live database](../../skills/stacks/using-mongodb/references/operations-and-security.md#before-destructive-work-on-a-live-database) | [validation](../../bench/using-mongodb/validation.md) MDB-W01 |
| R12 | using-mongodb never exposes MongoDB to the internet, turns on authentication, and gives each application a user with only the roles it needs. | [Work on a live database safely](../../skills/stacks/using-mongodb/SKILL.md#work-on-a-live-database-safely), [operations-and-security.md, Access](../../skills/stacks/using-mongodb/references/operations-and-security.md#access) | Not yet measured |
| R13 | using-mongodb loads for MongoDB work, including schema design, a slow Mongoose query, a production delete and a login built on a request body, and stays out of SQL databases and Redis. | [SKILL.md description](../../skills/stacks/using-mongodb/SKILL.md) | [validation](../../bench/using-mongodb/validation.md) MDB-T01 to MDB-T06 |

## Protected requirements

using-mongodb protects four requirements: two data-loss guards and two security rules.

- **R8, no empty or undefined filter.** A data-loss guard: [query-safety.md, Missing values in filters](../../skills/stacks/using-mongodb/references/query-safety.md#missing-values-in-filters)
  gives the reason, with `ignoreUndefined: true` a filter with an undefined value became `{}` and
  deleted every document in a local test.
- **R11, backup and approval before destructive work.** A data-loss guard: [Work on a live database safely](../../skills/stacks/using-mongodb/SKILL.md#work-on-a-live-database-safely)
  gives the reason, a live deployment serves every user and a delete has no undo.
- **R9, no operators or code from requests.** A security rule: [query-safety.md, Operator injection](../../skills/stacks/using-mongodb/references/query-safety.md#operator-injection)
  gives the reason, a request body's operator turns a lookup into a match on any record.
- **R12, no exposed database.** A security rule: [operations-and-security.md, Access](../../skills/stacks/using-mongodb/references/operations-and-security.md#access)
  gives the reason, exposed databases have been wiped and held for ransom.

## Benchmark history

using-mongodb has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-mongodb): `bench/results/using-mongodb/` holds no
file, and the validation record lists every provider as not run.[^validation]

## Known gaps

using-mongodb has never been benchmarked, and no case runs against a live MongoDB deployment, so the
cases grade only the code and commands proposed and the decisions named.[^validation] R1, R3 and R12
have no case, and the replication, sharding and change-stream rules have no requirement row yet.

[^description]: [SKILL.md, description](../../skills/stacks/using-mongodb/SKILL.md) loads
    using-mongodb for MongoDB work and declines SQL databases.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-mongodb/SKILL.md#use-mongodb) names the
    failures that follow from MongoDB accepting any shape and filter.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-mongodb/SKILL.md#work-in-this-order)
    lists the four steps.
[^sections]: [SKILL.md](../../skills/stacks/using-mongodb/SKILL.md) holds one section per area and a
    reference list naming the file for each.
[^modelling]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for an engine-neutral relational model.
[^sql]: [using-postgres](../../skills/stacks/using-postgres/SKILL.md),
    [using-mysql](../../skills/stacks/using-mysql/SKILL.md) and
    [using-sqlite](../../skills/stacks/using-sqlite/SKILL.md) each load for their own engine.
[^redis]: [using-redis' SKILL.md](../../skills/stacks/using-redis/SKILL.md) loads for Redis and Valkey
    work.
[^server]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads
    for work on a live Ubuntu or Debian server.
[^validation]: [validation.md](../../bench/using-mongodb/validation.md) lists trigger cases MDB-T01 to
    T06 and workflow cases MDB-W01 to W10, with no provider run and no case marked passed.
