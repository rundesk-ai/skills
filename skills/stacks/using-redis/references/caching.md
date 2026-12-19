# Caching

Read this when putting a cache in front of a database or service, when cached data goes stale, when
a cache expiry overloads the database, or when tuning the hit ratio.

## Default to cache-aside

1. Read the key. On a hit, return it.
2. On a miss, load from the source of truth and write it with a TTL in one command:
   `SET product:42 <json> EX 3600`.
3. On a write, update the source of truth first, then `DEL` (or `UNLINK`) the cache key, so the
   next reader loads the new value.

Write-through, which updates the cache on every write, keeps entries fresh but fills memory with
data nobody reads; give those keys TTLs too.

## Invalidation races

- **Symptom:** a cache entry holds an old value long after the row changed.
- **Cause:** a reader misses, loads the old row, and writes it to the cache after a writer's delete.
- **Replacement:** keep a TTL on every entry as the backstop, so a stale entry lives at most one
  TTL. Data that must never be stale is read from the source of truth, not the cache.
- **Proof:** after the fix, the worst staleness you can reproduce is the TTL.

## Stampedes

- **Symptom:** when a popular key expires, the database load jumps and requests time out.
- **Cause:** every request misses at once and every one recomputes the value.
- **Replacements, simplest first:**
  - TTL jitter, so keys written together expire apart.
  - One rebuilder: `SET rebuild:product:42 1 NX PX 5000`; the winner recomputes, the others serve
    the stale value or wait briefly. Give the lock a TTL longer than the rebuild.
  - Probabilistic early expiry (XFetch): store the value with its compute time `delta` and expiry,
    and recompute early when `now - delta * beta * ln(random()) >= expiry`, with `beta = 1`.
  - Serve stale while one request rebuilds, where the framework offers it.
- **Proof:** database load stays flat when a hot key expires under load.

## Misses that repeat

Cache "not found" too when lookups for absent records are frequent, with a TTL much shorter than
for found records, and delete it on the write that creates the record. Never cache a timeout or an
error as "not found", or one outage becomes an hour of missing records.

## Versioned keys

When code changes the shape of a cached value, readers on the old and new code read each other's
entries. Put a format version in the key (`v2:product:42`), so a deploy starts on fresh keys and
the old ones expire on their own.

## Eviction policy

| Policy | Evicts | Use for |
|---|---|---|
| `noeviction` (default) | nothing; writes fail at `maxmemory` | records |
| `allkeys-lru` / `allkeys-lfu` | any key, least recently / least frequently used | a pure cache |
| `volatile-lru` / `-lfu` / `-ttl` / `-random` | only keys with a TTL | mixed instances, with care |
| `allkeys-random` | any key, at random | rarely |

A `volatile-*` policy with no TTL keys behaves like `noeviction`. Leave headroom under the
machine's memory for replication and AOF buffers, which `maxmemory` does not count.

## Measure the cache

- Hit ratio: `keyspace_hits / (keyspace_hits + keyspace_misses)` from `INFO stats`. An `EXISTS`
  that returns 0 counts as a miss.
- `evicted_keys` rising fast means too little memory or the wrong policy.
- High `expired_keys` with a low hit ratio means TTLs are shorter than the reuse interval.
- The counters run since the last restart. Record them with the time before a change and again
  after, and compare the difference; don't reset them on a shared instance.

## Client-side caching

Redis 6+ can track the keys a client read and push invalidations (`CLIENT TRACKING`). Use it only
through a client library that supports it, flush the local cache whenever the connection drops,
and still cap local entries with a TTL, because a lost invalidation otherwise leaves a stale value
for good.
