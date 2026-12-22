import { balance } from "./credits.js";
import { freeShelves } from "./firings.js";
import { KILNS } from "./kilns.js";
import { find } from "./records.js";

const FIRING_TEXT = {
  firing: "in the fire",
  cooling: "cooling, do not open",
  done: "unloaded",
  "called off": "called off",
};

const BOOKING_TEXT = {
  booked: "booked",
  fired: "ready to collect",
  collected: "collected",
  cancelled: "cancelled",
  displaced: "moved out for another booking",
};

function firingText(data, firing) {
  if (firing.status === "planned") return `${freeShelves(data, firing)} shelves free`;
  return FIRING_TEXT[firing.status];
}

/** The firings from `today` on, and any still in a kiln, as shown on the screen by the kilns. */
export function board(data, today) {
  return data.firings
    .filter((firing) => firing.day >= today || firing.status === "firing" || firing.status === "cooling")
    .sort((a, b) => a.day.localeCompare(b.day) || a.id - b.id)
    .map((f) => `${f.day}  ${KILNS[f.kiln].name}  ${f.program}  ${firingText(data, f)}`)
    .join("\n");
}

/** One member's credits and bookings, for the desk. */
export function memberCard(data, memberId) {
  const member = find(data, "members", memberId);
  const lines = data.bookings
    .filter((booking) => booking.memberId === memberId)
    .map((booking) => {
      const { day, program } = find(data, "firings", booking.firingId);
      return `#${booking.id}  ${day}  ${program}  ${BOOKING_TEXT[booking.status]}`;
    });
  return [`${member.name}: ${balance(data, memberId)} credits`, ...lines].join("\n");
}
