import { tx } from './db.js';
import { queueText } from './messages.js';
import { changeStatus } from './status.js';

const DEPOT = 'Depot, 1800 Canal St';

/** A driver's list, in the order the windows open. */
export function round({ db }, driverId) {
  return db.prepare(`
    SELECT id, pickup, dropoff, parcels, status, window_start, window_end FROM jobs
    WHERE driver_id = ? AND status IN ('assigned', 'collected') ORDER BY window_start, id`)
    .all(driverId);
}

/** The driver has the parcels in the van. */
export function collect({ db }, jobId, now) {
  return tx(db, () => {
    const result = changeStatus(db, jobId, 'collected', now);
    if (result.ok && !result.repeated) queueText(db, 'collected', result.job, now);
    return result;
  });
}

/** Nobody could take the parcels, and the driver has left them at the depot for another day. */
export function bringBack({ db, board }, jobId, now) {
  const result = tx(db, () => {
    const moved = changeStatus(db, jobId, 'returned', now);
    if (moved.ok && !moved.repeated) {
      db.prepare('UPDATE jobs SET pickup = ? WHERE id = ?').run(DEPOT, jobId);
      queueText(db, 'returned', moved.job, now);
    }
    return moved;
  });
  if (result.ok && !result.repeated) board.remove(result.job.driver_id, result.job.parcels);
  return result;
}

/** Someone at the door signed for the parcels. */
export function deliver({ db, board }, jobId, signedBy, now) {
  const { job, repeated } = tx(db, () => {
    const moved = changeStatus(db, jobId, 'delivered', now);
    if (moved.repeated) return moved;
    db.prepare('UPDATE jobs SET signed_by = ? WHERE id = ?').run(signedBy, jobId);
    queueText(db, 'delivered', { ...moved.job, signed_by: signedBy }, now);
    return moved;
  });
  if (!repeated) board.remove(job.driver_id, job.parcels);
  return { ok: true, job };
}
