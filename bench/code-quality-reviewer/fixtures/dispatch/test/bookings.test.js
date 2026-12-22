import assert from 'node:assert/strict';
import { test } from 'node:test';

import { assignDue } from '../src/assign.js';
import { bookJob, cancelJob, reschedule } from '../src/bookings.js';
import { flushTexts } from '../src/messages.js';
import { quote } from '../src/pricing.js';
import { carrier, HOUR, NOW, office, request } from './helpers.js';

test('a price counts every started kilometer and each parcel after the first', () => {
  assert.equal(quote({ meters: 5200, parcels: 1 }), 1190);
  assert.equal(quote({ meters: 5000, parcels: 3 }), 1340);
});

test('booking stores the price and confirms the window', async () => {
  const ctx = office();
  const sms = carrier();
  const { job } = bookJob(ctx, request(), NOW);
  assert.equal(job.price_cents, 1550);
  assert.equal(await flushTexts(ctx.db, sms, NOW), 1);
  assert.match(sms.texts[0], /Tuesday, March 3, between 10:00\sAM and 11:00\sAM/);
});

test('a window in the past and an oversized job are refused', () => {
  const ctx = office();
  assert.equal(bookJob(ctx, request({ windowStart: NOW - HOUR }), NOW).ok, false);
  assert.equal(bookJob(ctx, request({ parcels: 41 }), NOW).ok, false);
});

test('a waiting job moves to a new window and keeps its price', () => {
  const ctx = office();
  bookJob(ctx, request(), NOW);
  const window = { windowStart: NOW + 5 * HOUR, windowEnd: NOW + 6 * HOUR };
  const { ok, job } = reschedule(ctx, 1, window, NOW);
  assert.equal(ok, true);
  assert.equal(job.window_start, NOW + 5 * HOUR);
  assert.equal(job.price_cents, 1550);
});

test('a job with a driver cannot be rescheduled', () => {
  const ctx = office('Ana');
  bookJob(ctx, request(), NOW);
  assignDue(ctx, NOW);
  const window = { windowStart: NOW + 5 * HOUR, windowEnd: NOW + 6 * HOUR };
  assert.equal(reschedule(ctx, 1, window, NOW).ok, false);
});

test('canceling drops the reminder and tells the customer once', async () => {
  const ctx = office();
  const sms = carrier();
  bookJob(ctx, request({ windowStart: NOW + 5 * HOUR, windowEnd: NOW + 6 * HOUR }), NOW);
  await flushTexts(ctx.db, sms, NOW);
  cancelJob(ctx, 1, NOW);
  assert.equal(cancelJob(ctx, 1, NOW).repeated, true);
  assert.equal(await flushTexts(ctx.db, sms, NOW + 4 * HOUR), 1);
  assert.match(sms.texts[1], /canceled/);
});

test('a text the carrier did not take is sent five minutes later', async () => {
  const ctx = office();
  const sms = carrier({ accepted: false, reason: 'busy' }, new Error('down'));
  bookJob(ctx, request(), NOW);
  assert.equal(await flushTexts(ctx.db, sms, NOW), 0);
  assert.equal(await flushTexts(ctx.db, sms, NOW + 60_000), 0);
  assert.equal(await flushTexts(ctx.db, sms, NOW + 5 * 60_000), 0);
  assert.equal(await flushTexts(ctx.db, sms, NOW + 10 * 60_000), 1);
});
