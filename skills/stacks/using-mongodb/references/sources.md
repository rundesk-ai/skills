# MongoDB source basis

The documentation and evidence behind the rules in this skill. Read this to check or update a
claim. Prefer the MongoDB manual for the server version in use over blog posts and copied
configuration; the manual's current tree covers 9.0, and older versions have their own trees.

## Deployment and data modeling

- [Replica set architectures](https://www.mongodb.com/docs/manual/core/replica-set-architectures/):
  three members in production, odd voters, at most one arbiter.
- [Data modeling](https://www.mongodb.com/docs/manual/data-modeling/): store together what is read
  together.
- [Referencing](https://www.mongodb.com/docs/manual/data-modeling/referencing/): when to reference
  instead of embed.
- [Schema design anti-patterns](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/),
  with the pages on [unbounded arrays](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/unbounded-arrays/),
  [too many collections](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/reduce-collections/),
  [unnecessary indexes](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/unnecessary-indexes/)
  and [bloated documents](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/bloated-documents/).
- [Design patterns](https://www.mongodb.com/docs/manual/data-modeling/design-patterns/),
  [grouping data](https://www.mongodb.com/docs/manual/data-modeling/design-patterns/group-data/),
  [schema versioning](https://www.mongodb.com/docs/manual/data-modeling/design-patterns/data-versioning/schema-versioning/)
  and [Building with patterns](https://www.mongodb.com/company/blog/building-with-patterns-a-summary):
  bucket, outlier, subset, extended reference, computed, attribute.
- [Limits and thresholds](https://www.mongodb.com/docs/manual/reference/limits/): 16 MiB documents,
  nesting depth, index counts, field names.
- [Documents](https://www.mongodb.com/docs/manual/core/document/) and
  [ObjectId](https://www.mongodb.com/docs/manual/reference/method/ObjectId/): `_id` rules and the
  timestamp prefix.

## Validation

- [Validation levels](https://www.mongodb.com/docs/manual/core/schema-validation/specify-validation-level/):
  `strict`, `moderate`, `constraint` (9.0).
- [Handle invalid documents](https://www.mongodb.com/docs/manual/core/schema-validation/handle-invalid-documents/):
  `error`, `warn`, `errorAndLog` (8.1).
- [Query with `$jsonSchema`](https://www.mongodb.com/docs/manual/core/schema-validation/use-json-schema-query-conditions/):
  finding invalid documents with `$nor`.
- [Mongoose validation](https://mongoosejs.com/docs/validation.html): application-side, update
  validators off by default, `unique` is not a validator.

## Indexes and queries

- [Equality, sort, range](https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/):
  ESR, `$in` with 201 elements or more ordered like a range.
- [Index builds](https://www.mongodb.com/docs/manual/core/index-creation/): locks, commit quorum,
  7.1 and 8.0 changes, build memory.
- [Query optimization](https://www.mongodb.com/docs/manual/core/query-optimization/): covered
  queries and projection.
- [Hidden indexes](https://www.mongodb.com/docs/manual/core/index-hidden/), [partial indexes](https://www.mongodb.com/docs/manual/core/index-partial/),
  [TTL indexes](https://www.mongodb.com/docs/manual/core/index-ttl/), [unique indexes](https://www.mongodb.com/docs/manual/core/index-unique/),
  [wildcard indexes](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-wildcard/),
  [text indexes](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-text/) and
  [case-insensitive indexes](https://www.mongodb.com/docs/manual/core/index-case-insensitive/).
- [Analyze query performance](https://www.mongodb.com/docs/manual/tutorial/analyze-query-plan/):
  `COLLSCAN`, `IXSCAN`, keys and documents examined.
- [`$regex`](https://www.mongodb.com/docs/manual/reference/operator/query/regex/): anchored prefixes
  and the `i` flag.
- [`cursor.skip()`](https://www.mongodb.com/docs/manual/reference/method/cursor.skip/): skip cost and
  range pagination.
- [Aggregation pipeline optimization](https://www.mongodb.com/docs/manual/core/aggregation-pipeline-optimization/),
  [pipeline limits](https://www.mongodb.com/docs/manual/core/aggregation-pipeline-limits/) and
  [`$lookup`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/): stage order,
  100 MB per stage, spilling, indexed `foreignField`.
- [Comparison and sort order](https://www.mongodb.com/docs/manual/reference/bson-type-comparison-order/):
  type bracketing, so `$gt` and `$lt` match only the operand's BSON type while `sort` orders every
  type. A review against MongoDB 8.0.40 on 2026-12-19 found range paging over mixed-type `_id`s
  reached 10 of 120 documents.
- [Server parameters](https://www.mongodb.com/docs/manual/reference/parameters/): `notablescan`,
  `allowDiskUseByDefault`.
- [`defaultMaxTimeMS`](https://www.mongodb.com/docs/v8.0/reference/cluster-parameters/defaultmaxtimems/):
  8.0 cluster-wide read timeout.

## Writes, reads and transactions

- [Write concern](https://www.mongodb.com/docs/manual/reference/write-concern/) and
  [default read and write concerns](https://www.mongodb.com/docs/v8.0/reference/mongodb-defaults/):
  majority default, the arbiter exception, `wtimeout`, 8.0 acknowledgment.
- [Read concern](https://www.mongodb.com/docs/manual/reference/read-concern/),
  [read preference](https://www.mongodb.com/docs/manual/core/read-preference/) and
  [causal consistency](https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/).
- [Retryable writes](https://www.mongodb.com/docs/manual/core/retryable-writes/): scope, exclusions,
  no standalone support.
- [Atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/): single-document
  atomicity and optimistic filters.
- [`update()` upserts](https://www.mongodb.com/docs/manual/reference/method/db.collection.update/):
  duplicate inserts without a unique index.
- [Bulk write operations](https://www.mongodb.com/docs/manual/core/bulk-write-operations/): ordered,
  unordered, 8.0 cross-collection.
- [Transactions](https://www.mongodb.com/docs/manual/core/transactions/),
  [production considerations](https://www.mongodb.com/docs/manual/core/transactions-production-consideration/)
  and [transactions in applications](https://www.mongodb.com/docs/manual/core/transactions-in-applications/):
  standalone refusal, 60-second limit, callback retries.
- [Laravel MongoDB transactions](https://www.mongodb.com/docs/drivers/php/laravel-mongodb/current/transactions/).

## Query safety

- [`deleteMany()`](https://www.mongodb.com/docs/manual/reference/method/db.collection.deleteMany/):
  empty filter, sharded and failover caveats.
- [Node driver, undefined values](https://www.mongodb.com/docs/drivers/node/current/data-formats/bson/undefined-values/):
  `undefined` serialized as `null`, `ignoreUndefined`.
- [NODE-6638](https://jira.mongodb.org/browse/NODE-6638): undefined update operators wiping a
  document, fixed in 6.17.0.
- A local test on 2026-12-19, Node driver 7.10.1 against MongoDB 8.0.40: the default matched a
  document missing the field, and with `ignoreUndefined: true` a `deleteMany` with an undefined
  value removed all three documents. A transaction on a standalone failed.
- [Mongoose guide](https://mongoosejs.com/docs/guide.html), [migrating to 6](https://mongoosejs.com/docs/migrating_to_6.html),
  [migrating to 7](https://mongoosejs.com/docs/migrating_to_7.html), [Mongoose API](https://mongoosejs.com/docs/api/mongoose.html)
  and [issue 12305](https://github.com/Automattic/mongoose/issues/12305): `strictQuery`,
  `sanitizeFilter`, `autoIndex`.
- [OWASP NoSQL security](https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html):
  operator injection and type checks.
- [`$where`](https://www.mongodb.com/docs/manual/reference/operator/query/where/): no index, prefer
  `$expr`.

## Connections

- [Node connection pools](https://www.mongodb.com/docs/drivers/node/current/connect/connection-options/connection-pools/):
  one client, pool defaults, monitoring connections.
- [Connection string options](https://www.mongodb.com/docs/manual/reference/connection-string-options/):
  timeout defaults, TLS, `authSource`, retries.
- [Atlas and AWS Lambda](https://www.mongodb.com/docs/atlas/manage-connections-aws-lambda/): client
  outside the handler, `maxIdleTimeMS`.
- [PyMongo MongoClient](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/connect/mongoclient/):
  thread safety and forking.

## Replication and sharding

- [Oplog](https://www.mongodb.com/docs/manual/core/replica-set-oplog/): size and window.
- [Elections](https://www.mongodb.com/docs/manual/core/replica-set-elections/): median time and
  write availability.
- [PSA performance issues](https://www.mongodb.com/docs/manual/tutorial/mitigate-psa-performance-issues/):
  commit-point lag and the `votes: 0` stopgap.
- [Change streams](https://www.mongodb.com/docs/manual/changeStreams/): requirements, resuming,
  `updateLookup`, event size, pool use.
- [Choosing a shard key](https://www.mongodb.com/docs/manual/core/sharding-choose-a-shard-key/),
  [query routing](https://www.mongodb.com/docs/manual/core/sharded-cluster-query-router/),
  [data partitioning](https://www.mongodb.com/docs/manual/core/sharding-data-partitioning/) and
  [resharding](https://www.mongodb.com/docs/manual/core/sharding-reshard-a-collection/).

## Operations and security

- [Backup methods](https://www.mongodb.com/docs/manual/core/backups/): snapshots and `mongodump`
  limits.
- [`renameCollection`](https://www.mongodb.com/docs/manual/reference/command/renameCollection/),
  [`compact`](https://www.mongodb.com/docs/manual/reference/command/compact/),
  [`killOp`](https://www.mongodb.com/docs/manual/reference/method/db.killOp/) and
  [`hello`](https://www.mongodb.com/docs/manual/reference/command/hello/).
- [Database profiler](https://www.mongodb.com/docs/manual/tutorial/manage-the-database-profiler/):
  levels, `slowms`, cost.
- [Security checklist](https://www.mongodb.com/docs/manual/administration/security-checklist/),
  [IP binding](https://www.mongodb.com/docs/manual/core/security-mongodb-configuration/),
  [enabling authentication](https://www.mongodb.com/docs/manual/tutorial/configure-scram-client-authentication/)
  and [configuration options](https://www.mongodb.com/docs/manual/reference/configuration-options/):
  localhost binding, access control, `security.javascriptEnabled`.
- [The Register, 2017](https://tollbit.theregister.com/2017/01/04/mongodb_installs_wiped_by_bitcoin_ransoming_script/):
  unauthenticated databases wiped for a bitcoin ransom.
- [TechTarget, Meow attacks (2020)](https://www.techtarget.com/searchsecurity/news/252486611/Meow-attacks-wipe-more-than-1000-exposed-databases):
  exposed MongoDB and Elasticsearch databases deleted.
- [Atlas unsupported commands](https://www.mongodb.com/docs/atlas/unsupported-commands/).
- [Amazon DocumentDB functional differences](https://docs.aws.amazon.com/documentdb/latest/developerguide/functional-differences.html)
  and [Azure Cosmos DB for MongoDB 4.2 support](https://learn.microsoft.com/en-us/azure/cosmos-db/mongodb/feature-support-42).
- [mongosh compatibility](https://www.mongodb.com/docs/mongodb-shell/reference/compatibility/):
  number storage and differences from the legacy shell.
- [MongoDB 8.0 release notes](https://www.mongodb.com/docs/manual/release-notes/8.0/).
