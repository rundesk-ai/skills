import { nightsOf } from "./dates.js";
import { NotPossible } from "./errors.js";
import { misfit } from "./pitches.js";
import { HIGH_SEASON_MIN_NIGHTS, seasonOf } from "./seasons.js";

/** Throws NotPossible when the campsite does not sell these nights to anyone. */
export function checkDates({ arrive, depart, today }) {
  if (arrive < today) throw new NotPossible("Please choose an arrival date from today on.");
  const seasons = nightsOf(arrive, depart).map(seasonOf);
  if (seasons.length === 0) throw new NotPossible("Please stay at least one night.");
  if (seasons.includes("closed")) {
    throw new NotPossible("We are open from 1 April to 31 October.");
  }
  if (seasons.includes("high") && seasons.length < HIGH_SEASON_MIN_NIGHTS) {
    throw new NotPossible(`Stays in high season are at least ${HIGH_SEASON_MIN_NIGHTS} nights.`);
  }
}

/** Whether no other booking holds the pitch on any of these nights. */
export function isFree(bookings, pitchId, { arrive, depart }, ownRef = null) {
  return !bookings.some(
    (booking) =>
      booking.status === "booked" &&
      booking.pitchId === pitchId &&
      booking.ref !== ownRef &&
      booking.arrive < depart &&
      arrive < booking.depart,
  );
}

/** The pitches a party can book for these dates, in site order. */
export function openPitches(pitches, bookings, dates, party) {
  return pitches.filter(
    (pitch) => misfit(pitch, party) === null && isFree(bookings, pitch.id, dates),
  );
}
