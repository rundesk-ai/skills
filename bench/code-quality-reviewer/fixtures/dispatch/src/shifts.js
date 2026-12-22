import { assignTo, findDrivers } from './assign.js';
import { getDriver } from './db.js';
import { changeStatus } from './status.js';

export function startShift({ db, board }, driverId) {
  const driver = getDriver(db, driverId);
  if (!driver) return { ok: false, reason: `There is no driver ${driverId}.` };
  if (!driver.on_shift) {
    db.prepare('UPDATE drivers SET on_shift = 1 WHERE id = ?').run(driverId);
    board.open(driverId);
  }
  return { ok: true };
}

/**
 * Ends a driver's shift and hands the jobs not yet collected to other drivers. Returns the ids of
 * the jobs that went back to waiting because nobody had room.
 */
export function endShift(ctx, driverId, now) {
  const { db, board } = ctx;
  if (!getDriver(db, driverId)?.on_shift) return { ok: true, waiting: [] };
  const jobs = db.prepare(`
    SELECT * FROM jobs WHERE driver_id = ? AND status IN ('assigned', 'collected')
    ORDER BY window_start, id`).all(driverId);
  const inVan = jobs.filter((job) => job.status === 'collected');
  if (inVan.length) {
    return { ok: false, reason: `Deliver or return first: ${inVan.map((job) => job.id).join(', ')}.` };
  }
  db.prepare('UPDATE drivers SET on_shift = 0 WHERE id = ?').run(driverId);
  board.close(driverId);
  const waiting = [];
  for (const job of jobs) {
    changeStatus(db, job.id, 'booked', now);
    const drivers = findDrivers(ctx, job.parcels);
    if (!drivers) {
      waiting.push(job.id);
      continue;
    }
    assignTo(ctx, job, drivers[0], now);
  }
  return { ok: true, waiting };
}
