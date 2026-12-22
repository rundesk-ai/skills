import { getJob, tx } from './db.js';
import { dropUnsent, queueText } from './messages.js';
import { quote } from './pricing.js';
import { changeStatus } from './status.js';

const MOST_PARCELS = 40;
const REMIND_BEFORE = 2 * 60 * 60_000;

export function bookJob({ db }, request, now) {
  const { customer, phone, pickup, dropoff, parcels, meters, windowStart, windowEnd } = request;
  if (!(Number.isInteger(parcels) && parcels >= 1 && parcels <= MOST_PARCELS)) {
    return { ok: false, reason: `A job is 1 to ${MOST_PARCELS} parcels.` };
  }
  const refused = checkWindow(windowStart, windowEnd, now);
  if (refused) return refused;
  return tx(db, () => {
    const { lastInsertRowid } = db.prepare(`
      INSERT INTO jobs (customer, phone, pickup, dropoff, parcels, price_cents, window_start,
                        window_end) VALUES (?, ?, ?, ?, ?, ?, ?, ?)`)
      .run(customer, phone, pickup, dropoff, parcels, quote({ meters, parcels }), windowStart,
        windowEnd);
    const job = getJob(db, lastInsertRowid);
    queueText(db, 'booked', job, now);
    if (windowStart - REMIND_BEFORE > now) {
      queueText(db, 'reminder', job, windowStart - REMIND_BEFORE);
    }
    return { ok: true, job };
  });
}

/** Moves a job no driver has yet, or one that came back to the depot, to a new window. */
export function reschedule({ db }, jobId, { windowStart, windowEnd }, now) {
  const refused = checkWindow(windowStart, windowEnd, now);
  if (refused) return refused;
  return tx(db, () => {
    const job = getJob(db, jobId);
    if (!job) return { ok: false, reason: `There is no job ${jobId}.` };
    if (job.status === 'returned') changeStatus(db, jobId, 'booked', now);
    else if (job.status !== 'booked') {
      return { ok: false, reason: `Job ${jobId} is ${job.status}. Please call the office.` };
    }
    db.prepare('UPDATE jobs SET window_start = ?, window_end = ?, late_told = 0 WHERE id = ?')
      .run(windowStart, windowEnd, jobId);
    const moved = getJob(db, jobId);
    queueText(db, 'moved', moved, now);
    return { ok: true, job: moved };
  });
}

export function cancelJob({ db }, jobId, now) {
  return tx(db, () => {
    const result = changeStatus(db, jobId, 'canceled', now);
    if (!result.ok || result.repeated) return result;
    dropUnsent(db, jobId);
    queueText(db, 'canceled', result.job, now);
    return result;
  });
}

function checkWindow(start, end, now) {
  if (Number.isInteger(start) && Number.isInteger(end) && now < start && start < end) return null;
  return { ok: false, reason: 'The window must start in the future and end after it starts.' };
}
