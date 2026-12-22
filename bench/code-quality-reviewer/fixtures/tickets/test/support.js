import { connect } from "../src/db.js";
import { GatewayTimeout } from "../src/gateway.js";
import { checkOut } from "../src/orders.js";
import { Prices } from "../src/prices.js";
import { holdSeats } from "../src/seats.js";

export const MINUTE = 60 * 1000;
export const HOUR = 60 * MINUTE;
export const SHOW_START = Date.UTC(2026, 4, 9, 18);
export const NOW = SHOW_START - 72 * HOUR;

/** A theater with one show on sale: two stalls seats at 3000 cents and two circle at 2000. */
export function theater() {
  const db = connect(":memory:");
  db.exec(`
    INSERT INTO shows (id, title, starts_at) VALUES (1, 'Hamlet', ${SHOW_START});
    INSERT INTO prices VALUES (1, 'stalls', 3000), (1, 'circle', 2000);
    INSERT INTO seats (show_id, seat, section)
    VALUES (1, 'A01', 'stalls'), (1, 'A02', 'stalls'), (1, 'B01', 'circle'), (1, 'B02', 'circle');
  `);
  return { db, prices: new Prices(db), gateway: new FakeGateway(), mailer: new FakeMailer() };
}

export async function buy({ db, prices, gateway }, seats, now = NOW, cartId = "cart") {
  holdSeats(db, prices, { showId: 1, cartId, seats }, now);
  return checkOut(db, gateway, { showId: 1, cartId, email: "ada@example.org", cardToken: "tok" }, now);
}

export const ticketsOf = (db, orderId) =>
  db.prepare("SELECT * FROM tickets WHERE order_id = ? ORDER BY id").all(orderId);

/** Acts on each reference once. The next `timeouts` answers are lost, after the act is done. */
class FakeGateway {
  timeouts = 0;
  accepts = true;
  charges = new Map();
  refunds = new Map();

  async charge({ cents, reference }) {
    if (this.accepts) this.charges.set(reference, cents);
    this.#answer();
    return this.accepts;
  }

  async wasCharged(reference) {
    this.#answer();
    return this.charges.has(reference);
  }

  async refund({ cents, reference }) {
    this.refunds.set(reference, cents);
    this.#answer();
  }

  #answer() {
    if (this.timeouts > 0) {
      this.timeouts--;
      throw new GatewayTimeout();
    }
  }
}

class FakeMailer {
  sent = [];
  error = null;

  async send(to, subject, body) {
    if (this.error) throw this.error;
    this.sent.push({ to, subject, body });
  }
}
