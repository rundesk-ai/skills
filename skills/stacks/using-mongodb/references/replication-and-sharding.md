# Replication and sharding

Read this when choosing a deployment shape, when writes stall or replicas lag, when using change
streams, or when choosing or changing a shard key.

## Replica sets

- Run production as a replica set of at least three data-bearing members with an odd number of
  voters. A standalone has no failover and supports neither transactions nor retryable writes.
- An election takes about 12 seconds at the median, and nobody can write until it finishes. Drivers
  retry a write once across it; long outages need application-level handling.
- **Trap: primary, secondary, arbiter (PSA).** Symptom: when the secondary is down, majority writes
  stall, cache pressure grows and the oplog grows past its configured size. Cause: the arbiter votes
  but stores nothing, so no majority can acknowledge data, and the arbiter can lower the default
  write concern (writes-and-transactions.md, Write concern). Replacement: a third data-bearing
  member. As a stopgap while the secondary is down, give it `votes: 0, priority: 0`, which is a
  replica-set reconfiguration.

## Oplog

- The default oplog is 5% of free disk, between 990 MB and 50 GB.
- Multi-document updates and deletes, and many in-place updates, fill it faster than inserts.
- `rs.printReplicationInfo()` shows the window. A secondary that falls further behind than the
  window can't catch up and needs a full resync.

## Change streams

- Need a replica set or sharded cluster.
- Store the resume token from each event and resume with `startAfter` or `resumeAfter` and the same
  pipeline. Resuming works only while the token is still in the oplog window.
- `fullDocument: "updateLookup"` reads the current document, which may differ from the change or be
  gone.
- An event must fit in 16 MiB.

## Shard keys

- Choose a key with high cardinality and low frequency that appears in most queries. Queries
  without it go to every shard (scatter-gather).
- A monotonically increasing key (`ObjectId`, a timestamp) sends every insert to one shard. Use a
  hashed key, or a compound key that starts with a well-spread field.
- `updateOne`, `deleteOne` and `findOneAndUpdate` on a sharded collection need the shard key or
  `_id` in the filter.
- A single key value with too many documents makes a jumbo chunk the balancer can't move.
- Resharding needs about twice the collection's data and indexes in free space spread across the
  shards, blocks writes for up to 2 seconds at the end, and runs at least 5 minutes.
- `deleteMany` on a sharded collection can miss documents during chunk migrations; check the count
  after.
