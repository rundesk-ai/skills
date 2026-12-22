import { Board } from '../src/board.js';
import { openDb } from '../src/db.js';

export const HOUR = 60 * 60_000;
export const NOW = Date.UTC(2026, 2, 3, 15); // 9:00 AM in Chicago

/** A context with one 40-parcel driver on shift for each name. */
export function office(...names) {
  const db = openDb(':memory:');
  for (const name of names) {
    db.prepare('INSERT INTO drivers (name, capacity, on_shift) VALUES (?, 40, 1)').run(name);
  }
  return { db, board: Board.fromDb(db) };
}

export function request(changes = {}) {
  return {
    customer: 'Lakeside Dental', phone: '+13125550114', pickup: '12 Oak St', dropoff: '90 Elm St',
    parcels: 4, meters: 5200, windowStart: NOW + HOUR, windowEnd: NOW + 2 * HOUR, ...changes,
  };
}

export function carrier(...answers) {
  const texts = [];
  return {
    texts,
    async send(phone, body) {
      const answer = answers.shift() ?? { accepted: true };
      if (answer instanceof Error) throw answer;
      if (answer.accepted) texts.push(body);
      return answer;
    },
  };
}
