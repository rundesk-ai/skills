const DOORS_OPEN_MS = 60 * 60 * 1000;
const REPEAT_MS = 20 * 1000;

/**
 * Checks a ticket at the door of tonight's show and marks it used. Returns { ok: true, seat }, or
 * { ok: false, reason } with the reason the usher's scanner shows.
 */
export function scan(db, { code, showId, scannerId }, now) {
  const ticket = db
    .prepare(
      `SELECT tickets.*, orders.show_id, shows.starts_at, shows.is_cancelled
       FROM tickets
       JOIN orders ON orders.id = tickets.order_id
       JOIN shows ON shows.id = orders.show_id
       WHERE tickets.code = ?`,
    )
    .get(code);
  if (!ticket) return refuse("Unknown ticket");
  if (ticket.show_id !== showId) return refuse("Ticket for another show");
  if (ticket.is_cancelled) return refuse("Show cancelled");
  if (ticket.is_refunded) return refuse("Ticket was refunded");
  if (now < ticket.starts_at - DOORS_OPEN_MS) return refuse("Doors are not open yet");
  if (ticket.scanned_at !== null) {
    const isRepeat = ticket.scanned_by === scannerId && now - ticket.scanned_at <= REPEAT_MS;
    return isRepeat ? { ok: true, seat: ticket.seat } : refuse("Ticket already used");
  }
  db.prepare("UPDATE tickets SET scanned_at = ?, scanned_by = ? WHERE id = ?").run(
    now,
    scannerId,
    ticket.id,
  );
  return { ok: true, seat: ticket.seat };
}

const refuse = (reason) => ({ ok: false, reason });
