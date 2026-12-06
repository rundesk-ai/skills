import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { buildBankFile, HEADER } from "../src/bankfile.js";
import { formatAmount } from "../src/money.js";

const sample = JSON.parse(readFileSync(new URL("./sample-payouts.json", import.meta.url), "utf8"));

test("amounts are euros with a comma and two decimals", () => {
  assert.equal(formatAmount(125000), "1250,00");
  assert.equal(formatAmount(1999), "19,99");
  assert.equal(formatAmount(5), "0,05");
});

test("an amount that is not whole cents is refused", () => {
  assert.throws(() => formatAmount(19.5), RangeError);
  assert.throws(() => formatAmount(-100), RangeError);
});

test("the file is the header and one CRLF line per payout", () => {
  assert.equal(
    buildBankFile(sample),
    `${HEADER}\r\n` +
      "DE89370400440532013000;Example Ceramics;1250,00;PAYOUT 1\r\n" +
      "FR1420041010050500013M02606;Lamps  Shades & Co Example;19,99;PAYOUT 2\r\n",
  );
});

test("an empty queue is the header alone", () => {
  assert.equal(buildBankFile([]), `${HEADER}\r\n`);
});
