import assert from "node:assert/strict";
import { describe, test } from "node:test";
import { receiptText } from "../src/receipts.js";
import { Site } from "../src/site.js";
import { partyOf, stay, TODAY } from "./helpers.js";

describe("change", () => {
  test("moves a stay to other dates and asks for the difference", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    const dates = { arrive: "2026-06-12", depart: "2026-06-14" };
    const { booking, toPay, toRefund } = site.change(ref, dates, TODAY);
    assert.equal(booking.arrive, "2026-06-12");
    assert.equal(booking.pitchId, "M1");
    assert.equal(toPay, 1200);
    assert.equal(toRefund, 0);
    assert.equal(site.book(stay({ guest: "Karl Brandt" }), TODAY).status, "booked");
  });

  test("moves a stay to another pitch for the same nights", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    const { booking, toPay } = site.change(ref, { pitchId: "O1" }, TODAY);
    assert.equal(booking.pitchId, "O1");
    assert.equal(booking.depart, "2026-05-10");
    assert.equal(toPay, 1200);
    assert.match(receiptText(site.booking(ref)), /Pitch O1, 2 nights/);
  });

  test("moves a stay to a cheaper pitch", () => {
    const site = new Site();
    const { ref } = site.book(stay({ pitchId: "C1" }), TODAY);
    const { booking, toPay } = site.change(ref, { pitchId: "M2" }, TODAY);
    assert.equal(booking.pitchId, "M2");
    assert.equal(booking.total, 3600);
    assert.equal(toPay, 0);
  });

  test("refuses nights another guest holds", () => {
    const site = new Site();
    site.book(stay({ arrive: "2026-06-12", depart: "2026-06-14" }), TODAY);
    const { ref } = site.book(stay({ guest: "Karl Brandt" }), TODAY);
    const dates = { arrive: "2026-06-13", depart: "2026-06-15" };
    assert.throws(() => site.change(ref, dates, TODAY), /M1 is taken/);
  });

  test("refuses a pitch that does not suit the party", () => {
    const site = new Site();
    const { ref } = site.book(stay({ party: partyOf({ dogs: 1 }) }), TODAY);
    assert.throws(() => site.change(ref, { pitchId: "L1" }, TODAY), /does not take dogs/);
  });

  test("is possible until the day before arrival", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    assert.throws(() => site.change(ref, { pitchId: "M2" }, "2026-05-08"), /day before arrival/);
    assert.equal(site.change(ref, { pitchId: "M2" }, "2026-05-07").booking.pitchId, "M2");
  });
});

describe("cancel", () => {
  test("refunds everything fourteen days before arrival", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    assert.equal(site.cancel(ref, "2026-04-24"), 3600);
  });

  test("a week before arrival frees the pitch", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    site.cancel(ref, "2026-05-01");
    assert.equal(site.booking(ref).status, "canceled");
    assert.equal(site.book(stay({ guest: "Karl Brandt" }), "2026-05-01").pitchId, "M1");
  });

  test("refunds nothing in the last week", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    assert.equal(site.cancel(ref, "2026-05-02"), 0);
  });

  test("a canceled booking cannot be canceled or changed again", () => {
    const site = new Site();
    const { ref } = site.book(stay(), TODAY);
    site.cancel(ref, TODAY);
    assert.throws(() => site.cancel(ref, TODAY), /has been canceled/);
    assert.throws(() => site.change(ref, { pitchId: "M2" }, TODAY), /has been canceled/);
  });
});
