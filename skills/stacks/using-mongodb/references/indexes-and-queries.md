# Indexes and queries

Read this when adding or dropping an index, when a query or aggregation is slow, or when choosing
how to page, match text or join.

## Compound index order: ESR

Put fields in this order: **equality** matches, then the **sort**, then **range** filters.

```js
// find({ status: "paid", total: { $gt: 100 } }).sort({ createdAt: -1 })
db.orders.createIndex({ status: 1, createdAt: -1, total: 1 })
```

- `$ne`, `$nin` and `$regex` are range predicates.
- `$in` with a sort behaves like equality up to 200 elements and like a range from 201.
- When a range filter is very selective, putting it before the sort (ERS) can win; compare both
  with `explain`.

## Read a plan

```js
db.orders.find(filter).sort(sort).explain("executionStats")
```

- `COLLSCAN`: no index was used.
- `IXSCAN` with `totalKeysExamined` far above `nReturned`: the index exists but its order or fields
  don't fit the query.
- `SORT` stage in memory: no index provides the sort.
- `totalDocsExamined: 0` with `IXSCAN`: a covered query. Every filtered and returned field is in the
  index and `_id` is excluded unless indexed. A multikey index can't cover an array field.

On a test server for an application whose queries should all be indexed, set `notablescan` to
make every collection scan fail during tests. It fails any tool that sorts or filters on unindexed
fields by design, such as a data grid. Never set it on
production.

## Index types

- **Unique.** Creating one fails while duplicates exist, so find them first with a `$group` on the
  key. A missing field counts as `null`, so only one document may lack it; use a partial index with
  `{ field: { $exists: true } }` when many documents lack it. On a sharded collection the unique
  index must contain the shard key as a prefix.
- **Partial.** Indexes only documents matching a filter. Prefer it to sparse. A query uses it only
  when its filter implies the index's filter.
- **TTL.** Deletes documents a set time after a date field. The background task runs every 60
  seconds, so expiry is never exact. Single date field only; change the time with `collMod`.
- **Wildcard.** Only for documents whose field names aren't known ahead of time; a targeted index is
  faster.
- **Text.** One per collection. For real search, use a search engine or Atlas Search.

## Build and drop on production

- A build holds an exclusive lock briefly at its start and end and competes with writes in between.
  It waits for every voting member by default (`commitQuorum: "votingMembers"`), so a member that is
  down stalls it. Run builds from a migration at a quiet time, never from application start-up.
- From 7.1 a build stops early on errors and on low disk space.
- Before dropping an index, read `$indexStats` on every node (the counters are per node and reset on
  restart). Then, with approval for each step, `hideIndex`, watch the slow queries for a full
  business cycle, and drop. A hidden index still enforces uniqueness and TTL deletion.

## Regex and collation

- Only a case-sensitive regex anchored with `^` can use an index range, and `/^abc/` is cheaper than
  `/^abc.*/`.
- `$regex` with the `i` flag can't use a case-insensitive index. For case-insensitive equality,
  create the index with a collation and send the same collation:

  ```js
  db.users.createIndex({ email: 1 }, { collation: { locale: "en", strength: 2 } })
  db.users.find({ email: "Ana@Example.com" }).collation({ locale: "en", strength: 2 })
  ```

  A query without the matching collation silently skips that index. Storing a lowercased copy of
  the field is the simpler alternative.

## Pagination

`skip(n)` walks past n documents on every page, so deep pages slow down steadily. A range page is
faster, but it is correct only when the sort field holds one BSON type and is present in every
document:

- Comparison operators match only values of the operand's BSON type (type bracketing), while
  `sort` walks all types. On a collection with 10 string `_id`s and 110 `ObjectId`s, paging with
  `find({ _id: { $gt: last } }).sort({ _id: 1 })` reached 10 of the 120 documents, because
  `{ _id: { $gt: "SKU-00120" } }` matches no `ObjectId`.
- A range like `{ city: { $gt: "" } }` never reaches documents where the field is missing or
  `null`; in one test it reached 445 of 500.
- Check before choosing: `db.c.aggregate([{ $group: { _id: { $type: "$field" }, n: { $sum: 1 } } }])`
  lists the types present, `"missing"` included.
- When there is more than one type, keep `skip`, or page through each type's range separately in
  sort order. Data grids that sort on any column usually need `skip`.

When the field qualifies, page by range on it plus `_id`, so documents sharing a sort value aren't
skipped or repeated:

```js
db.orders.find({ $or: [
  { createdAt: { $lt: last.createdAt } },
  { createdAt: last.createdAt, _id: { $lt: last._id } }
] }).sort({ createdAt: -1, _id: -1 }).limit(50)
```

Index `{ createdAt: -1, _id: -1 }`, with any equality fields in front of it.

## Aggregation

- Put `$match` first so it can use an index, and `$sort` before any `$project`, `$unwind` or
  `$group` so it can too. `$sort` followed by `$limit` becomes a top-N sort.
- Index the `foreignField` of every `$lookup`; without it, each input document scans the joined
  collection.
- A stage can use 100 MB of memory. Stages that exceed it spill to disk by default
  (`allowDiskUseByDefault`), which is slow; the `$push` accumulator can't spill. From 9.0 there is
  also a per-operation memory limit.
- From 8.0, `defaultMaxTimeMS` can cap read time cluster-wide; it is off by default, so set
  `maxTimeMS` on expensive queries.
