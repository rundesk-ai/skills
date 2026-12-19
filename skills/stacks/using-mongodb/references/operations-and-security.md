# Operations and security

Read this before destructive work on a live database, when setting up access, when diagnosing load,
or when the server is Atlas, Amazon DocumentDB or Azure Cosmos DB.

## Before destructive work on a live database

1. Confirm the target with the skill's first-step checks, and the collection. A local and a
   production database answer the same commands.
2. Count what the change touches with the exact filter: `countDocuments(filter)`, and look at a few
   matching documents with `find(filter).limit(5)`.
3. Take a backup:
   - Atlas: an on-demand snapshot. Self-hosted: a filesystem or volume snapshot.
   - `mongodump` of the affected documents for a small collection, for example
     `mongodump --db shop --collection users --query '{"status":"test"}'`. It suits small data
     only and gives no consistent point in time on a sharded cluster.
   - Restore the backup somewhere else and count the documents before relying on it.
4. Get a person's explicit approval, naming the deployment, database, collection, filter, document
   count and what is lost.
5. Run it, then count again with the same filter and check the application.

Some operations reach further than they look:

- `deleteMany({})` deletes every document but keeps the collection and indexes; a failover midway
  leaves a partial delete that is not rolled back. To empty a collection on purpose, drop and
  recreate it with approval, then recreate its indexes and validator.
- `renameCollection` with `dropTarget: true` deletes the existing target collection, and any rename
  invalidates open cursors and change streams.
- `compact` is not replicated, can delay backups, and is run per member, secondaries first.
- `killOp` can kill internal operations; use it only on client operations you identified with
  `db.currentOp()` or `$currentOp`. A person's explicit request to stop their own operation is
  approval for that one.

## Access

- `mongod` binds to localhost by default; keep it on private addresses behind a firewall.
- Access control is off until `security.authorization: enabled` is set. Turn it on, then create
  users.
- Give each application and person its own user with the narrowest built-in role on its own
  database (`read`, `readWrite`), not `root` or `dbAdminAnyDatabase`.
- Use TLS between clients and servers and between members.
- Disable server-side JavaScript where nothing needs it (query-safety.md, Server-side JavaScript).
- Exposed MongoDB servers get found and attacked. In 2017 a ransom script wiped
  thousands of unauthenticated, internet-facing databases and left a note demanding bitcoin. In 2020
  the "Meow" attack deleted data on thousands more exposed MongoDB and Elasticsearch servers.

## Diagnose load

- `db.currentOp({ active: true, secs_running: { $gt: 5 } })` lists long-running operations.
- The slow-query log records operations over `slowms` (100 ms by default). Profiler level 1 stores
  them in `system.profile`, a 1 MB capped collection; level 2 records everything and slows the
  server, so use it only briefly.
- `db.collection.aggregate([{ $indexStats: {} }])` shows index use per node; `$collStats` shows
  size and storage.

## Hosted services and lookalikes

- **Atlas** blocks some admin commands (`setParameter`, `rs.reconfig`, `createUser` from the shell)
  and limits `killOp` to your own operations; manage those through Atlas. Free and Flex tiers
  disallow `$where` and ignore `allowDiskUse`.
- **Amazon DocumentDB** emulates the MongoDB API on a different engine. It doesn't guarantee the
  order of results without an explicit sort, lacks retryable writes before engine 8.0.2, and has many other gaps.
- **Azure Cosmos DB for MongoDB 4.2** (the request-unit service) limits transactions to one unsharded
  collection with a 5-second timeout, ignores write concern, and lacks `$where`, `$jsonSchema`,
  `renameCollection` and `collMod`.
- On DocumentDB or Cosmos DB, check the provider's feature list before relying on a command,
  operator or option from MongoDB's documentation.

## Versions and tools

- Use `mongosh`, the current shell. It stores a plain number as a 32-bit integer, or a double when
  it doesn't fit, so wrap money and large integers (`Decimal128`, `Long`) when writing from the
  shell.
