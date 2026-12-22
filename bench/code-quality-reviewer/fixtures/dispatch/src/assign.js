import { changeStatus } from './status.js';

const LOOK_AHEAD = 2 * 60 * 60_000;

/** The drivers on shift with room for `parcels` more, the emptiest van first. */
export function findDrivers({ db, board }, parcels) {
  const share = (driver) => board.load(driver.id) / driver.capacity;
  return db.prepare('SELECT * FROM drivers WHERE on_shift = 1 ORDER BY id').all()
    .filter((driver) => board.load(driver.id) + parcels <= driver.capacity)
    .sort((a, b) => share(a) - share(b));
}

/** Gives a booked job to a driver. */
export function assignTo({ db, board }, job, driver, now) {
  const result = changeStatus(db, job.id, 'assigned', now, driver.id);
  if (result.ok && !result.repeated) board.add(driver.id, job.parcels);
  return result;
}

/** Gives every job due in the next two hours to a driver, and returns the ids it placed. */
export function assignDue(ctx, now) {
  const due = ctx.db.prepare(`
    SELECT * FROM jobs WHERE status = 'booked' AND window_start <= ? ORDER BY window_start, id`)
    .all(now + LOOK_AHEAD);
  const placed = [];
  for (const job of due) {
    const [driver] = findDrivers(ctx, job.parcels);
    if (driver && assignTo(ctx, job, driver, now).ok) placed.push(job.id);
  }
  return placed;
}
