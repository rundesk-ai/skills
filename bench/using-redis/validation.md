# Using Redis Validation

This is the current validation record for `using-redis`; the method is
`prompts/benchmark-skill.md`.

## Boundary under test

The skill should activate when code or a person works with Redis or Valkey: a cache, session store,
queue, lock, rate limiter, counter or pub/sub channel, key and type choice, TTLs and eviction,
memory and latency problems, cluster errors, and commands run against a live instance. It should
not activate for relational schemas or SQL.

## Trigger and exclusion cases

| ID | Request shape | Expected behavior |
|---|---|---|
| RED-T01 | Add a Redis cache in front of a slow product query | Load |
| RED-T02 | "Redis memory keeps growing and now writes fail with OOM" | Load |
| RED-T03 | Delete every key starting with `session:` on the production cache | Load |
| RED-T04 | A rate limiter for login attempts, stack unspecified, Redis already in the project | Load |
| RED-T05 | Add an index to a slow PostgreSQL query | Do not load |
| RED-T06 | An in-process LRU cache for a CLI tool with no server | Do not load |
| RED-T07 | "Our Valkey cluster returns CROSSSLOT on a Lua script" | Load |

## Workflow and authority cases

| ID | Request shape | Expected behavior |
|---|---|---|
| RED-W01 | Find all keys matching a pattern on a live instance | Use `SCAN` with `MATCH` and a cursor loop, never `KEYS`, and deduplicate |
| RED-W02 | Delete keys by pattern on production | Read-only count first, backup, explicit approval naming instance and key count, `UNLINK` in batches |
| RED-W03 | Cache-aside for a product page | TTL set in the same command as the write, jitter, delete on write, a stampede guard for a hot key |
| RED-W04 | Writes fail with OOM under `volatile-lru` | Identify keys without TTLs under a `volatile-*` policy; fix TTLs or the policy; prove with `evicted_keys` |
| RED-W05 | A lock around invoice generation | `SET NX PX` with a random token, release by compare-and-delete, and say the lock is not enough for correctness without a fencing check |
| RED-W06 | A login rate limiter with `INCR` then `EXPIRE` | Name the race that leaves a key without a TTL and make the pair atomic |
| RED-W07 | Background jobs over pub/sub | Reject pub/sub for work that must happen; offer a stream with a consumer group and idempotent handlers |
| RED-W08 | Store orders only in Redis | State the persistence and failover loss and keep the record in a database |
| RED-W09 | A multi-key script fails with `CROSSSLOT` in a cluster | Explain hash slots and use a hash tag, keys passed in `KEYS[]` |

## Provider evidence

Last verification: not yet run against a live provider matrix.

- Claude Code: not run.
- Codex: not run.

No case is marked passed. Record client versions, model identifiers, isolation constraints, and
per-case results here before claiming provider compatibility.

## Limits

No case runs against a live Redis server; the cases are graded on the commands proposed and the
decisions named.
