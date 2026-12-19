# Queues and pub/sub

Read this when Redis carries jobs, events or messages between processes.

## Choose by what a lost message costs

| Need | Use |
|---|---|
| A notification that can be missed (cache invalidation, live UI refresh) | pub/sub |
| Simple work where a lost job is tolerable, or one framework's queue | a list |
| Jobs that must be done, retried and inspected | a stream with a consumer group |

## Pub/sub

- Delivery is at most once. A subscriber that is down, reconnecting or too slow loses those
  messages, and Redis keeps no copy.
- Channels ignore database numbers: a publish on database 1 reaches subscribers on database 0.
  Prefix channel names as you prefix keys.
- On RESP2, a subscribed connection can run only subscription commands; open a separate connection
  for it (most clients offer `duplicate()`).
- A subscriber slower than the publisher is cut off when its output buffer passes the pub/sub
  limit.
- In a cluster, `SPUBLISH`/`SSUBSCRIBE` (7.0+) keep a channel on one shard instead of sending every
  message to every node.

## A list as a queue

- Move a job atomically from the queue to a processing list with `LMOVE queue processing RIGHT
  LEFT` (or `BLMOVE` to wait); `RPOPLPUSH` is the deprecated name for the same thing.
- Remove it from the processing list with `LREM` after the work succeeds.
- Run a reaper that moves jobs stuck in the processing list back to the queue; without one, a
  worker that crashes mid-job loses it.

## Streams with consumer groups

1. Create the group once: `XGROUP CREATE jobs workers 0 MKSTREAM`. The `0` delivers entries added
   before the group existed; `$` starts at the end and skips them, which suits only a group that
   should see new entries alone.
2. Read new entries: `XREADGROUP GROUP workers worker-1 COUNT 10 BLOCK 5000 STREAMS jobs >`.
3. Acknowledge after the work is done: `XACK jobs workers <id>`. An entry stays in the pending list
   until then.
4. On restart, a worker first reads its own pending entries with ID `0` instead of `>`.
5. Reclaim entries from dead workers with `XAUTOCLAIM jobs workers worker-1 60000 0` (6.2+).
6. Move an entry whose delivery count passes a limit to a dead-letter stream and `XACK` it, so one
   bad job doesn't loop forever.
7. Cap the stream with `XADD jobs MAXLEN ~ 100000 * …`; the `~` lets Redis trim cheaply.

Delivery is at least once, so a job can run twice; make the handler idempotent, for example by
recording processed IDs or using an upsert.

## Framework queues

When a framework owns the queue (Laravel, Sidekiq, BullMQ, Celery), use its retry, timeout and
failed-job settings rather than raw commands. Keep the queue on an instance whose eviction policy
is `noeviction`, because an evicted queue key is a set of lost jobs.
