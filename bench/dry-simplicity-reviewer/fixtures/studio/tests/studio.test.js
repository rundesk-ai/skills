import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { board, memberCard } from "../src/board.js";
import { bookShelves, cancelBooking, collect } from "../src/bookings.js";
import { run } from "../src/cli.js";
import { addCredits, balance } from "../src/credits.js";
import { mondayOf } from "../src/dates.js";
import { callOff, light, planFiring, unload } from "../src/firings.js";
import { orderList, pour } from "../src/glazes.js";
import { shelfLabel } from "../src/labels.js";
import { noticesFor } from "../src/notices.js";
import { weekFigures, weeklyReport } from "../src/report.js";
import { createStorage } from "../src/storage.js";

const TODAY = "2026-06-08";

function studio({ program = "bisque", credits = 60 } = {}) {
  const data = {
    members: [
      { id: 1, name: "Ida", email: "ida@example.com" },
      { id: 2, name: "Tom & Jo", email: "tom@example.com" },
    ],
    credits: [],
    firings: [],
    bookings: [],
    glazes: { CEL: 20, TEN: 20, SHI: 20, MAT: 20, HON: 20 },
  };
  for (const memberId of [1, 2]) {
    addCredits(data, { memberId, amount: credits, reason: "bought", day: TODAY });
  }
  planFiring(data, { kiln: "small", program, day: "2026-06-10" });
  return data;
}

const book = (data, memberId, shelves, options) =>
  bookShelves(data, { memberId, firingId: 1, shelves, today: TODAY }, options);

test("a booking takes credits by program and shelf", () => {
  const data = studio({ program: "midfire" });
  book(data, 1, 2);
  assert.equal(balance(data, 1), 50);
});

test("a booking needs room, credits and a day within reach", () => {
  const data = studio({ credits: 8 });
  assert.throws(() => book(data, 1, 5), /4 shelves left/);
  assert.throws(() => book(data, 1, 3), /12 credits needed, 8 left/);
  planFiring(data, { kiln: "big", program: "bisque", day: "2026-06-23" });
  assert.throws(() => bookShelves(data, { memberId: 1, firingId: 2, shelves: 1, today: TODAY }), /14 days/);
});

test("a cancelled booking gives its credits back", () => {
  const data = studio({ program: "stoneware" });
  cancelBooking(data, book(data, 1, 2).id, TODAY);
  assert.equal(balance(data, 1), 60);
});

test("a firing that is called off empties the kiln and gives credits back", () => {
  const data = studio();
  book(data, 1, 2);
  book(data, 2, 1);
  const context = callOff(data, 1, TODAY);
  assert.deepEqual([balance(data, 1), balance(data, 2)], [60, 60]);
  assert.deepEqual(noticesFor(data, "calledOff", context), [
    "mail ida@example.com: The bisque firing on 2026-06-10 is called off. Your credits are back.",
    "mail tom@example.com: The bisque firing on 2026-06-10 is called off. Your credits are back.",
    "desk: Tell the small kiln crew: no firing on 2026-06-10.",
  ]);
});

test("a booking can displace the latest ones in a full firing", () => {
  const data = studio();
  book(data, 1, 3);
  book(data, 1, 1);
  book(data, 2, 1, { displace: true });
  assert.deepEqual(data.bookings.map((b) => b.status), ["booked", "displaced", "booked"]);
  assert.equal(balance(data, 1), 48);
});

test("pots go from the kiln to their potter", () => {
  const data = studio();
  book(data, 1, 2);
  light(data, 1);
  const context = unload(data, 1, "2026-06-11");
  assert.deepEqual(noticesFor(data, "fired", context), [
    "mail ida@example.com: Your pots came out of the small kiln. Please collect them by 2026-06-25.",
  ]);
  collect(data, 1);
  assert.match(memberCard(data, 1), /Ida: 52 credits\n#1 {2}2026-06-10 {2}bisque {2}collected/);
});

test("the board shows free shelves and lit kilns", () => {
  const data = studio();
  book(data, 1, 1);
  assert.equal(board(data, TODAY), "2026-06-10  small kiln  bisque  3 shelves free");
  light(data, 1);
  assert.equal(board(data, "2026-06-11"), "2026-06-10  small kiln  bisque  in the fire");
});

test("the label names the glaze and escapes the potter", () => {
  const data = studio({ program: "midfire" });
  bookShelves(data, { memberId: 2, firingId: 1, shelves: 1, glaze: "MAT", today: TODAY });
  const label = shelfLabel(data, 1);
  assert.match(label, /Tom &#38; Jo/);
  assert.match(label, /Matt blue \(food safe: no\)/);
});

test("the supplier's file lists what fills the low buckets", () => {
  const data = studio();
  pour(data, "MAT", 17);
  assert.equal(orderList(data), "article,description,un_number,litres\nMAT,Matt blue,3077,17");
});

test("weeks start on Monday", () => {
  assert.equal(mondayOf("2026-06-14"), "2026-06-08");
  assert.equal(mondayOf("2026-06-08"), "2026-06-08");
});

test("the weekly report covers the last full week", () => {
  const data = studio();
  book(data, 1, 3);
  light(data, 1);
  unload(data, 1, "2026-06-11");
  assert.equal(
    weeklyReport(data, "2026-06-15"),
    [
      "Week 2026-06-08 to 2026-06-14",
      "Firings unloaded: 1, 3 of 4 shelves used",
      "Credits: 120 bought, 12 used",
      "Past the collection day: 0",
      "Glazes to order: none",
    ].join("\n"),
  );
});

test("the week's energy is counted per kiln", () => {
  const data = studio();
  light(data, 1);
  unload(data, 1, "2026-06-11");
  assert.deepEqual(weekFigures(data, "2026-06-15").energy, { small: 63 });
});

test("only known storage can be created", () => {
  assert.throws(() => createStorage("cloud", {}), /unknown storage "cloud", expected one of file/);
});

test("a command changes the data file", () => {
  const folder = mkdtempSync(join(tmpdir(), "studio-"));
  try {
    const path = join(folder, "studio.json");
    writeFileSync(path, JSON.stringify(studio()));
    assert.match(run([path, "book", "1", "1", "2"], TODAY), /no glaze/);
    assert.equal(JSON.parse(readFileSync(path, "utf8")).bookings.length, 1);
    assert.throws(() => run([path, "fly"], TODAY), /"fly" is not one of/);
  } finally {
    rmSync(folder, { recursive: true });
  }
});
