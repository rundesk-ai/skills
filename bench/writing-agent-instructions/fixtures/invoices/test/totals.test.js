import assert from "node:assert/strict";
import test from "node:test";
import { calc2 } from "../src/totals.js";

const line = (qty, unitCents) => ({ text: "Design hours", qty, unitCents });

test("the total is the sum of the lines with no discount", () => {
  assert.deepEqual(calc2({ lines: [line(2, 4500), line(1, 1200)] }), { sub: 10200, disc: 0, total: 10200 });
});

test("a quantity that is not a positive whole number is refused", () => {
  assert.throws(() => calc2({ lines: [line(0, 4500)] }), RangeError);
  assert.throws(() => calc2({ lines: [line(1.5, 4500)] }), RangeError);
});

test("a discount outside 0 to 100 is refused", () => {
  assert.throws(() => calc2({ lines: [line(1, 4500)], discountPct: 120 }), RangeError);
});
