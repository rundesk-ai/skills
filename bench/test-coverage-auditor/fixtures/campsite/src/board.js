import { addDays } from "./dates.js";

/** What reception prints each morning: who arrives, who leaves and how full the site is. */
export function morningBoard(site, pitches, day) {
  const booked = site.bookings().filter((booking) => booking.status === "booked");
  const staying = booked.filter((booking) => booking.arrive <= day && day < booking.depart);
  return {
    day,
    arriving: byPitch(booked.filter((booking) => booking.arrive === day)),
    leaving: byPitch(booked.filter((booking) => booking.depart === day)),
    free: pitches.length - staying.length,
  };
}

/** The pitches that need cleaning before the next guest: someone leaves and someone arrives. */
export function turnarounds({ arriving, leaving }) {
  const leavingIds = new Set(leaving.map((entry) => entry.pitchId));
  return arriving.map((entry) => entry.pitchId).filter((id) => leavingIds.has(id));
}

/** The board for each of the next seven days, for the wall in the office. */
export function weekAhead(site, pitches, firstDay) {
  return Array.from({ length: 7 }, (_, offset) =>
    morningBoard(site, pitches, addDays(firstDay, offset)),
  );
}

function byPitch(bookings) {
  return bookings
    .map(({ ref, guest, pitchId, party }) => ({ ref, guest, pitchId, dogs: party.dogs }))
    .sort((a, b) => a.pitchId.localeCompare(b.pitchId));
}
