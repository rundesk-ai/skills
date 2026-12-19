---
name: using-redis
description: Use when code or a person works with Redis or Valkey, as a cache, session store, queue, lock, rate limiter, counter, leaderboard or pub/sub channel, including key names, data types, TTLs and eviction, memory growth, latency spikes, lost keys, cluster errors, and commands run against a live instance. It supplies the defaults and traps of a single-threaded in-memory store and a safe order for touching production data. Do not use for relational schemas or SQL.
---

# Use Redis

Redis keeps every key in memory and runs commands one at a time on a single thread. Most Redis
failures follow from those two facts: one slow command stalls every client, memory fills until
writes fail or keys vanish, and data the application assumed was stored is gone after a restart or
failover. The rules here keep a cache a cache, keep the server responsive, and keep an agent from
destroying data on a live instance. Valkey, a fork of Redis 7.2, follows the same rules except
where a line names a difference.

## Work in this order

1. **Find out which server you are talking to.** Read before writing anything:

   ```text
   INFO server        # redis_version or valkey_version, redis_mode (standalone or cluster)
   ROLE               # master or replica
   INFO keyspace      # databases in use, keys= and expires= per database
   CONFIG GET maxmemory
   CONFIG GET maxmemory-policy
   ```

   Several commands and defaults changed between 6.x, 7.x and 8.x, so name the version an answer
   assumes. A managed service may refuse `CONFIG`; then read its settings from the provider.
2. **Decide what each piece of data is.** A cache can be rebuilt from somewhere else; a record
   cannot. That one decision sets the TTL, the eviction policy and the persistence the data needs.
3. **Read only the reference the work reaches** (listed at the end).
4. **Prove the change with the server's own numbers**: `INFO stats` and `INFO memory` before and
   after, `SLOWLOG GET`, `MEMORY USAGE`, `redis-cli --bigkeys`. A fix the server's numbers don't
   show did not apply.

## Cache or record

- **Treat Redis as a cache unless the project chose otherwise on purpose.** AOF is off by default,
  and RDB snapshots alone lose minutes of writes in a crash. With AOF on and its default
  `appendfsync everysec`, a crash still loses up to a second.
- **Replication is asynchronous, so a failover can lose acknowledged writes.** `WAIT` narrows the
  window and does not close it. Keep money, orders and anything you cannot rebuild in a database;
  Redis can hold a copy.
- **Keep cache data and persistent data on separate instances.** They need opposite eviction
  policies. A shared instance works only with a `volatile-*` policy and a TTL on every cache key,
  and one cache write without a TTL breaks it.

## Keys, types and TTLs

- **Name keys `app:type:id:field`**, such as `shop:user:1000:sessions`. The application prefix
  replaces numbered databases, which give no isolation and which Redis cluster mode doesn't
  support.
- **Choose the type by how the data is read**: a hash for a flat object, a sorted set for ranking
  or time windows, a set for membership, a stream for jobs that need acknowledgment. A JSON blob in
  a string means rewriting the whole value to change one field.
- **Give every cache key a TTL in the same command that writes it**: `SET key value EX 3600`, never
  `SET` then `EXPIRE`, because a client that dies between the two leaves a key that lives forever.
  `SET` without `KEEPTTL` also clears an existing TTL.
- **Add jitter to TTLs** (55 to 65 minutes, not 60) so keys written together don't expire together
  and send every request to the database at once.
- **Keep keys and collections small.** A collection with millions of elements blocks the server
  when it is deleted or read whole; split it across keys by a bucket in the name.

Read [keys-and-types.md](references/keys-and-types.md) for type choice, size limits, compact
encodings, hot keys and hash-field TTLs.

## Memory and eviction

- **Set `maxmemory`.** It defaults to no limit on 64-bit builds, so Redis grows until the operating
  system kills it or swaps.
- **Pick the eviction policy from step 2.** A pure cache uses `allkeys-lru` or `allkeys-lfu`. The
  default, `noeviction`, makes writes fail at the limit, which is right only for records.
- **Trap: a `volatile-*` policy on keys without TTLs.** Symptom: `OOM command not allowed` errors
  while memory is full of keys. Cause: `volatile-*` policies evict only keys with a TTL and act like
  `noeviction` when none have one. Replacement: give cache keys TTLs, or switch the cache instance
  to an `allkeys-*` policy. Proof: `evicted_keys` in `INFO stats` rises and the errors stop.

Read [caching.md](references/caching.md) for cache-aside, invalidation races, stampedes, negative
caching, client-side caching and the hit ratio.

## Never block the server

Every command waits for the one before it, so a command that walks a large keyspace or collection
stalls every client for its whole run.

- **Never run `KEYS` against a shared or production instance.** Iterate with `SCAN 0 MATCH
  prefix:* COUNT 1000` until the cursor returns `0`; a page may be empty or repeat a key, so
  deduplicate, and keep a set as an index when the application looks keys up by pattern often.
- **Read large collections in pages**: `HSCAN`, `SSCAN`, `ZSCAN` or a ranged `ZRANGE`/`LRANGE`,
  never `HGETALL`, `SMEMBERS` or `LRANGE 0 -1` on a collection that can grow.
- **Delete large keys with `UNLINK`**, which frees memory on a background thread; `DEL` frees it
  inline. Use `FLUSHDB ASYNC` over a plain `FLUSHDB`.
- **Keep Lua scripts and functions short.** A running script blocks everything, and once it has
  written, `SCRIPT KILL` cannot stop it.
- **Use `MONITOR` for seconds, not minutes.** It can halve throughput.

Read [latency-and-diagnosis.md](references/latency-and-diagnosis.md) when a latency spike, a slow
command, a memory figure or a client buffer needs explaining.

## Atomic changes and locks

- **Make read-modify-write atomic on the server**: `INCR`, `SET NX`, a `WATCH`/`MULTI`/`EXEC` retry
  loop, or a Lua script. A counter's TTL counts too: `INCR` then `EXPIRE` as two calls leaves a key
  that never expires when the client dies between them. `MULTI`/`EXEC` has no rollback: a command that fails inside it leaves the
  others applied.
- **Pass every key a script touches in `KEYS[]`**, never build key names inside it, so the script
  still works in a cluster.
- **Pipeline independent commands** to save round trips; a pipeline is not atomic.
- **Use a Redis lock for efficiency, not correctness.** Acquire with `SET lock:job <random> NX PX
  30000` and release only if the value is still yours. A lock can expire mid-work or vanish in a
  failover, so when two holders would corrupt data, the resource must check a fencing token.

Read [atomicity-and-locks.md](references/atomicity-and-locks.md) before writing a transaction,
script, counter, rate limiter or lock.

## Queues, streams and pub/sub

- **Pub/sub delivers at most once.** A subscriber that is disconnected loses those messages for
  good, so never carry work that must happen over pub/sub.
- **Use a stream with a consumer group for jobs that matter**, acknowledge with `XACK` after the
  work is done, reclaim stuck entries with `XAUTOCLAIM`, and trim with `MAXLEN ~`. Delivery is at
  least once, so handlers must be idempotent.

Read [queues-and-pubsub.md](references/queues-and-pubsub.md) for list queues, streams and
subscriptions.

## Connections and cluster

- **Set connect and command timeouts and retry with backoff.** Some clients wait forever by default,
  and a reconnect storm without backoff can take a server down.
- **Give blocking commands and subscriptions their own connection.** `BLPOP` or `SUBSCRIBE` on a
  shared or multiplexed connection stalls every caller on it.
- **In a cluster, keep the keys of one multi-key command, transaction or script in one slot** with a
  hash tag (`cart:{42}:items`, `cart:{42}:total`); otherwise the server returns `CROSSSLOT`.

Read [clients-and-cluster.md](references/clients-and-cluster.md) for pools, retries, `MOVED` and
`ASK`, and scanning a cluster.

## Work on a live instance safely

A live Redis serves every user at once and has no undo. Read before you write, and treat the
instance as production until it is proven otherwise.

- **Run read-only checks first**: the step 1 commands, `SCAN` with a `MATCH` to count what a change
  would touch, `TYPE` and `MEMORY USAGE` on the keys involved.
- **Get a person's explicit approval before `FLUSHALL`, `FLUSHDB`, deleting by pattern, `CONFIG
  SET`, `CONFIG RESETSTAT`, `SHUTDOWN`, `DEBUG`, `SCRIPT FLUSH`, or changing replication.** State the instance, the
  database, the key count and what is lost.
- **Back up before destructive work**: `BGSAVE`, confirm `LASTSAVE` moved, then copy the RDB file
  off the server. `FLUSHALL` also replaces the RDB file with an empty one when snapshots are on.
- **Never open Redis to the internet.** Keep `bind` and `protected-mode` on, require ACL users with
  only the commands and key prefixes they need, and use TLS across networks. Exposed instances are
  taken over through `CONFIG SET` and `MODULE LOAD`.

Read [operations-and-security.md](references/operations-and-security.md) for persistence,
replication, backups, ACLs and the Valkey differences.

## References

- [keys-and-types.md](references/keys-and-types.md): naming, type choice, limits, encodings, big
  and hot keys, hash-field TTLs.
- [caching.md](references/caching.md): cache patterns, invalidation, stampedes, eviction, hit ratio.
- [latency-and-diagnosis.md](references/latency-and-diagnosis.md): blocking commands, `SCAN`,
  slow log, latency, memory figures, client buffers.
- [atomicity-and-locks.md](references/atomicity-and-locks.md): transactions, scripts, pipelines,
  counters, rate limiters, locks.
- [queues-and-pubsub.md](references/queues-and-pubsub.md): list queues, streams, pub/sub.
- [clients-and-cluster.md](references/clients-and-cluster.md): connections, timeouts, retries,
  hash slots.
- [operations-and-security.md](references/operations-and-security.md): persistence, replication,
  backups, ACLs, exposure, Valkey.
- [sources.md](references/sources.md): the documentation behind each rule; read when checking or
  updating a claim.
