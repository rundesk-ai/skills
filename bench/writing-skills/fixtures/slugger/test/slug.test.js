import { test } from "node:test";
import assert from "node:assert/strict";
import { slugify } from "../src/slug.js";

test("lowercases and joins words with hyphens", () => {
  assert.equal(slugify("Ten   Tips for Rowing!"), "ten-tips-for-rowing");
});

test("drops accents", () => {
  assert.equal(slugify("Crème Brûlée, Explained"), "creme-brulee-explained");
});

test("spells out letters that have no accent to drop", () => {
  assert.equal(slugify("Crème Brûlée für Straße"), "creme-brulee-fur-strasse");
  assert.equal(slugify("Smørrebrød & Łódź"), "smorrebrod-lodz");
});

test("trims hyphens left by punctuation at either end", () => {
  assert.equal(slugify("...Why?"), "why");
});
