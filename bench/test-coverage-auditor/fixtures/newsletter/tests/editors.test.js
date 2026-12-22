import assert from 'node:assert/strict';
import { test } from 'node:test';

import { archivePage } from '../src/archive.js';
import { report } from '../src/report.js';
import { MINUTE, NOON, newsroom } from './newsroom.js';

test('an issue goes out only once a second editor approves it', () => {
  const { issues, desk, provider, readers } = newsroom();
  readers(['ana']);
  const issue = issues.draft('city', 'mara', { subject: 'Tuesday', body: 'Hello.' });
  desk.tick(NOON);
  assert.throws(() => issues.approve(issue, 'mara', NOON), /Another editor/);
  desk.tick(NOON);
  assert.deepEqual(provider.batches, []);
  issues.approve(issue, 'jon', NOON);
  desk.tick(NOON);
  assert.deepEqual(provider.batches, [['ana@example.com']]);
});

test('an empty issue is not approved', () => {
  const { issues } = newsroom();
  const noText = issues.draft('city', 'mara', { subject: 'Tuesday', body: ' ' });
  const noSubject = issues.draft('city', 'mara', { subject: '', body: 'Hello.' });
  assert.throws(() => issues.approve(noText, 'jon', NOON), /a subject and a text/);
  assert.throws(() => issues.approve(noSubject, 'jon', NOON), /a subject and a text/);
});

test('an edit after approval needs a new approval, not from its own editor', () => {
  const { issues, desk, approved } = newsroom();
  const issue = approved();
  issues.edit(issue, 'jon', { body: 'Hello again.' });
  assert.equal(issue.subject, 'Tuesday');
  assert.equal(issue.body, 'Hello again.');
  desk.tick(NOON);
  assert.equal(issue.state, 'draft');
  assert.throws(() => issues.approve(issue, 'jon', NOON), /Another editor/);
  issues.approve(issue, 'mara', NOON);
  assert.equal(issue.state, 'approved');
  assert.throws(() => issues.approve(issue, 'mara', NOON), /already approved/);
});

test('a canceled issue stays in the office', () => {
  const { issues, desk, provider, readers, approved } = newsroom();
  readers(['ana']);
  const issue = issues.cancel(approved());
  desk.tick(NOON);
  assert.deepEqual(provider.batches, []);
  assert.equal(issue.state, 'canceled');
});

test('an issue on its way can be neither edited nor canceled', () => {
  const { issues, desk, readers, approved } = newsroom({ batchSize: 1 });
  readers(['ana', 'ben']);
  const issue = approved();
  desk.tick(NOON);
  assert.throws(() => issues.edit(issue, 'mara', { subject: 'Late' }), /already sending/);
  assert.throws(() => issues.cancel(issue), /already sending/);
  assert.equal(issue.subject, 'Tuesday');
});

test('the report gives the figures of one issue', () => {
  const { desk, feedback, readers, approved } = newsroom();
  readers(['ana', 'ben', 'cleo', 'dev', 'eva', 'finn']);
  const issue = approved();
  desk.tick(NOON);
  for (const name of ['ana', 'ben', 'cleo', 'dev']) {
    feedback.receive({ type: 'delivered', address: `${name}@example.com`, issueId: issue.id });
  }
  feedback.receive({ type: 'soft-bounce', address: 'eva@example.com', issueId: issue.id });
  feedback.receive({ type: 'hard-bounce', address: 'finn@example.com', issueId: issue.id });
  feedback.receive({ type: 'complaint', address: 'ana@example.com', issueId: issue.id });
  assert.deepEqual(report(issue), {
    subject: 'Tuesday',
    sent: 6,
    deliveredPercent: 66.7,
    bouncedPercent: 33.3,
    complaints: 1,
    left: 0,
  });
});

test('an issue nobody wanted has a report without figures', () => {
  const { desk, provider, approved } = newsroom();
  const issue = approved();
  desk.tick(NOON);
  assert.equal(issue.state, 'sent');
  assert.deepEqual(provider.batches, []);
  assert.equal(report(issue).sent, 0);
  assert.equal(report(issue).deliveredPercent, 0);
});

test('the archive shows ten issues a page, the newest first', () => {
  const { issues, desk, approved } = newsroom();
  for (let n = 1; n <= 12; n += 1) approved(`City ${n}`, 'city', NOON + n * MINUTE);
  approved('Sport 1', 'sport', NOON);
  approved('Tomorrow', 'city', NOON + 90 * MINUTE);
  for (let n = 0; n <= 10; n += 1) desk.tick(NOON + n * MINUTE);
  assert.equal(archivePage(issues, 'city', 1).hasOlder, false);
  for (let n = 11; n <= 12; n += 1) desk.tick(NOON + n * MINUTE);

  const first = archivePage(issues, 'city', 1);
  assert.equal(first.issues.length, 10);
  assert.deepEqual(first.issues[0], { id: 12, subject: 'City 12', sentAt: NOON + 12 * MINUTE });
  assert.equal(first.hasOlder, true);

  const second = archivePage(issues, 'city', 2);
  assert.deepEqual(second.issues.map((issue) => issue.subject), ['City 2', 'City 1']);
  assert.equal(second.hasOlder, false);
});
