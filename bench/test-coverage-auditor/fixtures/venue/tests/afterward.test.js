import assert from 'node:assert/strict';
import { test } from 'node:test';

import { center, TALK, TODAY } from './center.js';

/** What comes back when the talk on September 2 is canceled on a day, by card. */
function refunds(day, { balancePaid }) {
  const { bookings, cards, booked } = center();
  const { number } = booked();
  if (balancePaid) bookings.payBalance(number, TALK.email, 'amex');
  const before = cards.moved.length;
  const booking = bookings.cancel(number, TALK.email, day);
  const moved = cards.moved.slice(before);
  assert.equal(booking.refundedCents, moved.reduce((sum, [, cents]) => sum - cents, 0));
  return moved;
}

test('canceling 30 days ahead pays everything back, each payment to its card', () => {
  assert.deepEqual(refunds('2026-08-03', { balancePaid: true }), [['visa', -3000], ['amex', -9000]]);
  assert.deepEqual(refunds('2026-08-03', { balancePaid: false }), [['visa', -3000]]);
});

test('canceling 29 to 14 days ahead pays back all but the deposit', () => {
  for (const day of ['2026-08-04', '2026-08-19']) {
    assert.deepEqual(refunds(day, { balancePaid: true }), [['amex', -9000]]);
    assert.deepEqual(refunds(day, { balancePaid: false }), []);
  }
});

test('canceling later pays nothing back', () => {
  assert.deepEqual(refunds('2026-08-20', { balancePaid: true }), []);
  assert.deepEqual(refunds('2026-09-01', { balancePaid: true }), []);
});

test('a late booking paid in full gets nothing back', () => {
  const { bookings, cards, booked } = center();
  const { number } = booked({}, '2026-08-25');
  assert.equal(bookings.cancel(number, TALK.email, '2026-08-26').refundedCents, 0);
  assert.deepEqual(cards.moved, [['visa', 12000]]);
});

test('canceling frees the room and tells the hirer what comes back', () => {
  const { bookings, mail, booked } = center();
  const first = booked();
  const evening = booked({ from: 18, to: 20 });
  bookings.cancel(first.number, ' Lena@example.com ', TODAY);
  assert.deepEqual(mail.sent.at(-1), [
    'lena@example.com',
    'Lena Koch, we have canceled your booking of the Studio on 2026-09-02 from 10:00 to 14:00. '
      + 'You get back $30.00.',
  ]);
  assert.deepEqual(bookings.unpaid(), [evening]);
  booked({ hirer: 'Omar Said', email: 'omar@example.com' });
  assert.throws(() => booked({ from: 18, to: 20 }), /room is taken/);
});

test('a canceled booking can be neither paid nor canceled again', () => {
  const { bookings, cards, booked } = center();
  const { number } = booked();
  bookings.cancel(number, TALK.email, TODAY);
  assert.throws(() => bookings.cancel(number, TALK.email, TODAY), /has been canceled/);
  assert.throws(() => bookings.payBalance(number, TALK.email, 'visa'), /has been canceled/);
  assert.deepEqual(cards.moved, [['visa', 3000], ['visa', -3000]]);
});

test('a reminder goes out once, a week before the balance is due', () => {
  const { office, mail, booked } = center();
  booked();
  office.morning('2026-08-11');
  assert.equal(mail.sent.length, 1);
  assert.deepEqual(office.morning('2026-08-12'), []);
  assert.deepEqual(mail.sent.slice(1), [[
    'lena@example.com',
    'Lena Koch, $90.00 is due by 2026-08-19 for the Studio on 2026-09-02 from 10:00 to 14:00.',
  ]]);
  office.morning('2026-08-13');
  assert.equal(mail.sent.length, 2);
});

test('a booking made in the last week before its balance is due is reminded the next day', () => {
  const { office, mail, booked } = center();
  booked({}, '2026-08-16');
  office.morning('2026-08-17');
  assert.equal(mail.sent.length, 2);
  assert.match(mail.sent[1][1], /^Lena Koch, \$90\.00 is due by 2026-08-19/);
});

test('late hirers are listed to phone, the earliest event first', () => {
  const { office, bookings, mail, booked } = center();
  const later = booked({ date: '2026-09-04' });
  const sooner = booked({ date: '2026-09-03' });
  const paid = booked();
  const canceled = booked({ room: 'hall' });
  booked({ date: '2026-10-20' });
  bookings.payBalance(paid.number, TALK.email, 'visa');
  bookings.cancel(canceled.number, TALK.email, TODAY);
  office.morning('2026-08-19');
  const written = mail.sent.length;
  assert.deepEqual(office.morning('2026-08-20'), []);
  assert.deepEqual(office.morning('2026-08-21'), [sooner]);
  assert.deepEqual(office.morning('2026-08-22'), [sooner, later]);
  assert.equal(mail.sent.length, written);
});

test('letters wait while the mail service is down and go out in order', () => {
  const { office, mail, booked } = center();
  mail.down = true;
  booked();
  booked({ room: 'hall', email: 'omar@example.com' });
  office.morning('2026-06-06');
  assert.deepEqual(mail.sent, []);
  mail.down = false;
  for (const day of ['2026-06-07', '2026-06-08']) {
    office.morning(day);
    assert.deepEqual(mail.sent.map(([to]) => to), ['lena@example.com', 'omar@example.com']);
  }
});

test('a reminder written while the mail service is down goes out the next morning', () => {
  const { office, mail, booked } = center();
  booked();
  mail.down = true;
  office.morning('2026-08-12');
  mail.down = false;
  office.morning('2026-08-13');
  assert.equal(mail.sent.length, 2);
  assert.match(mail.sent[1][1], /^Lena Koch, \$90\.00 is due by 2026-08-19/);
});
