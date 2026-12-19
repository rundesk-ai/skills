# Clients and cluster

Read this when configuring a client, seeing timeouts or connection errors, or working against a
Redis Cluster.

## Connections

- Reuse connections through the client's pool or multiplexer. A connection per request adds a
  handshake to every call and can exhaust `maxclients` (10,000 by default).
- Run blocking commands (`BLPOP`, `BLMOVE`, `XREADGROUP … BLOCK`) and subscriptions on a dedicated
  connection. On a multiplexed connection they stall every caller sharing it.
- Set a connect timeout and a command timeout. redis-py before 8.0 has no default, so a command can
  hang forever; check your client's default rather than assuming one.
- For a cache, keep timeouts low: recomputing the value is often faster than waiting on a struggling
  server.
- Turn on health checks for long-idle connections so the client finds a dead socket before a
  request does.

## Retries

- Retry with exponential backoff and jitter. A fleet of clients reconnecting at once can overload a
  recovering server into another failover.
- **Trap: retrying a write that already ran.** Symptom: counters jump by two, a job is queued
  twice. Cause: the command reached the server, the reply was lost, and the client (or its offline
  queue, as in node-redis) sent it again. Replacement: make writes idempotent (`SET` over `INCR`
  where possible, an ID per job), or turn off automatic retries and the offline queue for
  non-idempotent commands. Proof: kill the connection mid-write in a test and count the effect.

## RESP3

`HELLO 3` (6.0+) switches a connection to RESP3, which lets a subscribed connection run other
commands and receive client-side cache invalidations. Use it when the client library supports it;
nothing else needs it.

## Cluster

- Redis Cluster splits keys across 16,384 hash slots: `CRC16(key) mod 16384`. When a key contains
  `{…}`, only the text between the first `{` and the next `}` is hashed, so `user:{42}:cart` and
  `user:{42}:profile` land in the same slot.
- Multi-key commands (`MGET`, `SUNIONSTORE`, `RENAME`), transactions and scripts need all their
  keys in one slot, or the server returns `CROSSSLOT`. Check a key's slot with `CLUSTER KEYSLOT`.
- Don't put a hash tag on everything: one tag means one slot on one node, which becomes a hot spot.
- `MOVED` means the slot moved for good; a cluster-aware client updates its map. `ASK` means one
  query goes to another node during a migration, preceded by `ASKING`. Use a cluster-aware client
  rather than handling these yourself.
- A `SCAN` cursor covers one node; see latency-and-diagnosis.md, SCAN's contract.
- Redis cluster mode supports only database 0, and `SELECT` fails. Valkey 9.0+ allows numbered
  databases in cluster mode; prefixes still work everywhere.
