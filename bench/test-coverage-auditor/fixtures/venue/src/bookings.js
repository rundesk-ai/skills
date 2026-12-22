import { addDays, daysBetween } from './dates.js';
import { NotPossible } from './errors.js';
import { cancellation, confirmation } from './letters.js';
import { cleanEmail } from './quotes.js';

const DEPOSIT_PERCENT = 25;
const BALANCE_DAYS = 14;
const FULL_REFUND_DAYS = 30;

/** Bookings from the deposit to the event, or to being canceled. */
export class Bookings {
  #bookings = new Map();
  #calendar;
  #cards;
  #outbox;
  #quotes;

  constructor({ quotes, calendar, cards, outbox }) {
    this.#quotes = quotes;
    this.#calendar = calendar;
    this.#cards = cards;
    this.#outbox = outbox;
  }

  /** Turns a quote into a booking by taking the first payment. It keeps the quote's number. */
  book(quoteNumber, card, today) {
    const quote = this.#quotes.stillGood(quoteNumber, today);
    if (this.#bookings.has(quoteNumber)) throw new NotPossible('This quote is already booked.');
    if (!this.#calendar.isFree(quote)) throw new NotPossible('The room is taken at that time.');

    const late = daysBetween(today, quote.date) < BALANCE_DAYS;
    const depositCents = late
      ? quote.totalCents
      : Math.round((quote.totalCents * DEPOSIT_PERCENT) / 100);
    this.#cards.charge(card, depositCents);

    const booking = {
      ...quote,
      payments: [{ card, cents: depositCents }],
      paidCents: depositCents,
      refundedCents: 0,
      balanceDue: addDays(quote.date, -BALANCE_DAYS),
      reminded: false,
      canceled: false,
    };
    this.#bookings.set(booking.number, booking);
    this.#calendar.take(booking.number, booking);
    this.#outbox.write(booking.email, confirmation(booking));
    return booking;
  }

  payBalance(number, email, card) {
    const booking = this.#own(number, email);
    const left = booking.totalCents - booking.paidCents;
    if (left === 0) throw new NotPossible('This booking is already paid.');
    this.#cards.charge(card, left);
    booking.payments.push({ card, cents: left });
    booking.paidCents = booking.totalCents;
    return booking;
  }

  /** Frees the room and pays back what the notice given allows, to the cards it came from. */
  cancel(number, email, today) {
    const booking = this.#own(number, email);
    booking.canceled = true;
    this.#calendar.release(number);
    for (const { card, cents } of refundable(booking, daysBetween(today, booking.date))) {
      this.#cards.refund(card, cents);
      booking.refundedCents += cents;
    }
    this.#outbox.write(booking.email, cancellation(booking));
    return booking;
  }

  /** Bookings that still have something to pay, the earliest event first. */
  unpaid() {
    return [...this.#bookings.values()]
      .filter((booking) => !booking.canceled && booking.paidCents < booking.totalCents)
      .sort((a, b) => daysBetween(b.date, a.date));
  }

  #own(number, email) {
    const booking = this.#bookings.get(number);
    if (!booking || booking.email !== cleanEmail(email)) {
      throw new NotPossible('We have no booking with that number and email.');
    }
    if (booking.canceled) throw new NotPossible('This booking has been canceled.');
    return booking;
  }
}

/** The payments that go back to the hirer. The first one is always the deposit. */
function refundable({ payments }, daysLeft) {
  if (daysLeft >= FULL_REFUND_DAYS) return payments;
  if (daysLeft >= BALANCE_DAYS) return payments.slice(1);
  return [];
}
