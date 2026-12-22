import { ROOMS } from './rooms.js';

export function money(cents) {
  return `$${(cents / 100).toFixed(2)}`;
}

function event({ room, date, from, to }) {
  return `the ${ROOMS[room].name} on ${date} from ${from}:00 to ${to}:00`;
}

export function confirmation(booking) {
  const left = booking.totalCents - booking.paidCents;
  const rest = left > 0 ? ` The other ${money(left)} is due by ${booking.balanceDue}.` : '';
  return `${booking.hirer}, you have booked ${event(booking)}. `
    + `We have received ${money(booking.paidCents)}.${rest}`;
}

export function reminder(booking) {
  const left = booking.totalCents - booking.paidCents;
  return `${booking.hirer}, ${money(left)} is due by ${booking.balanceDue} for ${event(booking)}.`;
}

export function cancellation(booking) {
  return `${booking.hirer}, we have canceled your booking of ${event(booking)}. `
    + `You get back ${money(booking.refundedCents)}.`;
}
