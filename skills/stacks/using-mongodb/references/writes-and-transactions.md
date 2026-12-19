# Writes and transactions

Read this before choosing write or read concern, reading from secondaries, writing an upsert, a bulk
write or a counter, or using a transaction.

## Write concern

- The default is `w: "majority"`, journaled. In a replica set with an arbiter, where the
  data-bearing members are no more than a voting majority (primary, secondary, arbiter is the
  usual case), the default becomes `w: 1`. Check `db.adminCommand({ getDefaultRWConcern: 1 })`.
- `w: 1` or `w: 0` acknowledges a write that a failover can roll back. Use them only for data you
  can lose.
- `wtimeout` stops waiting; it does not undo the write.
- From 8.0, a majority write is acknowledged once the secondaries have written it to their oplog,
  before they have applied it, so an immediate read from a secondary can miss it.

## Read concern and read preference

| Read concern | Returns |
|---|---|
| `local` (default) | the node's latest data, which a rollback can later undo |
| `majority` | data acknowledged by a majority, which no rollback can undo |
| `linearizable` | the latest majority data, primary only, one document, slow; always set `maxTimeMS` |
| `snapshot` | a point-in-time view, for transactions and some reads |

- The default read preference is `primary`. Any other mode can return stale data, and a
  transaction must read from the primary.
- To read your own writes from a secondary, use a causally consistent session with majority read
  and write concern, one thread per session.

## Atomic changes

- A single-document update is atomic, including changes to its embedded documents and arrays. A
  write that touches many documents is atomic per document, not as a whole.
- Change values on the server: `$inc` for counters, `$set` for fields, `$push` with `$slice` for
  capped lists, `$addToSet` for sets.
- For optimistic concurrency, put the value you read in the filter and check `matchedCount`:

  ```js
  const r = await orders.updateOne({ _id, version: 7 }, { $set: { status: "paid" }, $inc: { version: 1 } })
  if (r.matchedCount === 0) { /* someone else changed it: reload and retry */ }
  ```

## Upserts

- Without a unique index on the filter fields, two concurrent upserts can both insert.
- With one, the losing upsert gets a duplicate-key error, or retries as an update when the filter is
  equality on exactly the unique index's fields. Handle the duplicate-key error and retry once.

## Retryable writes

- Drivers retry a single write once after a network error or failover (`retryWrites=true` by
  default), and reads too.
- `updateMany`, `deleteMany` and unacknowledged writes are not retried. A multi-document write that
  fails midway leaves part of it applied; make it safe to run again.
- Retryable writes need a replica set or sharded cluster.

## Bulk writes

- `ordered: true` (default) stops at the first error; the writes before it stay applied.
- `ordered: false` continues past errors and can run in parallel; collect the errors from the
  result.
- From 8.0, the `bulkWrite` command can write to several collections in one call.

## Transactions

- Use one only when a change must span documents or collections and the schema can't put it in one
  document.
- They need a replica set or sharded cluster. For local development, a one-member replica set works.
- Keep them short. The default limit is 60 seconds (`transactionLifetimeLimitSeconds`), long ones
  hold cache, and abandoned ones must be aborted.
- Use the driver's callback API (`session.withTransaction(fn)`); it retries the whole transaction on
  `TransientTransactionError` and the commit on `UnknownTransactionCommitResult`. With the core API
  you write those retries yourself. The function may run more than once, so it must not send email
  or call other services.
- `TransactionTooLargeForCache` (6.2+) is not retried; split the work.
- Framework wrappers differ: Laravel's MongoDB `DB::transaction` takes an attempt count and doesn't
  nest.
