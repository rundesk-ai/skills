import { addCredits } from "./credits.js";
import { addDays } from "./dates.js";
import { DeskError } from "./errors.js";
import { KILNS } from "./kilns.js";
import { findIn } from "./records.js";

const KEPT_DAYS = 14;

/** The bookings that still count for a firing, in the order they were made. */
export function shelvesOf(data, firingId) {
  return data.bookings.filter((b) => b.firingId === firingId && b.status === "booked");
}

export function freeShelves(data, firing) {
  const taken = shelvesOf(data, firing.id).reduce((sum, b) => sum + b.shelves, 0);
  return KILNS[firing.kiln].shelves - taken;
}

export function planFiring(data, { kiln, program, day }) {
  if (data.firings.some((f) => f.kiln === kiln && f.day === day && f.status !== "called off")) {
    throw new DeskError(`the ${KILNS[kiln].name} is taken on ${day}`);
  }
  const firing = { id: data.firings.length + 1, kiln, program, day, status: "planned" };
  data.firings.push(firing);
  return firing;
}

export function light(data, id) {
  const firing = findIn("planned", data, "firings", id);
  const hot = data.firings.some(
    (f) => f.kiln === firing.kiln && (f.status === "firing" || f.status === "cooling"),
  );
  if (hot) throw new DeskError(`the ${KILNS[firing.kiln].name} is still hot`);
  firing.status = "firing";
}

/** Empties the kiln and returns the notice context for the potters whose work was in it. */
export function unload(data, id, today) {
  const firing = findIn("firing", data, "firings", id);
  const bookings = shelvesOf(data, id);
  const collectBy = addDays(today, KEPT_DAYS);
  firing.status = "done";
  firing.unloaded = today;
  for (const booking of bookings) {
    booking.status = "fired";
    booking.collectBy = collectBy;
  }
  return { firing, bookings, collectBy };
}

/** Drops a planned firing and gives every potter in it their credits back. */
export function callOff(data, id, today) {
  const firing = findIn("planned", data, "firings", id);
  const bookings = shelvesOf(data, id);
  firing.status = "called off";
  for (const booking of bookings) {
    booking.status = "cancelled";
    addCredits(data, {
      memberId: booking.memberId,
      amount: booking.shelves * (firing.program === "bisque" ? 4 : 7),
      reason: "returned",
      day: today,
    });
  }
  return { firing, bookings };
}
