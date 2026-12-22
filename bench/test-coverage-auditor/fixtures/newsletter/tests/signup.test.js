import assert from 'node:assert/strict';
import { test } from 'node:test';

import { DAY, NOON, newsroom } from './newsroom.js';

test('a new reader is asked to confirm and gets nothing until then', () => {
  const { subscribers, letters } = newsroom();
  const reader = subscribers.signUp(' Ana@Example.com ', ['city'], NOON);
  assert.equal(reader.address, 'ana@example.com');
  assert.deepEqual(letters, [['confirm', 'ana@example.com', reader.confirmToken]]);
  assert.deepEqual(subscribers.readersOf('city'), []);
  subscribers.confirm(reader.confirmToken, NOON + DAY);
  assert.deepEqual(subscribers.readersOf('city'), [reader]);
});

test('an address with a part missing is refused', () => {
  const { subscribers, letters } = newsroom();
  for (const typed of ['', 'ana', 'ana@', 'ana@example', '@example.com']) {
    assert.throws(() => subscribers.signUp(typed, ['city'], NOON), /full email address/);
  }
  assert.deepEqual(letters, []);
});

test('signing up without a topic is refused', () => {
  const { subscribers } = newsroom();
  assert.throws(() => subscribers.signUp('ana@example.com', [], NOON), /at least one/);
});

test('the confirm link works for seven days', () => {
  const { subscribers } = newsroom();
  const ana = subscribers.signUp('ana@example.com', ['city'], NOON);
  const ben = subscribers.signUp('ben@example.com', ['city'], NOON);
  subscribers.confirm(ana.confirmToken, NOON + 7 * DAY);
  assert.throws(() => subscribers.confirm(ben.confirmToken, NOON + 7 * DAY + 1), /run out/);
  assert.deepEqual(subscribers.readersOf('city'), [ana]);
});

test('following the confirm link twice is fine', () => {
  const { subscribers } = newsroom();
  const ana = subscribers.signUp('ana@example.com', ['city'], NOON);
  subscribers.confirm(ana.confirmToken, NOON);
  assert.equal(subscribers.confirm(ana.confirmToken, NOON + 30 * DAY).state, 'active');
});

test('asking again before confirming sends a new link in place of the old one', () => {
  const { subscribers } = newsroom();
  const first = subscribers.signUp('ana@example.com', ['city'], NOON);
  const second = subscribers.signUp('ana@example.com', ['sport'], NOON + 8 * DAY);
  assert.throws(() => subscribers.confirm(first.confirmToken, NOON + 8 * DAY), /do not know/);
  subscribers.confirm(second.confirmToken, NOON + 9 * DAY);
  assert.deepEqual(subscribers.readersOf('sport'), [second]);
  assert.deepEqual(subscribers.readersOf('city'), []);
});

test('an active reader who signs up again keeps their topics and is told so', () => {
  const room = newsroom();
  const [ana] = room.readers(['ana']);
  room.subscribers.signUp('ana@example.com', ['sport'], NOON);
  assert.deepEqual(room.letters.at(-1), ['already', 'ana@example.com', ana.linkToken]);
  assert.deepEqual(room.subscribers.readersOf('city'), [ana]);
  assert.deepEqual(room.subscribers.readersOf('sport'), []);
});

test('a reader who left can come back by confirming again', () => {
  const room = newsroom();
  const [ana] = room.readers(['ana']);
  room.subscribers.leave(ana.linkToken, room.approved());
  assert.throws(() => room.subscribers.confirm(ana.confirmToken, NOON), /run out/);
  const back = room.subscribers.signUp('ana@example.com', ['city'], NOON);
  assert.deepEqual(room.subscribers.readersOf('city'), []);
  room.subscribers.confirm(back.confirmToken, NOON);
  assert.deepEqual(room.subscribers.readersOf('city'), [back]);
  assert.equal(back.linkToken, ana.linkToken);
});

test('a reader changes topics from an issue', () => {
  const room = newsroom();
  const [ana] = room.readers(['ana'], ['city', 'sport']);
  room.subscribers.chooseTopics(ana.linkToken, ['food']);
  assert.deepEqual(room.subscribers.readersOf('food'), [ana]);
  assert.deepEqual(room.subscribers.readersOf('city'), []);
  assert.throws(() => room.subscribers.chooseTopics(ana.linkToken, []), /choose Leave/);
  assert.throws(() => room.subscribers.chooseTopics('t99', ['food']), /do not know/);
});
