import { transaction } from "./db.js";
import { Refused } from "./errors.js";
import { ask, chargeReference, refundReference } from "./gateway.js";
import { validTickets } from "./orders.js";

const REFUND_UNTIL_MS = 24 * 60 * 60 * 1000;

/** Takes tickets back from a customer, frees their seats, and returns the cents to come. */
export function refundTickets(db, { orderId, ticketIds }, now) {
  const show = db
    .prepare(
      "SELECT shows.* FROM shows JOIN orders ON orders.show_id = shows.id WHERE orders.id = ?",
    )
    .get(orderId);
  if (show.is_cancelled) throw new Refused("This show is cancelled. Your refund is on its way.");
  if (show.starts_at - now < REFUND_UNTIL_MS) {
    throw new Refused("Tickets can be given back until 24 hours before the show.");
  }
  const chosen = validTickets(db, orderId).filter((ticket) => ticketIds.includes(ticket.id));
  if (chosen.length === 0) throw new Refused("These tickets have already been given back.");
  return refund(db, orderId, chosen, 0);
}

/** Refunds every order of a cancelled show that still has tickets, with its fee. */
export function refundCancelledShows(db) {
  const orders = db
    .prepare(
      `SELECT DISTINCT orders.id, orders.fee_cents FROM orders
       JOIN shows ON shows.id = orders.show_id
       JOIN tickets ON tickets.order_id = orders.id
       WHERE shows.is_cancelled = 1 AND tickets.is_refunded = 0 ORDER BY orders.id`,
    )
    .all();
  for (const { id, fee_cents } of orders) refund(db, id, validTickets(db, id), fee_cents);
}

/** Sends the gateway each refund it has not yet accepted. */
export async function sendRefunds(db, gateway, now) {
  const refunds = db
    .prepare("SELECT id, order_id, cents FROM refunds WHERE sent_at IS NULL ORDER BY id")
    .all();
  for (const { id, order_id, cents } of refunds) {
    await ask(() =>
      gateway.refund({
        chargeReference: chargeReference(order_id),
        cents,
        reference: refundReference(id),
      }),
    );
    db.prepare("UPDATE refunds SET sent_at = ? WHERE id = ?").run(now, id);
  }
}

function refund(db, orderId, tickets, feeCents) {
  const cents = tickets.reduce((sum, ticket) => sum + ticket.cents, feeCents);
  transaction(db, () => {
    const giveBack = db.prepare("UPDATE tickets SET is_refunded = 1 WHERE id = ?");
    const free = db.prepare(
      `UPDATE seats SET order_id = NULL, cart_id = NULL, held_until = NULL, held_cents = NULL
       WHERE order_id = ? AND seat = ?`,
    );
    for (const ticket of tickets) {
      giveBack.run(ticket.id);
      free.run(orderId, ticket.seat);
    }
    db.prepare("INSERT INTO refunds (order_id, cents) VALUES (?, ?)").run(orderId, cents);
  });
  return cents;
}
