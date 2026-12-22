/**
 * The office's summary of one day, from `from` until `until`: jobs finished each way, jobs delivered
 * after their window, and what the delivered jobs were worth.
 */
export function dayReport({ db }, from, until) {
  const count = (status) => db.prepare(`
    SELECT COUNT(DISTINCT job_id) AS n FROM events WHERE status = ? AND at >= ? AND at < ?`)
    .get(status, from, until).n;
  const done = db.prepare(`
    SELECT COALESCE(SUM(j.price_cents), 0) AS cents, COALESCE(SUM(e.at > j.window_end), 0) AS late
    FROM events e JOIN jobs j ON j.id = e.job_id
    WHERE e.status = 'delivered' AND e.at >= ? AND e.at < ?`).get(from, until);
  return {
    delivered: count('delivered'),
    failed: count('failed'),
    canceled: count('canceled'),
    late: done.late,
    earnedCents: done.cents,
  };
}

/** How many jobs each driver delivered in the same span, the busiest first. */
export function driverReport({ db }, from, until) {
  return db.prepare(`
    SELECT d.id, d.name, COUNT(*) AS delivered FROM events e JOIN drivers d ON d.id = e.driver_id
    WHERE e.status = 'delivered' AND e.at >= ? AND e.at < ?
    GROUP BY d.id ORDER BY delivered DESC, d.id`).all(from, until);
}
