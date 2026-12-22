import assert from "node:assert/strict";
import { test } from "node:test";
import { scan } from "../src/door.js";
import { refundTickets } from "../src/refunds.js";
import { cancelShow, showReport } from "../src/shows.js";
import { buy, HOUR, NOW, SHOW_START, theater, ticketsOf } from "./support.js";

const DOORS = SHOW_START - HOUR;

async function withTicket() {
  const t = theater();
  const { orderId } = await buy(t, ["A01"]);
  const [ticket] = ticketsOf(t.db, orderId);
  const at = (now, scannerId = "left", showId = 1) =>
    scan(t.db, { code: ticket.code, showId, scannerId }, now);
  return { ...t, orderId, ticket, at };
}

test("a ticket lets one person in", async () => {
  const { db, at } = await withTicket();
  assert.deepEqual(at(DOORS), { ok: true, seat: "A01" });
  assert.equal(at(DOORS + 21_000).reason, "Ticket already used");
  assert.equal(showReport(db, 1).entered, 1);
});

test("a scan sent twice gets the first answer from the same scanner only", async () => {
  const { at } = await withTicket();
  at(DOORS);
  assert.equal(at(DOORS + 5_000).ok, true);
  assert.equal(at(DOORS + 5_000, "right").ok, false);
});

test("refuses early, unknown and other shows' tickets", async () => {
  const { db, at } = await withTicket();
  assert.equal(at(DOORS - 1).reason, "Doors are not open yet");
  assert.equal(at(DOORS, "left", 2).reason, "Ticket for another show");
  const unknown = { code: "nope", showId: 1, scannerId: "left" };
  assert.equal(scan(db, unknown, DOORS).reason, "Unknown ticket");
});

test("refuses refunded tickets and cancelled shows", async () => {
  const { db, orderId, ticket, at } = await withTicket();
  refundTickets(db, { orderId, ticketIds: [ticket.id] }, NOW);
  assert.equal(at(DOORS).reason, "Ticket was refunded");
  cancelShow(db, 1);
  assert.equal(at(DOORS).reason, "Show cancelled");
});
