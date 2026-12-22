import assert from 'node:assert/strict';
import { test } from 'node:test';

import { CardDeclined } from '../src/errors.js';
import { center, TALK, TODAY } from './center.js';

test('a booking takes a quarter of the price and confirms it by mail', () => {
  const { cards, mail, booked } = center();
  const booking = booked({ hirer: ' Lena Koch ', email: ' Lena@Example.com' });
  assert.deepEqual(cards.moved, [['visa', 3000]]);
  assert.equal(booking.balanceDue, '2026-08-19');
  assert.deepEqual(mail.sent, [[
    'lena@example.com',
    'Lena Koch, you have booked the Studio on 2026-09-02 from 10:00 to 14:00. '
      + 'We have received $30.00. The other $90.00 is due by 2026-08-19.',
  ]]);
});

test('a booking less than 14 days ahead takes the whole price', () => {
  const { cards, mail, bookings, booked } = center();
  booked({}, '2026-08-20');
  assert.deepEqual(cards.moved, [['visa', 12000]]);
  assert.match(mail.sent[0][1], /We have received \$120\.00\.$/);
  assert.deepEqual(bookings.unpaid(), []);
});

test('a booking exactly 14 days ahead still takes a deposit', () => {
  const { cards, booked } = center();
  booked({}, '2026-08-19');
  assert.deepEqual(cards.moved, [['visa', 3000]]);
});

test('the deposit and the balance are whole cents that add up to the price', () => {
  const { cards, bookings, booked } = center();
  const { number } = booked({ guests: 31, extras: ['coffee'] });
  bookings.payBalance(number, TALK.email, 'visa');
  assert.deepEqual(cards.moved, [['visa', 4938], ['visa', 14812]]);
});

test('a quote holds its price for 14 days', () => {
  const { quotes, bookings, cards } = center();
  const first = quotes.give(TALK, TODAY);
  const second = quotes.give({ ...TALK, date: '2026-09-03' }, TODAY);
  assert.equal(first.goodUntil, '2026-06-19');
  bookings.book(first.number, 'visa', '2026-06-19');
  assert.throws(() => bookings.book(second.number, 'visa', '2026-06-20'), /has run out/);
  assert.throws(() => bookings.book(9, 'visa', TODAY), /no quote with that number/);
  assert.equal(cards.moved.length, 1);
});

test('a quote cannot be booked once its event has come', () => {
  const { quotes, bookings, cards } = center();
  const morning = quotes.give(TALK, '2026-08-30');
  const evening = quotes.give({ ...TALK, from: 18, to: 20 }, '2026-08-30');
  bookings.book(evening.number, 'visa', '2026-09-01');
  assert.throws(() => bookings.book(morning.number, 'visa', '2026-09-02'), /has run out/);
  assert.deepEqual(cards.moved, [['visa', 8000]]);
});

test('a quote is booked once', () => {
  const { quotes, bookings, cards } = center();
  const { number } = quotes.give(TALK, TODAY);
  bookings.book(number, 'visa', TODAY);
  assert.throws(() => bookings.book(number, 'visa', TODAY), /already booked/);
  assert.deepEqual(cards.moved, [['visa', 3000]]);
});

test('the first to book gets the room, and nobody else is charged', () => {
  const { quotes, bookings, cards } = center();
  const lena = quotes.give(TALK, TODAY);
  const omar = quotes.give({ ...TALK, from: 12, to: 16, email: 'omar@example.com' }, TODAY);
  bookings.book(omar.number, 'amex', TODAY);
  assert.throws(() => bookings.book(lena.number, 'visa', TODAY), /room is taken/);
  assert.deepEqual(cards.moved, [['amex', 3000]]);
});

test('two hires have an hour between them for cleaning', () => {
  const { booked } = center();
  booked({ from: 12, to: 15 });
  for (const [from, to] of [[9, 12], [15, 18], [13, 15], [10, 20]]) {
    assert.throws(() => booked({ from, to }), /room is taken/, `${from} to ${to}`);
  }
  booked({ from: 9, to: 11 });
  booked({ from: 16, to: 18 });
});

test('another room or another day is free', () => {
  const { booked } = center();
  booked();
  booked({ room: 'gallery' });
  booked({ date: '2026-09-03' });
});

test('a declined card books nothing, and the hirer can try another', () => {
  const { quotes, bookings, cards, mail } = center();
  const { number } = quotes.give(TALK, TODAY);
  cards.declining = true;
  assert.throws(() => bookings.book(number, 'visa', TODAY), CardDeclined);
  assert.deepEqual(mail.sent, []);
  assert.deepEqual(bookings.unpaid(), []);
  cards.declining = false;
  bookings.book(number, 'amex', TODAY);
  assert.deepEqual(cards.moved, [['amex', 3000]]);
});

test('the hirer pays the balance once', () => {
  const { bookings, cards, booked } = center();
  const { number } = booked();
  assert.equal(bookings.payBalance(number, ' LENA@example.com', 'amex').paidCents, 12000);
  assert.deepEqual(cards.moved, [['visa', 3000], ['amex', 9000]]);
  assert.throws(() => bookings.payBalance(number, TALK.email, 'amex'), /already paid/);
  assert.equal(cards.moved.length, 2);
  assert.deepEqual(bookings.unpaid(), []);
});

test('a declined balance is still owed', () => {
  const { bookings, cards, booked } = center();
  const { number } = booked();
  cards.declining = true;
  assert.throws(() => bookings.payBalance(number, TALK.email, 'visa'), CardDeclined);
  assert.deepEqual(bookings.unpaid().map((booking) => booking.number), [number]);
  cards.declining = false;
  bookings.payBalance(number, TALK.email, 'visa');
  assert.deepEqual(cards.moved, [['visa', 3000], ['visa', 9000]]);
});

test('nobody but the hirer can pay for or cancel a booking', () => {
  const { bookings, cards, booked } = center();
  const { number } = booked();
  assert.throws(() => bookings.payBalance(number, 'omar@example.com', 'amex'), /no booking/);
  assert.throws(() => bookings.cancel(number, 'omar@example.com', TODAY), /no booking/);
  assert.throws(() => bookings.cancel(7, TALK.email, TODAY), /no booking/);
  assert.equal(cards.moved.length, 1);
  assert.equal(bookings.unpaid().length, 1);
});
