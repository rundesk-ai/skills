import { randomUUID } from "node:crypto";
import { transaction } from "./db.js";
import { Refused } from "./errors.js";
import { ask, chargeReference, GatewayTimeout } from "./gateway.js";
import { heldSeats } from "./seats.js";
import { requireOnSale } from "./shows.js";

const FEE_CENTS = 150;
const SETTLE_AFTER_MS = 10 * 60 * 1000;

/**
 * Charges the card for the seats the cart holds. Returns the order's id and its status: paid,
 * failed when the card was declined, or paying when the gateway gave no answer; `settleOrders`
 * finds that answer out later.
 */
export async function checkOut(db, gateway, { showId, cartId, email, cardToken }, now) {
  requireOnSale(db, showId, now);
  const { orderId, cents } = transaction(db, () => {
    const seats = heldSeats(db, { showId, cartId }, now);
    if (seats.length === 0) throw new Refused("Your seats are no longer held. Choose them again.");
    const cents = seats.reduce((sum, seat) => sum + seat.held_cents, FEE_CENTS);
    const { lastInsertRowid: orderId } = db
      .prepare(
        "INSERT INTO orders (show_id, email, cents, fee_cents, created_at) VALUES (?, ?, ?, ?, ?)",
      )
      .run(showId, email, cents, FEE_CENTS, now);
    const take = db.prepare("UPDATE seats SET order_id = ? WHERE show_id = ? AND seat = ?");
    for (const { seat } of seats) take.run(orderId, showId, seat);
    return { orderId, cents };
  });
  try {
    const accepted = await ask(() =>
      gateway.charge({ cardToken, cents, reference: chargeReference(orderId) }),
    );
    return { orderId, status: finish(db, orderId, accepted) };
  } catch (error) {
    if (error instanceof GatewayTimeout) return { orderId, status: "paying" };
    throw error;
  }
}

/** Finds out what became of orders whose checkout ended with no answer from the gateway. */
export async function settleOrders(db, gateway, now) {
  // A younger order may still be in checkOut, and the gateway's word on it is not final.
  const orders = db
    .prepare("SELECT id FROM orders WHERE status = 'paying' AND created_at <= ? ORDER BY id")
    .all(now - SETTLE_AFTER_MS);
  for (const { id } of orders) {
    finish(db, id, await ask(() => gateway.wasCharged(chargeReference(id))));
  }
}

/** Emails the tickets of each paid order that has not had them. */
export async function sendTickets(db, mailer, now) {
  const orders = db
    .prepare(
      `SELECT orders.id, orders.email, shows.title
       FROM orders JOIN shows ON shows.id = orders.show_id
       WHERE orders.status = 'paid' AND orders.emailed_at IS NULL AND shows.is_cancelled = 0
       ORDER BY orders.id`,
    )
    .all();
  for (const { id, email, title } of orders) {
    const tickets = validTickets(db, id);
    if (tickets.length > 0) {
      const lines = tickets.map(({ seat, code }) => `Seat ${seat}: ${code}`);
      await mailer.send(email, `Your tickets for ${title}`, lines.join("\n"));
    }
    db.prepare("UPDATE orders SET emailed_at = ? WHERE id = ?").run(now, id);
  }
}

/** The order's tickets that have not been refunded. */
export function validTickets(db, orderId) {
  return db
    .prepare("SELECT * FROM tickets WHERE order_id = ? AND is_refunded = 0 ORDER BY id")
    .all(orderId);
}

/** Records the gateway's answer. A paid order gets its tickets; a failed one frees its seats. */
function finish(db, orderId, accepted) {
  const status = accepted ? "paid" : "failed";
  transaction(db, () => {
    db.prepare("UPDATE orders SET status = ? WHERE id = ?").run(status, orderId);
    if (accepted) {
      const seats = db
        .prepare("SELECT seat, held_cents FROM seats WHERE order_id = ? ORDER BY seat")
        .all(orderId);
      const add = db.prepare("INSERT INTO tickets (order_id, seat, cents, code) VALUES (?, ?, ?, ?)");
      for (const { seat, held_cents } of seats) add.run(orderId, seat, held_cents, randomUUID());
    } else {
      // The cart keeps what is left of its ten minutes, so the customer can try another card.
      db.prepare("UPDATE seats SET order_id = NULL WHERE order_id = ?").run(orderId);
    }
  });
  return status;
}
