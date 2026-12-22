import { getJob, tx } from './db.js';

/** The statuses a job may move to from each status. */
export const NEXT = {
  booked: ['assigned', 'canceled'],
  assigned: ['booked', 'collected', 'canceled'],
  collected: ['delivered', 'returned'],
  returned: ['booked'],
  delivered: [],
  canceled: [],
};

/**
 * Moves a job to status `to` and records the event.
 *
 * It does not throw for a refused move. The result is `{ ok: true, job }` after a move, `{ ok: true, job,
 * repeated: true }` when the job already had that status, and `{ ok: false, job, reason }`, with
 * the job as it was, when the move is not allowed.
 */
export function changeStatus(db, jobId, to, at, driverId = null) {
  return tx(db, () => {
    const job = getJob(db, jobId);
    if (!job) return { ok: false, reason: `There is no job ${jobId}.` };
    if (job.status === to) return { ok: true, job, repeated: true };
    if (!NEXT[job.status].includes(to)) {
      return { ok: false, job, reason: `Job ${jobId} is ${job.status}, so it cannot be ${to}.` };
    }
    const driver = { assigned: driverId, booked: null }[to];
    db.prepare('UPDATE jobs SET status = ?, driver_id = ? WHERE id = ?')
      .run(to, driver === undefined ? job.driver_id : driver, jobId);
    db.prepare('INSERT INTO events (job_id, status, driver_id, at) VALUES (?, ?, ?, ?)')
      .run(jobId, to, driver ?? job.driver_id, at);
    return { ok: true, job: getJob(db, jobId) };
  });
}
