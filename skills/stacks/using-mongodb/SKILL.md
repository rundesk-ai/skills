---
name: using-mongodb
description: Use when code or a person works with MongoDB, through a driver, Mongoose, an ODM or the shell, including document and schema design, embedding or referencing, indexes and slow queries, aggregation pipelines, write and read concern, transactions, replica sets and sharding, filters built from user input, and commands run against a live database. It supplies the defaults and traps of a document database and a safe order for touching production data. Do not use for SQL databases.
---

# Use MongoDB

MongoDB stores documents shaped by how the application reads them, and it accepts almost any shape
and any filter without complaint. That flexibility is where its failures come from: a filter that
went empty deletes a whole collection, a query with no index scans every document, an array that
keeps growing hits the 16 MiB document limit, and a write read back from a secondary isn't there
yet. The rules here keep documents bounded, queries on indexes, filters exact, and an agent from
destroying data on a live deployment.

## Work in this order

1. **Find out which deployment you are talking to.** Read before writing anything:

   ```js
   db.hello()            // me, setName (absent on a standalone), isWritablePrimary, msg: "isdbgrid" on mongos
   db.getName()          // the database this shell or client is using
   db.version()
   db.adminCommand({ getParameter: 1, featureCompatibilityVersion: 1 })
   ```

   Several defaults changed between 5.0, 7.0, 8.0 and 9.0, so name the version an answer assumes.
   Atlas restricts some admin commands, and Amazon DocumentDB and Azure Cosmos DB only emulate the
   MongoDB API with real gaps; check which one it is before relying on a feature.
2. **Write down the queries the application runs**, with their filters, sorts and how often they
   run. Document shape and indexes both follow from that list.
3. **Read only the reference the work reaches** (listed at the end).
4. **Prove the change with the server's own numbers**: `explain("executionStats")` before and after,
   `$indexStats`, the profiler or slow-query log. A fix the server's numbers don't show did not
   apply.

## Design documents for how they are read

- **Embed what is read together**, and reference what changes often in many places, grows without
  limit, or is queried on its own. One read of one document needs no join and no transaction.
- **Bound every array.** An array that grows with time or usage slows its indexes and ends at the
  16 MiB document limit. Embed the newest N items and keep the rest in their own collection.
- **Keep one collection per kind of thing**, not one per tenant, day or user. Every collection
  carries its own indexes and files, and thousands of them strain the server.
- **Add a `$jsonSchema` validator once a collection's shape settles.** Mongoose and other ODMs
  validate only in the application; any other writer, script or shell skips them.
- **Put a `schemaVersion` field on documents whose shape will change**, and make readers handle
  every version still stored.

Read [schema-design.md](references/schema-design.md) for embedding against referencing, the
anti-patterns, design patterns, limits and validation levels.

## Index for the queries you run

- **Order compound index fields equality, sort, range (ESR).** `$ne`, `$nin` and `$regex` count as
  range. An index in the wrong order still shows `IXSCAN` while examining far more keys than it
  returns.
- **Check every new or slow query with `explain("executionStats")`.** `COLLSCAN` means a full scan.
  A good plan has `totalKeysExamined` and `totalDocsExamined` close to `nReturned`.
- **Keep only indexes a query uses.** Each one slows every write and takes memory. Before dropping
  one, check `$indexStats` on every node, then hide it and watch before you drop it.
- **Build indexes deliberately on production**, from a migration or script, not from application
  start-up (turn Mongoose's `autoIndex` off). A build adds load and can stall when a voting member
  is down.

Read [indexes-and-queries.md](references/indexes-and-queries.md) for index types, builds, regex,
collation, pagination and aggregation.

## Write queries that use the index

- **Anchor regexes**: `^prefix` with no `i` flag can use an index; anything else scans. For
  case-insensitive matching, create an index with a collation and send the same collation on the
  query.
- **Page by a range instead of `skip` only when the sort field has one BSON type and is present in
  every document.** `skip(n)` walks past every skipped document, but a range filter (`$gt`, `$lt`)
  matches only values of the bound's type while the sort walks every type, so a range page
  silently stops before documents of another type or with the field missing. Otherwise keep `skip`,
  or page each type range on its own.
- **Put `$match` and `$sort` first in an aggregation**, and index the `foreignField` of every
  `$lookup`.

## Keep writes correct

- **Change a document with update operators** (`$set`, `$inc`, `$push` with `$slice`), not by
  reading it, changing it in code and writing it back: a single-document update is atomic, and the
  round trip lets another writer's change be lost.
- **Keep the default write concern, `w: "majority"`.** Lower values acknowledge writes a failover
  can roll back, and a primary-secondary-arbiter set can lower the default without anyone asking.
- **Read from the primary when the read must see a recent write.** Secondaries lag; reads from them
  can be stale unless the code uses a causally consistent session with majority reads and writes.
- **Back every upsert with a unique index** on its filter fields, or concurrent upserts insert
  duplicates.
- **Use a transaction only when a change must span documents**, keep it short, and run it through
  the driver's callback API so it retries. A standalone server refuses transactions; they need a
  replica set.

Read [writes-and-transactions.md](references/writes-and-transactions.md) for write and read concern,
read preference, retryable writes, bulk writes and transactions.

## Never let a filter go empty or come from the request

A filter decides what an update or delete touches, and MongoDB applies an empty one to every
document.

- **Reject an undefined or empty value before it reaches an update or delete filter.** Drivers turn
  `{ email: undefined }` into `{ email: null }`, which matches documents missing the field, or into
  `{}`, which matches every document. Refuse `deleteMany` and `updateMany` with an empty filter in
  application code, and prove it with a test that passes `undefined` and asserts nothing changed.
- **Never let a request put an operator into a filter.** A body like
  `{"password": {"$ne": ""}}` turns a login into a match on any account. Check that each value is
  the scalar type the code expects, or sanitize the filter, and prove it with a test that sends an
  operator object and gets no match.
- **Never run `$where` or `$function` on request data.**

Read [query-safety.md](references/query-safety.md) for driver and Mongoose filter behavior and
injection.

## Connections

- **Create one client per process and reuse it.** The client holds a connection pool; a client per
  request opens and closes connections on every call. In serverless functions, create it outside
  the handler.
- **Set timeouts.** The driver waits 30 seconds to find a server and has no socket or operation
  timeout by default.

Read [clients-and-connections.md](references/clients-and-connections.md) for pool sizes, timeouts,
forking and change-stream connections.

## Work on a live database safely

A live deployment serves every user at once, and a delete has no undo. Read before you write, and
treat the database as production until it is proven otherwise.

- **Run read-only checks first**: the step 1 commands, then `countDocuments` with the exact filter a
  change will use, and a sample of the matching documents.
- **Get a person's explicit approval before `deleteMany`, `updateMany`, `drop`, `dropDatabase`,
  `dropIndex`, `hideIndex`, `renameCollection` with `dropTarget`, a validator change, `compact`,
  resharding, `killOp`, or a replica-set reconfiguration.** A person's explicit request to stop one
  of their own operations, identified in `$currentOp` (for example by its comment), is that
  approval for `killOp` on that operation. State the deployment, database, collection, filter, document count
  and what is lost.
- **Back up before destructive work**: an Atlas or volume snapshot, or `mongodump` of the affected
  collection for small data, and confirm the backup restores before relying on it.
- **Never expose MongoDB to the internet.** Keep it bound to private addresses, turn on
  authentication, give each application a user with only the roles it needs, and use TLS. Exposed
  databases have been wiped and held for ransom by the thousands.

Read [operations-and-security.md](references/operations-and-security.md) for backups, access
control, profiling and hosted lookalikes, and
[replication-and-sharding.md](references/replication-and-sharding.md) for replica sets, the oplog,
change streams and shard keys.

## References

- [schema-design.md](references/schema-design.md): embedding, referencing, anti-patterns, patterns,
  limits, validation.
- [indexes-and-queries.md](references/indexes-and-queries.md): ESR, index types, builds and drops,
  `explain`, regex, pagination, aggregation.
- [writes-and-transactions.md](references/writes-and-transactions.md): write and read concern, read
  preference, atomic updates, upserts, bulk writes, transactions.
- [query-safety.md](references/query-safety.md): empty and undefined filters, operator injection,
  server-side JavaScript.
- [clients-and-connections.md](references/clients-and-connections.md): one client, pools, timeouts,
  serverless, forking.
- [replication-and-sharding.md](references/replication-and-sharding.md): replica sets, arbiters,
  oplog, elections, change streams, shard keys.
- [operations-and-security.md](references/operations-and-security.md): live-database procedure,
  backups, access, profiling, Atlas, DocumentDB, Cosmos DB.
- [sources.md](references/sources.md): the documentation behind each rule; read when checking or
  updating a claim.
