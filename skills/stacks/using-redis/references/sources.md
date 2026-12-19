# Redis source basis

The documentation and evidence behind the rules in this skill. Read this to check or update a
claim. Prefer the official Redis and Valkey documentation for the exact version over blog posts
and copied configuration.

## Durability, persistence and replication

- [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/):
  RDB loses minutes, `appendfsync everysec` loses up to one second, RDB and AOF together, copying
  the RDB while running is safe, recovering a `FLUSHALL` from the AOF, `CONFIG REWRITE`.
- [Redis replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/):
  asynchronous replication, `WAIT` is not strong consistency, a primary with persistence off and
  automatic restart wipes its replicas, `ROLE`, `EVAL_RO`.
- [WAIT](https://redis.io/docs/latest/commands/wait/): best effort only; check the return value.
- [Redis anti-patterns](https://redis.io/learn/howtos/antipatterns/): an ephemeral Redis as the
  primary store, missing TTLs, hot keys, `KEYS`, numbered databases.

## Keys, types and memory

- [Keys and values](https://redis.io/docs/latest/develop/using-commands/keyspace/): naming, size
  limits, hash tags, logical databases, how expiry works.
- [EXPIRE](https://redis.io/docs/latest/commands/expire/): which commands clear or keep a TTL.
- [SET](https://redis.io/docs/latest/commands/set/): `NX`, `EX`, `PX`, `KEEPTTL`.
- [Compare data types](https://redis.io/docs/latest/develop/data-types/compare-data-types/): which
  type suits which access pattern.
- [HyperLogLog](https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/): 12 KB,
  0.81% standard error.
- [Memory optimization](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/memory-optimization/):
  listpack and intset thresholds by version, bitmap sizes, RSS after deletes, fragmentation caveats.
- [HEXPIRE](https://redis.io/docs/latest/commands/hexpire/): hash-field TTLs since 7.4.
- [MEMORY USAGE](https://redis.io/docs/latest/commands/memory-usage/): `SAMPLES 0` for an exact size.
- [redis-cli](https://redis.io/docs/latest/develop/tools/cli/): `--bigkeys`, `--memkeys`,
  `--hotkeys` (LFU policies only), `-i` throttling.

## Caching and eviction

- [Key eviction](https://redis.io/docs/latest/develop/reference/eviction/): policies, `noeviction`
  default, `volatile-*` acting as `noeviction` without TTLs, hit ratio, headroom for buffers.
- [Cache consistency strategies](https://redis.io/blog/cache-consistency-strategies/): cache-aside
  invalidation and its race.
- [Taming the thundering herd](https://redis.io/blog/how-to-tame-the-thundering-herd-problem):
  TTL jitter and request coalescing.
- [Optimal probabilistic cache stampede prevention](https://cseweb.ucsd.edu/~avattani/papers/cache_stampede.pdf)
  (Vattani, Chierichetti, Lowenstein): XFetch early expiry and the costs of a rebuild lock.
- [ElastiCache caching strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html):
  lazy loading against write-through, TTLs on both.
- [Rails caching guide](https://guides.rubyonrails.org/caching_with_rails.html): a dedicated cache
  server with `allkeys-lfu`, low timeouts, serving stale during a rebuild, digests in cache keys.
- [Negative caching explained](https://codemia.io/archive/negative-caching-explained): a short TTL
  for "not found", deleted on create (practitioner source).
- [Client-side caching](https://redis.io/docs/latest/develop/reference/client-side-caching/) and
  [CLIENT TRACKING](https://redis.io/docs/latest/commands/client-tracking/): tracking modes, flushing
  on disconnect, the read race, a local TTL.

## Latency and blocking commands

- [KEYS](https://redis.io/docs/latest/commands/keys/): not for regular application code.
- [SCAN](https://redis.io/docs/latest/commands/scan/): guarantees, duplicates, `COUNT` as a hint,
  empty pages.
- [DEL](https://redis.io/docs/latest/commands/del/) and
  [UNLINK](https://redis.io/docs/latest/commands/unlink/): O(n) inline free against background free.
- [FLUSHALL](https://redis.io/docs/latest/commands/flushall/): `ASYNC`, `lazyfree-lazy-user-flush`,
  clearing the RDB file.
- [Diagnosing latency](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/):
  slow commands, fork cost, transparent huge pages, the mass-expiry cycle.
- [SLOWLOG GET](https://redis.io/docs/latest/commands/slowlog-get/) and
  [LATENCY DOCTOR](https://redis.io/docs/latest/commands/latency-doctor/).
- [MONITOR](https://redis.io/docs/latest/commands/monitor/): more than 50% throughput cost.
- [INFO](https://redis.io/docs/latest/commands/info/): memory, stats, clients and keyspace fields.
- [Client handling](https://redis.io/docs/latest/develop/reference/clients/): `maxclients`, output
  buffer limits, `maxmemory-clients`.
- [redis.conf](https://raw.githubusercontent.com/redis/redis/unstable/redis.conf): default `bind`,
  `protected-mode`, `lazyfree-*`, `maxmemory-policy` and buffer limits.

## Atomicity and locks

- [Transactions](https://redis.io/docs/latest/develop/using-commands/transactions/): no rollback,
  `WATCH`, expiry and `WATCH` from 6.0.9.
- [Lua scripting](https://redis.io/docs/latest/develop/programmability/eval-intro/): blocking, the
  `KEYS[]` rule, the volatile script cache.
- [Programmability](https://redis.io/docs/latest/develop/programmability/): `busy-reply-threshold`,
  `SCRIPT KILL` limits, `SHUTDOWN NOSAVE`.
- [Functions](https://redis.io/docs/latest/develop/programmability/functions-intro/): persisted and
  replicated, 7.0+.
- [Pipelining](https://redis.io/docs/latest/develop/using-commands/pipelining/): round trips and
  batch size.
- [INCR](https://redis.io/docs/latest/commands/incr/): atomic counters and the `INCR` then `EXPIRE`
  race.
- [Distributed locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/):
  `SET NX PX`, compare-and-delete, `DELEX` from 8.4, failover risk.
- [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)
  (Kleppmann) and [Is Redlock safe?](http://antirez.com/news/101) (antirez): fencing tokens and
  the reply.

## Queues and pub/sub

- [LMOVE](https://redis.io/docs/latest/commands/lmove/): the reliable-queue pattern; `RPOPLPUSH`
  deprecated.
- [Streams](https://redis.io/docs/latest/develop/data-types/streams/): consumer groups, the pending
  list, `XACK`, delivery counts, `MAXLEN ~`.
- [XAUTOCLAIM](https://redis.io/docs/latest/commands/xautoclaim/): reclaiming entries, 6.2+.
- [Pub/sub](https://redis.io/docs/latest/develop/pubsub/): at-most-once delivery, database-agnostic
  channels, sharded pub/sub, the RESP2 subscribed state.

## Clients and cluster

- [Pools and multiplexing](https://redis.io/docs/latest/develop/clients/pools-and-muxing/): blocking
  commands on a multiplexed connection.
- [redis-py production usage](https://redis.io/docs/latest/develop/clients/redis-py/produsage/):
  timeouts and retries from 8.0, health checks.
- [node-redis production usage](https://redis.io/docs/latest/develop/clients/nodejs/produsage/):
  the offline queue re-sending commands that already ran.
- [ioredis](https://github.com/redis/ioredis): subscriber mode, a cluster `SCAN` covering one node.
- [RESP protocol](https://redis.io/docs/latest/develop/reference/protocol-spec/): RESP3 through
  `HELLO`.
- [Cluster specification](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/):
  hash slots, hash tags, `MOVED` and `ASK`, database 0 only, lost writes.
- [Multi-key operations](https://redis.io/docs/latest/develop/using-commands/multi-key-operations/):
  `CROSSSLOT`, transactions and scripts in one slot.
- [SELECT](https://redis.io/docs/latest/commands/select/): not in cluster mode.

## Security and operations

- [Security](https://redis.io/docs/latest/operate/oss_and_stack/management/security/): trusted
  environments, protected mode, `bind`, `rename-command` deprecated.
- [ACL](https://redis.io/docs/latest/operate/oss_and_stack/management/security/acl/): users, key
  patterns, categories, `@dangerous`.
- [TLS](https://redis.io/docs/latest/operate/oss_and_stack/management/security/encryption/): 6.0+.
- [Redis 7.0 release notes](https://raw.githubusercontent.com/redis/redis/7.0/00-RELEASENOTES):
  `DEBUG` and `MODULE` disabled by default.
- [BGSAVE](https://redis.io/docs/latest/commands/bgsave/): background snapshot and `LASTSAVE`.
- [A few things about Redis security](http://antirez.com/news/96) (antirez): writing an SSH key
  through `CONFIG SET`.
- [Censys, exposed Redis (2022)](https://censys.com/blog/databases-exposed-redis/): 39,405
  unauthenticated servers.
- [Aqua, HeadCrab (2023)](https://www.aquasec.com/blog/headcrab-attacks-servers-worldwide-with-novel-state-of-art-redis-malware/):
  `SLAVEOF` and `MODULE LOAD` used to take over about 1,200 servers.
- [Trend Micro (2020)](https://www.trendmicro.com/en_us/research/20/d/more-than-8-000-unsecured-redis-instances-found-in-the-cloud.html):
  8,000+ unsecured instances.
- [Laravel Redis](https://laravel.com/docs/12.x/redis) and
  [Laravel cache](https://laravel.com/docs/12.x/cache): no reads inside a transaction, retries, and
  a cache flush that ignores the key prefix.

## Licensing and Valkey

- [Redis dual licensing](https://redis.io/blog/redis-adopts-dual-source-available-licensing/),
  [AGPLv3 option](https://redis.io/blog/agplv3/), [Redis licenses](https://redis.io/legal/licenses/):
  license changes from 7.4 and 8; the former Stack features in Redis 8.
- [Valkey migration](https://valkey.io/topics/migration/): fork of 7.2.4; Redis 7.4+ data files are
  incompatible.
- [Introducing Valkey 9](https://valkey.io/blog/introducing-valkey-9/): hash-field expiry and
  numbered databases in cluster mode.
- [valkey.conf 8.0](https://raw.githubusercontent.com/valkey-io/valkey/8.0/valkey.conf): `lazyfree-*`
  defaults of `yes`.
