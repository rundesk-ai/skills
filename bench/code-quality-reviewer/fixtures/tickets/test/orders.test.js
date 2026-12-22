import assert from "node:assert/strict";
import { test } from "node:test";
import { Refused } from "../src/errors.js";
import { MailDown, runJobs } from "../src/jobs.js";
import { checkOut } from "../src/orders.js";
import { holdSeats } from "../src/seats.js";
import { cancelShow, showReport } from "../src/shows.js";
import { buy, HOUR, MINUTE, NOW, theater, ticketsOf } from "./support.js";

const run = (t, now) => runJobs(t.db, { ...t, log: () => {} }, now);

test("a paid order has one ticket a seat and one fee", async () => {
  const t = theater();
  const { orderId, status } = await buy(t, ["A01", "B01"]);
  assert.equal(status, "paid");
  assert.deepEqual([...t.gateway.charges.values()], [5150]);
  assert.deepEqual(ticketsOf(t.db, orderId).map(({ seat, cents }) => [seat, cents]), [
    ["A01", 3000],
    ["B01", 2000],
  ]);
});

test("the customer pays the price at the time of the choice", async () => {
  const t = theater();
  holdSeats(t.db, t.prices, { showId: 1, cartId: "ada", seats: ["A01"] }, NOW);
  t.prices.set(1, "stalls", 3500);
  await checkOut(t.db, t.gateway, { showId: 1, cartId: "ada", email: "a@b.c", cardToken: "tok" }, NOW);
  assert.deepEqual([...t.gateway.charges.values()], [3150]);
});

test("a hold that has ended cannot be paid for", async () => {
  const t = theater();
  holdSeats(t.db, t.prices, { showId: 1, cartId: "ada", seats: ["A01"] }, NOW);
  const order = { showId: 1, cartId: "ada", email: "a@b.c", cardToken: "tok" };
  await assert.rejects(checkOut(t.db, t.gateway, order, NOW + 10 * MINUTE), Refused);
});

test("a charge that times out is made once", async () => {
  const t = theater();
  t.gateway.timeouts = 2;
  assert.equal((await buy(t, ["A01"])).status, "paid");
  assert.equal(t.gateway.charges.size, 1);
});

test("a declined card leaves the seats with the cart", async () => {
  const t = theater();
  t.gateway.accepts = false;
  const { status } = await buy(t, ["A01"]);
  assert.equal(status, "failed");
  t.gateway.accepts = true;
  const order = { showId: 1, cartId: "cart", email: "a@b.c", cardToken: "tok2" };
  assert.equal((await checkOut(t.db, t.gateway, order, NOW + MINUTE)).status, "paid");
});

test("an unanswered charge is settled later and its tickets are sent", async () => {
  const t = theater();
  t.gateway.timeouts = 3;
  const { orderId, status } = await buy(t, ["A01"]);
  assert.equal(status, "paying");
  await run(t, NOW + MINUTE);
  assert.equal(ticketsOf(t.db, orderId).length, 0);
  await run(t, NOW + 10 * MINUTE);
  assert.equal(ticketsOf(t.db, orderId).length, 1);
  assert.equal(t.mailer.sent.length, 1);
});

test("an order the gateway never charged frees its seats", async () => {
  const t = theater();
  t.gateway.timeouts = 3;
  await buy(t, ["A01"]);
  t.gateway.charges.clear();
  await run(t, NOW + 10 * MINUTE);
  assert.equal((await buy(t, ["A01"], NOW + HOUR, "bo")).status, "paid");
});

test("tickets are emailed once, and later when the mail service was down", async () => {
  const t = theater();
  const { orderId } = await buy(t, ["A01"]);
  t.mailer.error = new MailDown();
  await run(t, NOW + MINUTE);
  t.mailer.error = null;
  await run(t, NOW + 2 * MINUTE);
  await run(t, NOW + 3 * MINUTE);
  assert.equal(t.mailer.sent.length, 1);
  assert.ok(t.mailer.sent[0].body.includes(ticketsOf(t.db, orderId)[0].code));
});

test("a cancelled show refunds an order whose payment was found later", async () => {
  const t = theater();
  t.gateway.timeouts = 3;
  await buy(t, ["A01"]);
  cancelShow(t.db, 1);
  await run(t, NOW + 10 * MINUTE);
  assert.deepEqual([...t.gateway.refunds.values()], [3150]);
  assert.equal(t.mailer.sent.length, 0);
  assert.equal(showReport(t.db, 1).keptCents, 0);
});
