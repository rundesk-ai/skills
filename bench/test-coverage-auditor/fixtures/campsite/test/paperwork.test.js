import assert from "node:assert/strict";
import { test } from "node:test";
import { morningBoard, turnarounds, weekAhead } from "../src/board.js";
import { PITCHES } from "../src/pitches.js";
import { changeText, receiptText } from "../src/receipts.js";
import { Site } from "../src/site.js";
import { partyOf, stay, TODAY } from "./helpers.js";

test("receipt lists what the guest pays for", () => {
  const week = stay({ arrive: "2026-09-01", depart: "2026-09-08" });
  assert.equal(
    receiptText(new Site().book(week, TODAY)),
    [
      "Booking 1001 for Ines Duarte",
      "2026-09-01 to 2026-09-08",
      "",
      "Pitch M1, 7 nights     €168.00",
      "Long stay              -€16.80",
      "Total                  €151.20",
    ].join("\n"),
  );
});

test("change message says what is paid or refunded", () => {
  const booking = { ref: 1001 };
  assert.equal(
    changeText({ booking, toPay: 1250, toRefund: 0 }),
    "Booking 1001 is changed. You have €12.50 to pay.",
  );
  assert.equal(
    changeText({ booking, toPay: 0, toRefund: 900 }),
    "Booking 1001 is changed. We will refund €9.00.",
  );
  assert.equal(
    changeText({ booking, toPay: 0, toRefund: 0 }),
    "Booking 1001 is changed. There is nothing to pay.",
  );
});

test("morning board lists arrivals, departures and free pitches", () => {
  const site = new Site();
  site.book(stay({ pitchId: "O1", party: partyOf({ dogs: 1 }) }), TODAY);
  site.book(stay({ guest: "Karl Brandt", pitchId: "M2", depart: "2026-05-11" }), TODAY);
  site.book(stay({ guest: "Aoife Byrne", arrive: "2026-05-06", depart: "2026-05-08" }), TODAY);
  site.cancel(site.book(stay({ pitchId: "C1" }), TODAY).ref, TODAY);

  assert.deepEqual(morningBoard(site, PITCHES, "2026-05-08"), {
    day: "2026-05-08",
    arriving: [
      { ref: 1002, guest: "Karl Brandt", pitchId: "M2", dogs: 0 },
      { ref: 1001, guest: "Ines Duarte", pitchId: "O1", dogs: 1 },
    ],
    leaving: [{ ref: 1003, guest: "Aoife Byrne", pitchId: "M1", dogs: 0 }],
    free: 6,
  });
});

test("week ahead has a board for each of seven days", () => {
  const site = new Site();
  site.book(stay(), TODAY);
  const week = weekAhead(site, PITCHES, "2026-05-06");
  assert.deepEqual(week.map((board) => board.day).slice(0, 2), ["2026-05-06", "2026-05-07"]);
  assert.deepEqual(week.map((board) => board.free), [8, 8, 7, 7, 8, 8, 8]);
});

test("turnarounds are pitches with a departure and an arrival", () => {
  const board = {
    arriving: [{ pitchId: "M1" }, { pitchId: "O1" }],
    leaving: [{ pitchId: "C1" }, { pitchId: "O1" }],
  };
  assert.deepEqual(turnarounds(board), ["O1"]);
});
