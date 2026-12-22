import assert from 'node:assert/strict';
import { test } from 'node:test';

import { center, TALK, TODAY } from './center.js';

function lines(request) {
  const quote = center().quotes.give({ ...TALK, ...request }, TODAY);
  return [quote.lines.map(({ text, cents }) => [text, cents]), quote.totalCents];
}

test('a daytime hire on a weekday costs the hourly price', () => {
  assert.deepEqual(lines({}), [[['Studio, 10:00 to 14:00', 12000]], 12000]);
});

test('hours from six in the evening cost the evening price', () => {
  assert.equal(lines({ from: 16, to: 20 })[1], 2 * 3000 + 2 * 4000);
  assert.equal(lines({ from: 19, to: 22 })[1], 3 * 4000);
  assert.equal(lines({ from: 14, to: 18 })[1], 4 * 3000);
});

test('each room has its own prices', () => {
  assert.equal(lines({ room: 'hall', from: 17, to: 19 })[1], 6000 + 9000);
  assert.equal(lines({ room: 'gallery', from: 17, to: 19 })[1], 4000 + 7000);
});

test('Saturdays and Sundays cost a quarter more, Fridays and Mondays do not', () => {
  for (const date of ['2026-09-05', '2026-09-06']) {
    assert.deepEqual(lines({ date }), [
      [['Studio, 10:00 to 14:00', 12000], ['Weekend', 3000]],
      15000,
    ]);
  }
  for (const date of ['2026-09-04', '2026-09-07']) assert.equal(lines({ date })[1], 12000);
});

test('a charity pays a fifth less for the room and the full price for extras', () => {
  assert.deepEqual(lines({ charity: true, extras: ['sound', 'coffee'] }), [
    [
      ['Studio, 10:00 to 14:00', 12000],
      ['Charity discount', -2400],
      ['Sound system', 8000],
      ['Coffee and tea', 7500],
    ],
    25100,
  ]);
});

test('a charity discount counts the weekend price, and extras do not', () => {
  assert.deepEqual(lines({ date: '2026-09-05', charity: true, extras: ['piano'] }), [
    [
      ['Studio, 10:00 to 14:00', 12000],
      ['Weekend', 3000],
      ['Charity discount', -3000],
      ['Piano', 5000],
    ],
    17000,
  ]);
});

test('the form says what is missing or cannot be done', () => {
  const { quotes } = center();
  const refused = [
    [{ hirer: '  ' }, /your name/],
    [{ email: 'lena' }, /email address/],
    [{ date: TODAY }, /after today/],
    [{ date: '2026-06-01' }, /after today/],
    [{ from: 7 }, /open from 8:00 to 23:00/],
    [{ from: 20, to: 24 }, /open from 8:00 to 23:00/],
    [{ from: 10, to: 11 }, /shortest hire is 2 hours/],
    [{ from: 14, to: 10 }, /shortest hire is 2 hours/],
    [{ guests: 0 }, /takes 1 to 40 guests/],
    [{ guests: 41 }, /takes 1 to 40 guests/],
  ];
  for (const [change, message] of refused) {
    assert.throws(() => quotes.give({ ...TALK, ...change }, TODAY), message);
  }
});

test('the longest day, the shortest hire and a full room are all fine', () => {
  const { quotes } = center();
  quotes.give({ ...TALK, from: 8, to: 23, guests: 40 }, TODAY);
  quotes.give({ ...TALK, from: 10, to: 12, guests: 1 }, TODAY);
  quotes.give({ ...TALK, room: 'hall', guests: 180 }, TODAY);
  quotes.give({ ...TALK, room: 'gallery', guests: 60 }, TODAY);
  const tomorrow = quotes.give({ ...TALK, date: '2026-06-06' }, TODAY);
  assert.equal(tomorrow.number, 5);
});
