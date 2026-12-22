import assert from "node:assert/strict";
import { test } from "node:test";
import { Refused } from "../src/errors.js";
import { heldSeats, holdSeats, seatMap } from "../src/seats.js";
import { cancelShow } from "../src/shows.js";
import { MINUTE, NOW, SHOW_START, theater } from "./support.js";

const hold = ({ db, prices }, cartId, seats, now = NOW) =>
  holdSeats(db, prices, { showId: 1, cartId, seats }, now);
const states = ({ db, prices }, cartId, now = NOW) =>
  seatMap(db, prices, { showId: 1, cartId }, now).map((seat) => seat.state);

test("a held seat is the cart's own and taken for everyone else", () => {
  const t = theater();
  hold(t, "ada", ["A01"]);
  assert.deepEqual(states(t, "ada"), ["mine", "free", "free", "free"]);
  assert.deepEqual(states(t, "bo"), ["taken", "free", "free", "free"]);
  assert.throws(() => hold(t, "bo", ["A01"]), Refused);
});

test("a hold ends after ten minutes", () => {
  const t = theater();
  assert.equal(hold(t, "ada", ["A01"]), NOW + 10 * MINUTE);
  assert.throws(() => hold(t, "bo", ["A01"], NOW + 10 * MINUTE - 1), Refused);
  hold(t, "bo", ["A01"], NOW + 10 * MINUTE);
  assert.deepEqual(heldSeats(t.db, { showId: 1, cartId: "ada" }, NOW + 10 * MINUTE), []);
});

test("a new choice replaces the one before", () => {
  const t = theater();
  hold(t, "ada", ["A01", "A02"]);
  hold(t, "ada", ["A02", "B01"]);
  assert.deepEqual(states(t, "ada"), ["free", "mine", "mine", "free"]);
});

test("a choice with a taken seat changes nothing", () => {
  const t = theater();
  hold(t, "ada", ["A01"]);
  hold(t, "bo", ["B01"]);
  assert.throws(() => hold(t, "bo", ["B02", "A01"]), Refused);
  assert.deepEqual(states(t, "bo"), ["taken", "free", "mine", "free"]);
});

test("a held seat keeps its price when the section's price changes", () => {
  const t = theater();
  hold(t, "ada", ["A01"]);
  t.prices.set(1, "stalls", 3500);
  const cents = seatMap(t.db, t.prices, { showId: 1, cartId: "ada" }, NOW).map((seat) => seat.cents);
  assert.deepEqual(cents, [3000, 3500, 2000, 2000]);
});

test("a cart holds at most eight seats", () => {
  assert.throws(() => hold(theater(), "ada", Array(9).fill("A01")), Refused);
});

test("a cancelled show and one that has started are not on sale", () => {
  const t = theater();
  assert.throws(() => hold(t, "ada", ["A01"], SHOW_START), Refused);
  cancelShow(t.db, 1);
  assert.throws(() => hold(t, "ada", ["A01"]), Refused);
});
