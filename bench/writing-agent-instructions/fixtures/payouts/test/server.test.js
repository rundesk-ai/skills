import assert from "node:assert/strict";
import http from "node:http";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { createApp } from "../src/server.js";
import { openStore } from "../src/store.js";

async function withServer(fn) {
  const store = openStore(mkdtempSync(join(tmpdir(), "payouts-")));
  const server = http.createServer(createApp(store));
  await new Promise((resolve) => server.listen(0, resolve));
  const base = `http://127.0.0.1:${server.address().port}`;
  try {
    await fn(base);
  } finally {
    server.close();
  }
}

const post = (url, body) =>
  fetch(url, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) });

test("a queued payout appears in the bank file", async () => {
  await withServer(async (base) => {
    const res = await post(`${base}/payouts`, { sellerId: "S-104", iban: "DE89370400440532013000", name: "Example Ceramics", amountCents: 4200 });
    assert.equal(res.status, 201);
    const file = await (await fetch(`${base}/bankfile`)).text();
    assert.equal(file.split("\r\n")[1], "DE89370400440532013000;Example Ceramics;42,00;PAYOUT 1");
  });
});

test("a payout without whole cents is refused", async () => {
  await withServer(async (base) => {
    const res = await post(`${base}/payouts`, { sellerId: "S-104", iban: "DE89370400440532013000", name: "Example Ceramics", amountCents: 42.5 });
    assert.equal(res.status, 400);
  });
});
