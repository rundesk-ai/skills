# Keys and types

Read this when naming keys, choosing a data type, sizing a collection, or tracking down a big or
hot key.

## Name keys for people and for scans

- Use `app:type:id:field`, such as `shop:user:1000:followers`. A colon-separated prefix lets `SCAN
  MATCH shop:user:*` find a group and lets an ACL rule grant `~shop:*`.
- Keep the application prefix even on an instance one application owns today. Numbered databases are not isolation: any client can `SELECT` another and `FLUSHALL`
  clears all of them. For cluster limits see clients-and-cluster.md, Cluster.
- Keep keys short but readable. A 1 KB key wastes memory and comparison time; hash a long natural
  value (a URL, a query) into the key instead.
- Keys and string values are capped at 512 MB, and a list, set or hash at 2^32 − 1 elements. Both
  limits are far past the point where the key causes trouble.

## Choose the type by how the data is read

| Need | Type | Why |
|---|---|---|
| One value, a counter, a serialized blob | string | `INCR`, `SET … EX`, `GETEX` |
| A flat object whose fields change separately | hash | `HSET` one field without rewriting the rest |
| A nested document | JSON (Redis 8, or the JSON module) | path updates; check the server has it |
| Unique members, membership tests | set | `SADD`, `SISMEMBER` in O(1) |
| Ranking, time windows, priority | sorted set | range by score or rank |
| A simple queue | list | `LMOVE`, `BLMOVE` |
| Jobs that need acknowledgment or replay | stream | consumer groups, pending list |
| Distinct counts with ~0.81% error in 12 KB | HyperLogLog | `PFADD`, `PFCOUNT` |
| One flag per numeric id | bitmap | 100 million users fit in about 12 MB |

A serialized object in a string is fine when it is always read and written whole. When code reads
the string, changes one field and writes it back, two writers overwrite each other; use a hash
with `HSET` on the field.

## Keep small collections compact

Small hashes, sets and sorted sets use a compact listpack (or intset) encoding that can be up to
ten times smaller. Redis converts a collection to the full encoding once it passes a threshold and
never converts it back:

| Setting (Redis 7.0+ names) | Default |
|---|---|
| `hash-max-listpack-entries` / `-value` | 512 / 64 bytes |
| `zset-max-listpack-entries` / `-value` | 128 / 64 bytes |
| `set-max-intset-entries` | 512 |
| `set-max-listpack-entries` (7.2+) | 128 |

Before 7.0 the same settings say `ziplist`. Splitting one huge hash into many small ones
(`user:<id div 1000>` holding field `<id mod 1000>`) keeps each under the threshold; measure
with `MEMORY USAGE` before and after, because the saving depends on the values.

## Big keys

- **Symptom:** latency spikes when one key is deleted, expires or is read whole.
- **Cause:** `DEL`, expiry and whole-collection reads are O(n) in the number of elements, and a
  key with millions of elements blocks the server for up to seconds.
- **Replacement:** split the collection across keys, read it in pages and delete it with `UNLINK`
  (latency-and-diagnosis.md, Commands that walk everything).
- **Proof:** `redis-cli --bigkeys` or `--memkeys` (both walk with `SCAN`; add `-i 0.01` on a live
  server to throttle), then `MEMORY USAGE key SAMPLES 0` for an exact size.

## Hot keys

- **Symptom:** one cluster shard at full CPU while the others idle.
- **Cause:** one key, or one hash tag, takes most of the traffic.
- **Replacement:** spread the value across several keys (`counter:page:<n>` summed on read), or
  cache it in the application for a second.
- **Proof:** `redis-cli --hotkeys`, which works only when the eviction policy is an `*-lfu` one.

## TTLs on hash fields

`HEXPIRE`, `HPEXPIRE`, `HTTL` and `HPERSIST` set a TTL on one field of a hash; the versions that
have them are in operations-and-security.md, Valkey and Redis versions. On older servers, keep
fields that expire as their own keys. Writing the field again with `HSET` or deleting it clears
its TTL.
