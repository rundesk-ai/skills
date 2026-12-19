# Operations and security

Read this before changing persistence or replication, before destructive work on a live instance,
when setting up access, or when the server is Valkey or a managed service.

## Persistence

| Setting | What a crash loses | Notes |
|---|---|---|
| None | everything | fine for a cache that rebuilds |
| RDB snapshots (`save`) | writes since the last snapshot, often minutes | forks the process; large datasets fork slowly |
| AOF, `appendfsync everysec` | up to about one second | off by default (`appendonly no`) |
| AOF, `appendfsync always` | almost nothing | very slow |
| RDB + AOF | about one second, with fast restarts | closest to a database |

- `CONFIG SET` changes are lost on restart unless followed by `CONFIG REWRITE`, or the same change
  in the config file.
- Copying the RDB file while the server runs is safe: Redis writes a new file and renames it.

## Replication and failover

- Replication is asynchronous. A primary acknowledges a write before replicas have it, so a
  failover can lose acknowledged writes. `WAIT numreplicas timeout` returns how many replicas got
  the write; check the return value, and know it still does not make Redis strongly consistent.
- **Trap: persistence off on a primary with automatic restart.** The primary restarts empty and its
  replicas copy the empty dataset. Turn persistence on, or turn off automatic restart for that
  primary.
- `ROLE` shows whether you are on the primary or a replica; writes to a replica fail by default.

## Before destructive work on a live instance

1. Confirm the target: `INFO server` (host, port, version), `ROLE`, `INFO keyspace`, and the
   database you have selected. A local and a production instance answer the same commands.
2. Count what the change touches with `SCAN … MATCH` and `TYPE`, without changing anything.
3. Take a backup: `BGSAVE`, wait until `LASTSAVE` returns a newer time, copy the RDB file off the
   host. On a managed service, take the provider's snapshot.
4. Get a person's explicit approval, naming the instance, database, key count and what is lost.
5. Delete in batches: `SCAN` a page, `UNLINK` those keys, repeat. Never `KEYS pattern` piped into
   `DEL`.
6. Verify with `INFO keyspace` and the application's own check.

Some flushes reach further than they look. `FLUSHALL` clears every database and, with snapshots
on, replaces the RDB file with an empty one. An AOF can rescue a `FLUSHALL` only if no rewrite ran
after it: stop the server, remove the `FLUSHALL` from the end of the file, restart. A framework's
"clear cache" can flush the whole database regardless of its key prefix, removing sessions and
queues on the same database.

## Access and exposure

- Redis is built for trusted clients on a trusted network. Keep the defaults `bind 127.0.0.1 -::1`
  and `protected-mode yes`, and put it behind a firewall or private network.
- Exposed instances are attacked constantly: tens of thousands have been found open on the
  internet, and attackers use `CONFIG SET dir`/`dbfilename` to write SSH keys or cron jobs, and
  `SLAVEOF` plus `MODULE LOAD` to run code.
- Use ACL users (6.0+) instead of one shared password. Grant each application only its commands
  and key prefix:

  ```text
  ACL SETUSER worker on >password ~jobs:* +@list +@connection
  ACL SETUSER app on >password ~app:* +@all -@dangerous
  ```

  `@dangerous` covers `FLUSHALL`, `FLUSHDB`, `KEYS`, `CONFIG`, `DEBUG`, `SHUTDOWN` and more.
  `requirepass` only sets the default user's password, and `rename-command` is deprecated in favor
  of ACLs.
- `DEBUG` and `MODULE` are disabled by default from 7.0; leave them disabled.
- Use TLS (6.0+, when built with it) across any network you don't control.
- Never put a Redis password in code, a commit or a log line; read it from the environment or a
  secret store.

## Valkey and Redis versions

- Valkey forked from Redis 7.2.4. Most commands match. Differences that change advice:
  - Valkey 8 defaults the `lazyfree-*` settings to `yes`; Redis defaults them to `no`.
  - Hash-field TTLs: Redis 7.4+, Valkey 9.0+.
  - Numbered databases in cluster mode: Valkey 9.0+ only (clients-and-cluster.md, Cluster).
  - `DELEX` (Redis 8.4+) and other recent Redis 8 commands may not exist on Valkey; check with
    `COMMAND INFO name` before relying on one.
  - RDB files from Redis 7.4+ cannot be loaded by Valkey.
- Redis 8 includes JSON, search and probabilistic types that earlier versions needed modules for.
- Managed services (ElastiCache, MemoryDB, Azure Cache, Upstash and others) often block `CONFIG`,
  `KEYS`, `MONITOR` or `DEBUG` and set their own defaults. Read the provider's settings rather than
  assuming a stock config.
