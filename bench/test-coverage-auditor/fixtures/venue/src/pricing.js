import { isWeekend } from './dates.js';
import { EXTRAS, ROOMS } from './rooms.js';

const EVENING_FROM = 18;
const WEEKEND_PERCENT = 25;
const CHARITY_PERCENT = 20;

function percentOf(cents, percent) {
  return Math.round((cents * percent) / 100);
}

/**
 * The lines of a quote and their total. Weekends add to the room's price and charities pay less for
 * it, one after the other; extras cost everyone the same.
 */
export function price({ room, date, from, to, guests, extras, charity }) {
  const { name, dayCents, eveningCents } = ROOMS[room];
  const eveningHours = Math.max(0, to - Math.max(from, EVENING_FROM));
  const dayHours = to - from - eveningHours;
  const hire = dayHours * dayCents + eveningHours * eveningCents;
  const lines = [{ text: `${name}, ${from}:00 to ${to}:00`, cents: hire }];

  let roomCents = hire;
  if (isWeekend(date)) {
    const weekend = percentOf(hire, WEEKEND_PERCENT);
    lines.push({ text: 'Weekend', cents: weekend });
    roomCents += weekend;
  }
  if (charity) {
    lines.push({ text: 'Charity discount', cents: -percentOf(roomCents, CHARITY_PERCENT) });
  }
  for (const extra of extras) {
    const { name: text, cents, centsPerGuest } = EXTRAS[extra];
    lines.push({ text, cents: cents ?? centsPerGuest * guests });
  }
  return { lines, totalCents: lines.reduce((sum, line) => sum + line.cents, 0) };
}
