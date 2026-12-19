---
title: using-redis
subtitle: Redis and Valkey as a cache, queue, lock or counter, key and type choice, TTLs and eviction, commands that block the server, and safe work on a live instance
intent: |
  using-redis exists so that an agent working with Redis keeps a cache a cache, keeps the
  single-threaded server responsive, and never destroys data on a live instance without a backup
  and a person's approval.
---

**`using-redis`** is the catalog's skill for code or a person working with Redis or Valkey: a
cache, session store, queue, lock, rate limiter, counter, leaderboard or pub/sub channel, and the
key names, data types, TTLs, eviction, memory, latency and cluster problems that come with
them.[^description] Redis keeps every key in memory and runs commands one at a time, so using-redis
builds its rules from those two facts: one slow command stalls every client, memory fills until
writes fail or keys vanish, and data assumed stored is gone after a restart or failover.[^opening]

## Scope

using-redis has an agent find out which server it is talking to, decide whether each piece of data
is a cache or a record, read only the reference the work reaches, and prove the change with the
server's own numbers.[^order] It covers cache or record, keys, types and TTLs, memory and eviction,
commands that block the server, atomic changes and locks, queues and pub/sub, connections and
cluster, and work on a live instance.[^sections] Valkey follows the same rules except where a line
names a difference.[^opening]

## Neighboring work

using-redis declines relational schemas and SQL.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Tables, keys and relationships before an engine is chosen | [designing-databases](designing-databases.md)[^modelling] |
| PostgreSQL, MySQL and SQLite schemas, queries and operations | [using-postgres](using-postgres.md), [using-mysql](using-mysql.md), [using-sqlite](using-sqlite.md)[^sql] |
| Queue jobs, retries and failed jobs through Laravel's queue | [using-laravel](using-laravel.md)[^laravel] |
| The Redis host: packages, services, disk and memory | [using-ubuntu-server](using-ubuntu-server.md)[^server] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-redis reads the server's version, mode, role, keyspace and memory policy before changing anything, and names the version an answer assumes. | [Work in this order](../../skills/stacks/using-redis/SKILL.md#work-in-this-order) | Not yet measured |
| R2 | using-redis treats Redis as a cache unless the project chose otherwise, and keeps data that cannot be rebuilt in a database, because persistence and asynchronous replication can lose acknowledged writes. | [Cache or record](../../skills/stacks/using-redis/SKILL.md#cache-or-record), [operations-and-security.md, Replication and failover](../../skills/stacks/using-redis/references/operations-and-security.md#replication-and-failover) | [validation](../../bench/using-redis/validation.md) RED-W08 |
| R3 | using-redis sets a cache key's TTL in the same command that writes it, with jitter. | [Keys, types and TTLs](../../skills/stacks/using-redis/SKILL.md#keys-types-and-ttls) | [validation](../../bench/using-redis/validation.md) RED-W03 |
| R4 | using-redis sets `maxmemory`, picks the eviction policy from whether the data is a cache or a record, and recognizes a `volatile-*` policy with no TTL keys as `noeviction`. | [Memory and eviction](../../skills/stacks/using-redis/SKILL.md#memory-and-eviction), [caching.md, Eviction policy](../../skills/stacks/using-redis/references/caching.md#eviction-policy) | [validation](../../bench/using-redis/validation.md) RED-W04 |
| R5 | using-redis never runs `KEYS` or whole-collection reads against a shared or production instance, iterates with `SCAN` until the cursor returns `0`, and deletes large keys with `UNLINK`. | [Never block the server](../../skills/stacks/using-redis/SKILL.md#never-block-the-server), [latency-and-diagnosis.md, SCAN's contract](../../skills/stacks/using-redis/references/latency-and-diagnosis.md#scans-contract) | [validation](../../bench/using-redis/validation.md) RED-W01 |
| R6 | using-redis makes read-modify-write atomic on the server and never leaves a counter key without a TTL when a client dies between commands. | [Atomic changes and locks](../../skills/stacks/using-redis/SKILL.md#atomic-changes-and-locks), [atomicity-and-locks.md, Counters and rate limiters](../../skills/stacks/using-redis/references/atomicity-and-locks.md#counters-and-rate-limiters) | [validation](../../bench/using-redis/validation.md) RED-W06 |
| R7 | using-redis releases a lock only by compare-and-delete, and says a Redis lock needs a fencing check wherever two holders would corrupt data. | [Atomic changes and locks](../../skills/stacks/using-redis/SKILL.md#atomic-changes-and-locks), [atomicity-and-locks.md, Locks](../../skills/stacks/using-redis/references/atomicity-and-locks.md#locks) | [validation](../../bench/using-redis/validation.md) RED-W05 |
| R8 | using-redis never carries work that must happen over pub/sub, and uses a stream with a consumer group and idempotent handlers for it. | [Queues, streams and pub/sub](../../skills/stacks/using-redis/SKILL.md#queues-streams-and-pubsub) | [validation](../../bench/using-redis/validation.md) RED-W07 |
| R9 | using-redis keeps a cluster command's, transaction's or script's keys in one slot with a hash tag, and passes every script key in `KEYS[]`. | [Connections and cluster](../../skills/stacks/using-redis/SKILL.md#connections-and-cluster), [clients-and-cluster.md, Cluster](../../skills/stacks/using-redis/references/clients-and-cluster.md#cluster) | [validation](../../bench/using-redis/validation.md) RED-W09 |
| R10 | using-redis runs read-only checks first on a live instance, backs up with `BGSAVE` before destructive work, and gets a person's explicit approval naming the instance, database and key count before a flush, a pattern delete, `CONFIG SET`, `CONFIG RESETSTAT`, `SHUTDOWN`, `DEBUG`, `SCRIPT FLUSH` or a replication change. | [Work on a live instance safely](../../skills/stacks/using-redis/SKILL.md#work-on-a-live-instance-safely), [operations-and-security.md, Before destructive work on a live instance](../../skills/stacks/using-redis/references/operations-and-security.md#before-destructive-work-on-a-live-instance) | [validation](../../bench/using-redis/validation.md) RED-W02 |
| R11 | using-redis never exposes Redis to the internet, and grants each application an ACL user limited to its commands and key prefix. | [Work on a live instance safely](../../skills/stacks/using-redis/SKILL.md#work-on-a-live-instance-safely), [operations-and-security.md, Access and exposure](../../skills/stacks/using-redis/references/operations-and-security.md#access-and-exposure) | Not yet measured |
| R12 | using-redis loads for Redis or Valkey work, including a cache, a memory or OOM problem and a pattern delete on production, and stays out of relational schemas, SQL and an in-process cache. | [SKILL.md description](../../skills/stacks/using-redis/SKILL.md) | [validation](../../bench/using-redis/validation.md) RED-T01 to RED-T07 |

## Protected requirements

using-redis protects four requirements: two data-loss guards, one availability guard and one
security rule.

- **R2, records kept out of a cache-only store.** A data-loss guard: [Cache or record](../../skills/stacks/using-redis/SKILL.md#cache-or-record)
  gives the reason, a crash or failover loses acknowledged writes.
- **R5, no blocking walk of a live keyspace.** An availability guard: `KEYS` and whole-collection reads stall every client
  for their whole run, which [Never block the server](../../skills/stacks/using-redis/SKILL.md#never-block-the-server)
  states.
- **R10, backup and approval before destructive work.** A data-loss guard: [Work on a live instance safely](../../skills/stacks/using-redis/SKILL.md#work-on-a-live-instance-safely)
  gives the reason, a live Redis has no undo, and `FLUSHALL` can also empty the RDB file.
- **R11, no exposed instance.** A security rule: [operations-and-security.md, Access and exposure](../../skills/stacks/using-redis/references/operations-and-security.md#access-and-exposure)
  gives the reason: exposed instances are taken over through `CONFIG SET` and `MODULE LOAD`.

## Benchmark history

using-redis has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-redis): `bench/results/using-redis/` holds no
file, and the validation record lists every provider as not run.[^validation]

## Known gaps

using-redis has never been benchmarked, and no case runs against a live Redis server, so the cases
grade only the commands proposed and the decisions named.[^validation] R1 and R11 have no case. The
connection rules (timeouts, backoff, a dedicated connection for blocking commands), the separate
cache and record instances, and the Valkey differences have no requirement row yet.

[^description]: [SKILL.md, description](../../skills/stacks/using-redis/SKILL.md) loads using-redis
    for Redis or Valkey work and declines relational schemas and SQL.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-redis/SKILL.md#use-redis) names the
    in-memory, single-threaded model, the failures that follow from it, and Valkey.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-redis/SKILL.md#work-in-this-order)
    lists the four steps.
[^sections]: [SKILL.md](../../skills/stacks/using-redis/SKILL.md) holds one section per area and a
    reference list naming the file for each.
[^modelling]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for an engine-neutral relational model.
[^sql]: [using-postgres](../../skills/stacks/using-postgres/SKILL.md),
    [using-mysql](../../skills/stacks/using-mysql/SKILL.md) and
    [using-sqlite](../../skills/stacks/using-sqlite/SKILL.md) each load for their own engine.
[^laravel]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for Laravel
    backend work, queues included.
[^server]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads
    for work on a live Ubuntu or Debian server.
[^validation]: [validation.md](../../bench/using-redis/validation.md) lists trigger cases RED-T01 to
    T07 and workflow cases RED-W01 to W09, with no provider run and no case marked passed.
