import { addCredits, firingCost, spendCredits } from "./credits.js";
import { addDays } from "./dates.js";
import { DeskError } from "./errors.js";
import { freeShelves, shelvesOf } from "./firings.js";
import { findGlaze } from "./glazes.js";
import { find, findIn } from "./records.js";

const BOOK_AHEAD_DAYS = 14;

function release(data, booking, firing, status, today) {
  booking.status = status;
  addCredits(data, {
    memberId: booking.memberId,
    amount: firingCost(firing.program, booking.shelves),
    reason: "returned",
    day: today,
  });
}

/** Takes the latest bookings out of a full firing until `shelves` are free. */
function makeRoom(data, firing, shelves, today) {
  const latestFirst = shelvesOf(data, firing.id).reverse();
  for (const booking of latestFirst) {
    if (freeShelves(data, firing) >= shelves) return;
    release(data, booking, firing, "displaced", today);
  }
}

/** Books kiln shelves for a member and takes the credits for them. */
export function bookShelves(
  data,
  { memberId, firingId, shelves, glaze = null, today },
  { displace = false } = {},
) {
  find(data, "members", memberId);
  const firing = findIn("planned", data, "firings", firingId);
  if (firing.day < today || firing.day > addDays(today, BOOK_AHEAD_DAYS)) {
    throw new DeskError(`shelves can be booked up to ${BOOK_AHEAD_DAYS} days ahead`);
  }
  if (glaze && findGlaze(glaze).program !== firing.program) {
    throw new DeskError(`${glaze} does not melt in a ${firing.program} firing`);
  }
  if (displace) makeRoom(data, firing, shelves, today);
  if (freeShelves(data, firing) < shelves) {
    throw new DeskError(`${freeShelves(data, firing)} shelves left in firing ${firingId}`);
  }
  spendCredits(data, {
    memberId,
    amount: firingCost(firing.program, shelves),
    reason: "firing",
    day: today,
  });
  const booking = { id: data.bookings.length + 1, firingId, memberId, shelves, glaze, status: "booked" };
  data.bookings.push(booking);
  return booking;
}

export function cancelBooking(data, id, today) {
  const booking = findIn("booked", data, "bookings", id);
  const firing = findIn("planned", data, "firings", booking.firingId);
  release(data, booking, firing, "cancelled", today);
}

export function collect(data, id) {
  findIn("fired", data, "bookings", id).status = "collected";
}
