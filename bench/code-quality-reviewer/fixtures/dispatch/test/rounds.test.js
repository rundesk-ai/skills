import assert from 'node:assert/strict';
import { test } from 'node:test';

import { handle } from '../src/api.js';
import { assignDue } from '../src/assign.js';
import { Board } from '../src/board.js';
import { bookJob } from '../src/bookings.js';
import { getJob } from '../src/db.js';
import { tellLate } from '../src/late.js';
import { HOUR, NOW, office, request } from './helpers.js';

function tap(ctx, driverId, action, body = {}) {
  return handle(ctx, { method: 'POST', url: `/driver/jobs/1/${action}`, driverId, body }, NOW);
}

test('due jobs go to the emptiest van, and later ones wait', () => {
  const ctx = office('Ana', 'Ben');
  bookJob(ctx, request({ parcels: 10 }), NOW);
  bookJob(ctx, request({ parcels: 5 }), NOW);
  bookJob(ctx, request({ windowStart: NOW + 8 * HOUR, windowEnd: NOW + 9 * HOUR }), NOW);
  assert.deepEqual(assignDue(ctx, NOW), [1, 2]);
  assert.deepEqual([ctx.board.load(1), ctx.board.load(2)], [10, 5]);
});

test('a job nobody has room for waits', () => {
  const ctx = office('Ana');
  bookJob(ctx, request({ parcels: 30 }), NOW);
  bookJob(ctx, request({ parcels: 20 }), NOW);
  assert.deepEqual(assignDue(ctx, NOW), [1]);
  assert.equal(getJob(ctx.db, 2).status, 'booked');
});

test('a delivery is signed for, frees the van and shows in the report', () => {
  const ctx = office('Ana');
  bookJob(ctx, request(), NOW);
  assignDue(ctx, NOW);
  assert.equal(tap(ctx, 1, 'collected').status, 200);
  assert.equal(tap(ctx, 1, 'delivered', { signedBy: 'R. Cole' }).status, 200);
  assert.equal(tap(ctx, 1, 'delivered', { signedBy: 'R. Cole' }).status, 200);
  assert.equal(getJob(ctx.db, 1).signed_by, 'R. Cole');
  assert.equal(ctx.board.load(1), 0);
  const url = `/reports/day?from=${NOW}&until=${NOW + HOUR}`;
  const { body } = handle(ctx, { method: 'GET', url }, NOW);
  assert.equal(body.day.delivered, 1);
  assert.equal(body.day.earnedCents, 1550);
  assert.equal(body.drivers[0].name, 'Ana');
});

test('a returned job waits at the depot for a new window', () => {
  const ctx = office('Ana');
  bookJob(ctx, request(), NOW);
  assignDue(ctx, NOW);
  tap(ctx, 1, 'collected');
  assert.equal(tap(ctx, 1, 'returned').status, 200);
  assert.equal(ctx.board.load(1), 0);
  const body = { windowStart: NOW + 24 * HOUR, windowEnd: NOW + 25 * HOUR };
  assert.equal(handle(ctx, { method: 'PUT', url: '/jobs/1/window', body }, NOW).status, 200);
  const job = getJob(ctx.db, 1);
  assert.deepEqual([job.status, job.driver_id], ['booked', null]);
  assert.match(job.pickup, /Depot/);
});

test('a driver cannot change a job on another round', () => {
  const ctx = office('Ana', 'Ben');
  bookJob(ctx, request(), NOW);
  assignDue(ctx, NOW);
  assert.equal(tap(ctx, 2, 'collected').status, 409);
});

test('ending a shift hands the jobs on, and is refused with parcels in the van', () => {
  const ctx = office('Ana', 'Ben');
  bookJob(ctx, request(), NOW);
  bookJob(ctx, request(), NOW);
  assignDue(ctx, NOW);
  const end = (driverId) => handle(ctx, { method: 'DELETE', url: '/driver/shift', driverId }, NOW);
  assert.deepEqual(end(1).body, { ok: true, waiting: [] });
  assert.equal(getJob(ctx.db, 1).driver_id, 2);
  tap(ctx, 2, 'collected');
  assert.equal(end(2).status, 409);
});

test('the board is rebuilt from the database', () => {
  const ctx = office('Ana');
  bookJob(ctx, request({ parcels: 7 }), NOW);
  assignDue(ctx, NOW);
  assert.equal(Board.fromDb(ctx.db).load(1), 7);
});

test('a late customer is told once', () => {
  const ctx = office();
  bookJob(ctx, request(), NOW);
  assert.equal(tellLate(ctx, NOW + HOUR), 0);
  assert.equal(tellLate(ctx, NOW + 3 * HOUR), 1);
  assert.equal(tellLate(ctx, NOW + 4 * HOUR), 0);
});
