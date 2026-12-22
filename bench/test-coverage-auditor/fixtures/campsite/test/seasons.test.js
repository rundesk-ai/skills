import assert from "node:assert/strict";
import { test } from "node:test";
import { seasonOf } from "../src/seasons.js";

test("each season runs from its first night to its last", () => {
  const seasons = [
    ["2026-01-01", "2026-03-31", "closed"],
    ["2026-04-01", "2026-05-21", "low"],
    ["2026-05-22", "2026-07-03", "mid"],
    ["2026-07-04", "2026-08-30", "high"],
    ["2026-08-31", "2026-09-20", "mid"],
    ["2026-09-21", "2026-10-31", "low"],
    ["2026-11-01", "2026-12-31", "closed"],
  ];
  for (const [first, last, name] of seasons) {
    assert.equal(seasonOf(first), name, first);
    assert.equal(seasonOf(last), name, last);
  }
});
