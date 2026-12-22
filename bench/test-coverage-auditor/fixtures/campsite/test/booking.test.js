import assert from "node:assert/strict";
import { describe, test } from "node:test";
import { NotPossible } from "../src/errors.js";
import { Site } from "../src/site.js";
import { partyOf, stay, TODAY } from "./helpers.js";

describe("search", () => {
  test("offers every pitch that suits the party, with its total", () => {
    const party = partyOf({ adults: 2, children: 3 });
    const found = new Site().search({ arrive: "2026-05-08", depart: "2026-05-10", party }, TODAY);
    assert.deepEqual(found, [
      { pitchId: "M2", area: "meadow", total: 3600 },
      { pitchId: "M3", area: "meadow", total: 3600 },
      { pitchId: "O1", area: "orchard", total: 4800 },
      { pitchId: "O2", area: "orchard", total: 4800 },
      { pitchId: "C1", area: "woods", total: 13000 },
    ]);
  });

  test("leaves out pitches booked on any of the nights", () => {
    const site = new Site();
    site.book(stay({ pitchId: "C1", arrive: "2026-05-08", depart: "2026-05-11" }), TODAY);
    const cabinFree = (arrive, depart) =>
      site
        .search({ arrive, depart, party: partyOf() }, TODAY)
        .some((pitch) => pitch.pitchId === "C1");
    assert.equal(cabinFree("2026-05-10", "2026-05-12"), false);
    assert.equal(cabinFree("2026-05-07", "2026-05-09"), false);
    assert.equal(cabinFree("2026-05-11", "2026-05-12"), true);
    assert.equal(cabinFree("2026-05-06", "2026-05-08"), true);
  });

  test("refuses dates outside the open months", () => {
    const site = new Site();
    const search = (arrive, depart) => () =>
      site.search({ arrive, depart, party: partyOf() }, TODAY);
    assert.throws(search("2026-03-30", "2026-04-02"), /open from 1 April/);
    assert.throws(search("2026-10-30", "2026-11-02"), /open from 1 April/);
    assert.equal(search("2026-10-30", "2026-11-01")().length, 8);
  });
});

describe("book", () => {
  test("keeps the booking under its reference", () => {
    const site = new Site();
    const first = site.book(stay(), TODAY);
    const second = site.book(stay({ pitchId: "M2" }), TODAY);
    assert.equal(first.total, 3600);
    assert.equal(first.status, "booked");
    assert.notEqual(first.ref, second.ref);
    assert.equal(site.booking(second.ref).pitchId, "M2");
    assert.throws(() => site.booking(9999), NotPossible);
  });

  test("refuses a pitch that is taken", () => {
    const site = new Site();
    site.book(stay(), TODAY);
    assert.throws(() => site.book(stay({ guest: "Karl Brandt" }), TODAY), /M1 is taken/);
    assert.equal(site.bookings().length, 1);
  });

  test("charges each night at its own season's rate", () => {
    const booking = new Site().book(stay({ arrive: "2026-07-02", depart: "2026-07-06" }), TODAY);
    assert.equal(booking.total, 2 * 2400 + 2 * 3200);
  });

  test("charges extras for every night", () => {
    const party = partyOf({ adults: 3, dogs: 2, electricity: true });
    const booking = new Site().book(stay({ pitchId: "O1", party }), TODAY);
    assert.deepEqual(booking.lines, [
      { label: "Pitch O1, 2 nights", cents: 4800 },
      { label: "Extra adults", cents: 1400 },
      { label: "Dogs", cents: 1200 },
      { label: "Electricity", cents: 900 },
    ]);
    assert.equal(booking.total, 8300);
  });

  test("includes electricity in the cabin", () => {
    const party = partyOf({ electricity: true });
    assert.equal(new Site().book(stay({ pitchId: "C1", party }), TODAY).total, 13000);
  });

  test("takes 10% off a week", () => {
    const site = new Site();
    const week = site.book(stay({ arrive: "2026-09-01", depart: "2026-09-08" }), TODAY);
    assert.deepEqual(week.lines, [
      { label: "Pitch M1, 7 nights", cents: 16800 },
      { label: "Long stay", cents: -1680 },
    ]);
    assert.equal(week.total, 15120);
    const sixNights = site.book(stay({ arrive: "2026-09-10", depart: "2026-09-16" }), TODAY);
    assert.equal(sixNights.total, 14400);
  });

  test("asks for three nights in high season", () => {
    const site = new Site();
    const book = (arrive, depart) => () => site.book(stay({ arrive, depart }), TODAY);
    assert.throws(book("2026-08-10", "2026-08-12"), /at least 3 nights/);
    assert.equal(book("2026-08-10", "2026-08-13")().total, 9600);
  });

  test("refuses a party the pitch cannot take", () => {
    const site = new Site();
    const book = (pitchId, party) => () => site.book(stay({ pitchId, party: partyOf(party) }), TODAY);
    assert.throws(book("L1", { dogs: 1 }), /does not take dogs/);
    assert.throws(book("L2", { dogs: 1 }), /does not take dogs/);
    assert.throws(book("M1", { adults: 3, children: 2 }), /sleeps 4/);
    assert.throws(book("M1", { electricity: true }), /no hookup/);
    assert.equal(book("M1", { adults: 2, children: 2, dogs: 1 })().status, "booked");
  });

  test("refuses dates that cannot be stayed", () => {
    const site = new Site();
    const book = (arrive, depart, today) => () => site.book(stay({ arrive, depart }), today);
    assert.throws(book("2026-05-08", "2026-05-10", "2026-05-09"), /from today on/);
    assert.throws(book("2026-05-08", "2026-05-08", TODAY), /at least one night/);
    assert.equal(book("2026-05-08", "2026-05-10", "2026-05-08")().status, "booked");
  });
});
