import { Refused } from "./errors.js";

/** Throws Refused when the show's tickets are no longer sold. */
export function requireOnSale(db, showId, now) {
  const show = db.prepare("SELECT * FROM shows WHERE id = ?").get(showId);
  if (show.is_cancelled) throw new Refused("This show is cancelled.");
  if (show.starts_at <= now) throw new Refused("This show has started.");
}

/** Ends sales for good. The next `runJobs` refunds the show's orders. */
export function cancelShow(db, showId) {
  db.prepare("UPDATE shows SET is_cancelled = 1 WHERE id = ?").run(showId);
}

/** What the box office reads after a show: seats sold, people let in, and the money kept. */
export function showReport(db, showId) {
  const { sold, entered } = db
    .prepare(
      `SELECT COUNT(*) AS sold, COUNT(scanned_at) AS entered
       FROM tickets JOIN orders ON orders.id = tickets.order_id
       WHERE orders.show_id = ? AND tickets.is_refunded = 0`,
    )
    .get(showId);
  const { charged } = db
    .prepare(
      `SELECT COALESCE(SUM(cents), 0) AS charged FROM orders WHERE show_id = ? AND status = 'paid'`,
    )
    .get(showId);
  const { refunded } = db
    .prepare(
      `SELECT COALESCE(SUM(refunds.cents), 0) AS refunded
       FROM refunds JOIN orders ON orders.id = refunds.order_id WHERE orders.show_id = ?`,
    )
    .get(showId);
  return { sold, entered, keptCents: charged - refunded };
}
