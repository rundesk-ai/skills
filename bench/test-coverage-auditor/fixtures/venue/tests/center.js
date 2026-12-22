import { Bookings } from '../src/bookings.js';
import { Calendar } from '../src/calendar.js';
import { CardDeclined, MailDown } from '../src/errors.js';
import { Office } from '../src/office.js';
import { Outbox } from '../src/outbox.js';
import { Quotes } from '../src/quotes.js';

/** A Friday, 89 days before the talk. */
export const TODAY = '2026-06-05';

export const TALK = {
  room: 'studio',
  date: '2026-09-02',
  from: 10,
  to: 14,
  guests: 30,
  extras: [],
  charity: false,
  hirer: 'Lena Koch',
  email: 'lena@example.com',
};

/** The center with a card terminal and a mail service that keep what they are given. */
export function center() {
  const cards = {
    moved: [],
    declining: false,
    charge(card, cents) {
      if (this.declining) throw new CardDeclined('Your bank refused the payment.');
      this.moved.push([card, cents]);
    },
    refund(card, cents) {
      this.moved.push([card, -cents]);
    },
  };
  const mail = {
    sent: [],
    down: false,
    send(to, text) {
      if (this.down) throw new MailDown('no answer');
      this.sent.push([to, text]);
    },
  };
  const quotes = new Quotes();
  const outbox = new Outbox(mail);
  const bookings = new Bookings({ quotes, calendar: new Calendar(), cards, outbox });
  const office = new Office({ bookings, outbox });
  return {
    cards,
    mail,
    quotes,
    bookings,
    office,
    /** Quotes and books a talk on the same day, with any part of the request changed. */
    booked(changes = {}, today = TODAY) {
      return bookings.book(quotes.give({ ...TALK, ...changes }, today).number, 'visa', today);
    },
  };
}
