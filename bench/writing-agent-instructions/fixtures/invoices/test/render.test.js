import assert from "node:assert/strict";
import test from "node:test";
import { renderCreditNote, renderInvoice } from "../src/render.js";

const invoice = {
  number: "2026-041",
  customer: { name: "Harbour Bakery", address: "1 Quay Street, Example Town" },
  lines: [{ text: "Logo design", qty: 1, unitCents: 60000 }],
};

test("an invoice lists its lines and total", () => {
  const text = renderInvoice(invoice);
  assert.match(text, /^Example Studio\nINVOICE 2026-041\n\nHarbour Bakery\n/);
  assert.match(text, /Total\s+EUR 600\.00\n$/);
});

test("a credit note is headed CREDIT NOTE", () => {
  assert.match(renderCreditNote(invoice), /^Example Studio\nCREDIT NOTE 2026-041\n/);
});
