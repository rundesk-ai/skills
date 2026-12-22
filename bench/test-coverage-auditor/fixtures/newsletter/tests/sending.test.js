import assert from 'node:assert/strict';
import { test } from 'node:test';

import { MINUTE, NOON, newsroom } from './newsroom.js';

test('an issue waits for its time', () => {
  const { desk, provider, readers, approved } = newsroom();
  readers(['ana']);
  approved('Tuesday', 'city', NOON);
  desk.tick(NOON - 1);
  assert.deepEqual(provider.batches, []);
  desk.tick(NOON);
  assert.deepEqual(provider.batches, [['ana@example.com']]);
});

test('an issue goes to the active readers of its topic', () => {
  const { desk, provider, readers, subscribers, approved } = newsroom();
  const [, ben] = readers(['ana', 'ben']);
  readers(['cleo'], ['sport']);
  subscribers.signUp('dev@example.com', ['city'], NOON);
  subscribers.leave(ben.linkToken, approved('Monday', 'sport', NOON + MINUTE));
  approved();
  desk.tick(NOON);
  assert.deepEqual(provider.batches, [['ana@example.com']]);
});

test('each tick sends one batch until everyone has the issue', () => {
  const { desk, provider, readers, approved } = newsroom({ batchSize: 2 });
  readers(['ana', 'ben', 'cleo', 'dev', 'eva']);
  const issue = approved();
  desk.tick(NOON);
  assert.deepEqual(provider.batches, [['ana@example.com', 'ben@example.com']]);
  assert.equal(issue.state, 'sending');
  for (let n = 1; n <= 4; n += 1) desk.tick(NOON + n * MINUTE);
  assert.deepEqual(provider.batches, [
    ['ana@example.com', 'ben@example.com'],
    ['cleo@example.com', 'dev@example.com'],
    ['eva@example.com'],
  ]);
  assert.equal(issue.state, 'sent');
  assert.equal(issue.sent, 5);
  assert.equal(issue.sentAt, NOON + 2 * MINUTE);
});

test('a refused batch is tried again at the next tick', () => {
  const { desk, provider, readers, approved } = newsroom({ batchSize: 2 });
  readers(['ana', 'ben', 'cleo', 'dev', 'eva']);
  const issue = approved();
  desk.tick(NOON);
  provider.refuse = 1;
  desk.tick(NOON + MINUTE);
  assert.equal(issue.state, 'sending');
  assert.equal(provider.batches.length, 1);

  for (let n = 2; n <= 6; n += 1) desk.tick(NOON + n * MINUTE);
  const reached = new Set(provider.batches.flat());
  assert.deepEqual([...reached].sort(), [
    'ana@example.com',
    'ben@example.com',
    'cleo@example.com',
    'dev@example.com',
    'eva@example.com',
  ]);
  assert.equal(issue.state, 'sent');
});

test('two issues go out side by side, and one refusal does not hold up the other', () => {
  const { desk, provider, readers, approved } = newsroom();
  readers(['ana'], ['city']);
  readers(['ben'], ['sport']);
  const sport = approved('Goals', 'sport', NOON - MINUTE);
  const city = approved('Tuesday', 'city', NOON);
  provider.refuse = 1;
  desk.tick(NOON);
  assert.deepEqual([sport.state, city.state], ['sending', 'sent']);
  desk.tick(NOON + MINUTE);
  assert.equal(sport.state, 'sent');
  assert.deepEqual(provider.batches, [['ana@example.com'], ['ben@example.com']]);
});

test('a reader leaves with the link in an issue', () => {
  const { desk, provider, readers, subscribers, approved } = newsroom({ batchSize: 2 });
  const [ana] = readers(['ana', 'ben', 'cleo']);
  const issue = approved();
  desk.tick(NOON);
  assert.equal(subscribers.leave(ana.linkToken, issue).state, 'left');
  desk.tick(NOON + MINUTE);
  assert.equal(issue.state, 'sent');

  approved('Wednesday', 'city', NOON + 2 * MINUTE);
  desk.tick(NOON + 2 * MINUTE);
  assert.deepEqual(provider.batches.at(-1), ['ben@example.com', 'cleo@example.com']);
  assert.throws(() => subscribers.leave('t99', issue), /do not know/);
});

test('each copy carries its own links and safe text', () => {
  const { desk, provider, readers, issues } = newsroom();
  const [ana] = readers(['ana']);
  const issue = issues.draft('city', 'mara', {
    subject: 'Parks & trams',
    body: 'The "5 < 6" line\nreopens.\n\n\nSee you there.\n',
  });
  issues.approve(issue, 'jon', NOON);
  desk.tick(NOON);
  const leave = `https://news.example/leave/${issue.id}/${ana.linkToken}`;
  assert.deepEqual(provider.last, {
    to: 'ana@example.com',
    subject: 'Parks & trams',
    headers: { 'List-Unsubscribe': `<${leave}>` },
    html: [
      '<h1>Parks &amp; trams</h1>',
      '<p>The &quot;5 &lt; 6&quot; line\nreopens.</p>',
      '<p>See you there.</p>',
      `<p><a href="https://news.example/topics/${ana.linkToken}">Choose newsletters</a> `
        + `<a href="${leave}">Leave</a></p>`,
    ].join('\n'),
  });
});

test('a hard bounce drops the address at once', () => {
  const { feedback, readers, subscribers, approved } = newsroom();
  const [ana, ben] = readers(['ana', 'ben']);
  const issue = approved();
  feedback.receive({ type: 'hard-bounce', address: ana.address, issueId: issue.id });
  assert.equal(ana.state, 'undeliverable');
  assert.deepEqual(subscribers.readersOf('city'), [ben]);
});

test('the third soft bounce drops the address', () => {
  const { feedback, readers, subscribers, approved } = newsroom();
  const [ana] = readers(['ana']);
  for (const subject of ['Monday', 'Tuesday']) {
    feedback.receive({ type: 'soft-bounce', address: ana.address, issueId: approved(subject).id });
  }
  assert.deepEqual(subscribers.readersOf('city'), [ana]);
  const third = approved('Wednesday');
  feedback.receive({ type: 'soft-bounce', address: ana.address, issueId: third.id });
  assert.deepEqual(subscribers.readersOf('city'), []);
  assert.equal(third.bounced, 1);
});

test('a dropped address can sign up again and starts afresh', () => {
  const { feedback, readers, subscribers, approved } = newsroom();
  const [ana] = readers(['ana']);
  const issue = approved();
  for (let n = 0; n < 3; n += 1) {
    feedback.receive({ type: 'soft-bounce', address: ana.address, issueId: issue.id });
  }
  const back = subscribers.signUp(ana.address, ['city'], NOON);
  subscribers.confirm(back.confirmToken, NOON);
  feedback.receive({ type: 'soft-bounce', address: ana.address, issueId: issue.id });
  assert.deepEqual(subscribers.readersOf('city'), [back]);
});
