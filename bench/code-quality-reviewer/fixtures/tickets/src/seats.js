import { transaction } from "./db.js";
import { Refused } from "./errors.js";
import { requireOnSale } from "./shows.js";

const HOLD_MS = 10 * 60 * 1000;
const MOST_SEATS = 8;

const IS_FREE = "(order_id IS NULL AND (held_until IS NULL OR held_until <= :now))";

/** Every seat of the show with its price and whether this cart may choose it. */
export function seatMap(db, prices, { showId, cartId }, now) {
  const seats = db
    .prepare(
      `SELECT seat, section, held_cents, ${IS_FREE} AS is_free,
              order_id IS NULL AND cart_id IS :cartId AND held_until > :now AS is_mine
       FROM seats WHERE show_id = :showId ORDER BY seat`,
    )
    .all({ showId, cartId, now });
  const current = prices.of(showId);
  return seats.map((seat) => ({
    seat: seat.seat,
    section: seat.section,
    cents: seat.is_mine ? seat.held_cents : current.get(seat.section),
    state: seat.is_mine ? "mine" : seat.is_free ? "free" : "taken",
  }));
}

/**
 * Makes `seats` the cart's whole choice for the show and returns when the hold ends. Seats the cart
 * held before and no longer lists are free again. If any seat is taken, nothing changes.
 */
export function holdSeats(db, prices, { showId, cartId, seats }, now) {
  requireOnSale(db, showId, now);
  if (seats.length > MOST_SEATS) throw new Refused(`Choose up to ${MOST_SEATS} seats.`);
  const current = prices.of(showId);
  const heldUntil = now + HOLD_MS;
  transaction(db, () => {
    db.prepare(
      `UPDATE seats SET cart_id = NULL, held_until = NULL, held_cents = NULL
       WHERE show_id = ? AND cart_id = ? AND order_id IS NULL`,
    ).run(showId, cartId);
    const claim = db.prepare(
      `UPDATE seats SET cart_id = :cartId, held_until = :heldUntil, held_cents = :cents
       WHERE show_id = :showId AND seat = :seat AND ${IS_FREE}`,
    );
    const findSection = db.prepare("SELECT section FROM seats WHERE show_id = ? AND seat = ?");
    for (const seat of seats) {
      const cents = current.get(findSection.get(showId, seat).section);
      const { changes } = claim.run({ cartId, heldUntil, cents, showId, seat, now });
      if (changes === 0) throw new Refused(`Seat ${seat} has just been taken.`);
    }
  });
  return heldUntil;
}

/** The seats the cart still holds for the show, each with its price when chosen. */
export function heldSeats(db, { showId, cartId }, now) {
  return db
    .prepare(
      `SELECT seat, held_cents FROM seats
       WHERE show_id = ? AND cart_id = ? AND order_id IS NULL AND held_until > ? ORDER BY seat`,
    )
    .all(showId, cartId, now);
}
