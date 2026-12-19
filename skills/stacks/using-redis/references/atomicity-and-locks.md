# Atomicity and locks

Read this before writing a transaction, a Lua script or function, a counter, a rate limiter or a
lock.

## Pick the smallest atomic tool

1. **One command** when one exists: `INCR`, `HINCRBY`, `SET key value NX EX 60`, `GETDEL`, `LMOVE`.
2. **`MULTI`/`EXEC`** to apply several writes together. Commands are queued and run as one block,
   but there is no rollback: a command that fails at run time leaves the others applied. Inside a
   transaction a client cannot read a value and decide; frameworks that wrap `MULTI` return nothing
   from reads inside it.
3. **`WATCH` + `MULTI`/`EXEC`** for check-and-set: `WATCH` the keys, read them, queue the writes;
   `EXEC` returns null when a watched key changed, so retry the whole loop. Expiry of a watched key
   aborts the transaction only from 6.0.9.
4. **A Lua script or function** when the decision needs a read on the server.

A pipeline batches commands to save round trips and is not atomic: other clients' commands can run
between them. Send very large pipelines in batches of about 10,000, because the server holds every
reply in memory until it is read.

## Scripts and functions

- Pass every key in `KEYS[]` and every other value in `ARGV[]`. A script that builds key names from
  arguments breaks in a cluster and on a proxy.
- The script cache is not persistent: on `NOSCRIPT` after `EVALSHA`, load the script again. Never
  generate script text per call, because each variant fills the cache.
- Functions (`FUNCTION LOAD`, `FCALL`, 7.0+) persist and replicate with the data; prefer them for
  long-lived server logic.
- A script blocks the server for its whole run. After `busy-reply-threshold` (5 seconds by default)
  other clients get `BUSY`; `SCRIPT KILL` works only if the script has not written, and otherwise
  the only stop is `SHUTDOWN NOSAVE`, which loses data.
- `EVAL_RO` and `FCALL_RO` can run on replicas.

## Counters and rate limiters

- **Trap: `INCR` then `EXPIRE` as two calls.** Symptom: rate-limit keys that never expire and users
  blocked for good. Cause: the client dies between the calls. Replacement: both in `MULTI`/`EXEC`
  or one script, or `SET key 0 EX 60 NX` before `INCR`. Proof: `TTL key` is never `-1` after a
  crash between calls.
- A fixed window is `INCR rate:<user>:<minute>` with a TTL. A sliding window is a sorted set of
  timestamps trimmed with `ZREMRANGEBYSCORE` and counted with `ZCARD`, in one script.

## Locks

- Acquire: `SET lock:invoice:42 <random token> NX PX 30000`. The token is unique per holder.
- Release only your own lock. From Redis 8.4, `DELEX lock:invoice:42 IFEQ <token>`; before that,
  a script:

  ```lua
  if redis.call("GET", KEYS[1]) == ARGV[1] then
    return redis.call("DEL", KEYS[1])
  end
  return 0
  ```

  A plain `DEL` after the lock expired and someone else took it deletes their lock.
- Size the TTL above the longest critical section, and extend it with a script that checks the
  token when work can run long.
- **A Redis lock is for efficiency, not correctness.** A paused process can outlive its lock, and a
  failover to a replica that never received the lock lets a second holder in. When two holders
  would corrupt data, issue a fencing token that rises with each grant (`INCR`) and have the
  database or service reject writes carrying an older token. The Redlock algorithm does not remove
  this need: Kleppmann argues for a fencing token the storage checks, and antirez's reply offers a
  unique random token the storage checks instead. Either way the protected resource checks
  something.
