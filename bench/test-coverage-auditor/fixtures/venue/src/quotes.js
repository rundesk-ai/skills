import { addDays, daysBetween } from './dates.js';
import { NotPossible } from './errors.js';
import { price } from './pricing.js';
import { ROOMS } from './rooms.js';

const OPENS = 8;
const CLOSES = 23;
const SHORTEST_HOURS = 2;
const QUOTE_DAYS = 14;

/** Prices given to people who have not booked yet. */
export class Quotes {
  #quotes = new Map();

  /** Prices a request from the form. It says nothing about whether the room is still free. */
  give(request, today) {
    const { room, date, from, to, guests } = request;
    const hirer = request.hirer.trim();
    const email = cleanEmail(request.email);
    if (!hirer) throw new NotPossible('Please give your name.');
    if (!email.includes('@')) throw new NotPossible('Please give an email address.');
    if (daysBetween(today, date) < 1) throw new NotPossible('Please choose a date after today.');
    if (from < OPENS || to > CLOSES) {
      throw new NotPossible(`We are open from ${OPENS}:00 to ${CLOSES}:00.`);
    }
    if (to - from < SHORTEST_HOURS) {
      throw new NotPossible(`The shortest hire is ${SHORTEST_HOURS} hours.`);
    }
    if (guests < 1 || guests > ROOMS[room].seats) {
      throw new NotPossible(`The ${ROOMS[room].name} takes 1 to ${ROOMS[room].seats} guests.`);
    }
    const quote = {
      ...request,
      ...price(request),
      hirer,
      email,
      number: this.#quotes.size + 1,
      goodUntil: addDays(today, QUOTE_DAYS),
    };
    this.#quotes.set(quote.number, quote);
    return quote;
  }

  /** A quote that can still be booked at its price. */
  stillGood(number, today) {
    const quote = this.#quotes.get(number);
    if (!quote) throw new NotPossible('We have no quote with that number.');
    if (daysBetween(today, quote.goodUntil) < 0 || daysBetween(today, quote.date) < 1) {
      throw new NotPossible('This quote has run out. Please ask for a new one.');
    }
    return quote;
  }
}

export function cleanEmail(typed) {
  return typed.trim().toLowerCase();
}
