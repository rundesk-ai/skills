import { DatabaseSync } from "node:sqlite";

const SCHEMA = `
CREATE TABLE IF NOT EXISTS shows (
  id INTEGER PRIMARY KEY, title TEXT NOT NULL, starts_at INTEGER NOT NULL,
  is_cancelled INTEGER NOT NULL DEFAULT 0
) STRICT;

CREATE TABLE IF NOT EXISTS prices (
  show_id INTEGER NOT NULL REFERENCES shows, section TEXT NOT NULL, cents INTEGER NOT NULL,
  PRIMARY KEY (show_id, section)
) STRICT;

-- An order is paying until the gateway answers, then paid or failed. Its cents include the fee.
CREATE TABLE IF NOT EXISTS orders (
  id INTEGER PRIMARY KEY, show_id INTEGER NOT NULL REFERENCES shows, email TEXT NOT NULL,
  cents INTEGER NOT NULL, fee_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'paying',
  created_at INTEGER NOT NULL, emailed_at INTEGER
) STRICT;
CREATE INDEX IF NOT EXISTS show_orders ON orders (show_id);

-- One row for each seat of each show, named like A07. A seat is held by a cart until held_until, or
-- taken by an order. held_cents is its price when the cart chose it.
CREATE TABLE IF NOT EXISTS seats (
  show_id INTEGER NOT NULL REFERENCES shows, seat TEXT NOT NULL, section TEXT NOT NULL,
  cart_id TEXT, held_until INTEGER, held_cents INTEGER, order_id INTEGER REFERENCES orders,
  PRIMARY KEY (show_id, seat)
) STRICT;
CREATE INDEX IF NOT EXISTS order_seats ON seats (order_id);

CREATE TABLE IF NOT EXISTS tickets (
  id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders, seat TEXT NOT NULL,
  cents INTEGER NOT NULL, code TEXT NOT NULL UNIQUE, is_refunded INTEGER NOT NULL DEFAULT 0,
  scanned_at INTEGER, scanned_by TEXT
) STRICT;
CREATE INDEX IF NOT EXISTS order_tickets ON tickets (order_id);

CREATE TABLE IF NOT EXISTS refunds (
  id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders, cents INTEGER NOT NULL,
  sent_at INTEGER
) STRICT;
CREATE INDEX IF NOT EXISTS order_refunds ON refunds (order_id);
`;

/** Opens the theater's database and creates any table it lacks. */
export function connect(path) {
  const db = new DatabaseSync(path, { timeout: 5000 }); // the planning program writes to it too
  db.exec(SCHEMA);
  return db;
}

/** Runs `work`, which must not await, and keeps all of its writes or none. */
export function transaction(db, work) {
  db.exec("BEGIN IMMEDIATE");
  try {
    const result = work();
    db.exec("COMMIT");
    return result;
  } catch (error) {
    db.exec("ROLLBACK");
    throw error;
  }
}
