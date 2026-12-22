import assert from "node:assert/strict";
import { test } from "node:test";
import { Refused } from "../src/errors.js";
import { runJobs } from "../src/jobs.js";
import { refundTickets } from "../src/refunds.js";
import { cancelShow, showReport } from "../src/shows.js";
import { buy, HOUR, NOW, SHOW_START, theater, ticketsOf } from "./support.js";

const run = (t, now = NOW) => runJobs(t.db, { ...t, log: () => {} }, now);

test("a customer gets the price back without the fee, and the seat is free again", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01", "B01"]);
  const [stalls] = ticketsOf(t.db, orderId);
  assert.equal(refundTickets(t.db, { orderId, ticketIds: [stalls.id] }, NOW), 3000);
  await run(t);
  assert.deepEqual([...t.gateway.refunds.values()], [3000]);
  assert.equal((await buy(t, ["A01"], NOW, "bo")).status, "paid");
});

test("a ticket is refunded once", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01"]);
  const ticketIds = ticketsOf(t.db, orderId).map((ticket) => ticket.id);
  refundTickets(t.db, { orderId, ticketIds }, NOW);
  assert.throws(() => refundTickets(t.db, { orderId, ticketIds }, NOW), Refused);
});

test("tickets can be given back until 24 hours before the show", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01"]);
  const ticketIds = ticketsOf(t.db, orderId).map((ticket) => ticket.id);
  const last = SHOW_START - 24 * HOUR;
  assert.throws(() => refundTickets(t.db, { orderId, ticketIds }, last + 1), Refused);
  assert.equal(refundTickets(t.db, { orderId, ticketIds }, last), 3000);
});

test("a cancelled show refunds the tickets left and the fee, once", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01", "B01"]);
  refundTickets(t.db, { orderId, ticketIds: [ticketsOf(t.db, orderId)[0].id] }, NOW);
  cancelShow(t.db, 1);
  await run(t);
  await run(t);
  assert.deepEqual([...t.gateway.refunds.values()], [3000, 2150]);
});

test("a refund that gets no answer is asked for again with its reference", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01"]);
  refundTickets(t.db, { orderId, ticketIds: [ticketsOf(t.db, orderId)[0].id] }, NOW);
  t.gateway.timeouts = 3;
  await run(t);
  await run(t);
  assert.deepEqual([...t.gateway.refunds.values()], [3000]);
  assert.equal(t.db.prepare("SELECT sent_at FROM refunds").get().sent_at, NOW);
});

test("the report counts each order's money once", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01", "A02", "B01"]);
  const [first, second] = ticketsOf(t.db, orderId);
  refundTickets(t.db, { orderId, ticketIds: [first.id] }, NOW);
  refundTickets(t.db, { orderId, ticketIds: [second.id] }, NOW);
  assert.deepEqual(showReport(t.db, 1), { sold: 1, entered: 0, keptCents: 2150 });
});
