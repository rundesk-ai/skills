# Latency and diagnosis

Read this when Redis is slow, when memory figures don't add up, or before running a command that
walks many keys or elements.

## Commands that walk everything

| Instead of | Use | Why |
|---|---|---|
| `KEYS pattern` | `SCAN cursor MATCH pattern COUNT 1000`, or a set used as an index | `KEYS` walks every key in one blocking call |
| `HGETALL`, `SMEMBERS`, `LRANGE 0 -1`, `ZRANGE 0 -1` on a growing key | `HSCAN`, `SSCAN`, `ZSCAN`, ranged reads | O(n) in one call |
| `DEL` on a large collection | `UNLINK` | frees memory on a background thread |
| `FLUSHDB`, `FLUSHALL` | `FLUSHDB ASYNC`, `FLUSHALL ASYNC` | sync by default unless `lazyfree-lazy-user-flush yes` (6.2+) |
| `SORT` on a large key | a sorted set | O(n log n) per call |

Redis leaves the `lazyfree-*` settings off by default, so `DEL` and expiry free memory inline;
check the server's setting before relying on either.

## SCAN's contract

- Start at cursor `0` and stop only when the server returns cursor `0`. A call can return no keys
  while the scan is still going.
- Every key present for the whole scan is returned at least once, and a key can be returned twice,
  so deduplicate. Keys added or removed during the scan may or may not appear.
- `COUNT` is a hint, not a page size. Small compact collections come back whole in one call.
- In a cluster, a cursor covers one node. Scan each primary separately.

## Find the slow command

1. `SLOWLOG GET 20`: the slowest recent commands. It times execution only, not network or queueing,
   so a slow client with fast commands will not appear. `slowlog-log-slower-than` sets the bar in
   microseconds.
2. `LATENCY DOCTOR`: a plain-language report. It stays empty until the latency monitor is on
   (`latency-monitor-threshold` above 0); turning it on is a `CONFIG SET`, which needs the same
   approval as any other config change on a live instance.
3. `INFO stats` field `latest_fork_usec`: the cost of the last fork for `BGSAVE` or an AOF rewrite.
   Long forks come from a large dataset and from transparent huge pages, which should be off.
4. Mass expiry: when keys expiring in the same second make up a large share of the keys with
   TTLs, the active expiry cycle keeps running and adds latency. Jitter the TTLs.
5. `MONITOR` shows every command live and can cut throughput by more than half. Run it for seconds,
   on a replica when possible.

## Read memory figures correctly

- `used_memory`: what Redis allocated for data and buffers.
- `used_memory_rss`: what the operating system gives the process. It does not shrink after deletes,
  so plan capacity for the peak (`used_memory_peak`).
- `allocator_frag_ratio`: fragmentation inside the allocator. `mem_fragmentation_ratio` is
  misleading after a peak.
- `used_memory` far above `used_memory_rss` means the process is swapping, which ruins latency.
- `MEMORY USAGE key SAMPLES 0` sizes one key exactly; the default samples 5 elements.

## Clients that hold memory

- Output buffer limits: unlimited for normal clients by default, 32 MB hard or 8 MB for 60 seconds
  for pub/sub, 256 MB or 64 MB for 60 seconds for replicas. A slow subscriber is disconnected at the
  limit.
- `maxmemory-clients` caps total client memory, which `maxmemory` does not cover.
- `CLIENT LIST` shows each connection's buffers (`omem`, `qbuf`) and idle time; `INFO clients`
  shows `connected_clients` and `blocked_clients`.
