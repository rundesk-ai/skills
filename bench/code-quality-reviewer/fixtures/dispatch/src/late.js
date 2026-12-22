import { tx } from './db.js';
import { queueText } from './messages.js';

/** Tells each customer once when the window has passed and the job is not done. */
export function tellLate({ db }, now) {
  const late = db.prepare(`
    SELECT * FROM jobs WHERE window_end < ? AND late_told = 0
    AND status IN ('booked', 'assigned', 'collected') ORDER BY id`).all(now);
  tx(db, () => {
    for (const job of late) {
      queueText(db, 'late', job, now);
      db.prepare('UPDATE jobs SET late_told = 1 WHERE id = ?').run(job.id);
    }
  });
  return late.length;
}
