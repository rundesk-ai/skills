import { readFileSync } from "node:fs";
import { findGlaze } from "./glazes.js";
import { KILNS } from "./kilns.js";
import { find } from "./records.js";

const template = readFileSync(new URL("../templates/shelf-label.html", import.meta.url), "utf8");

const NO_GLAZE = { name: "no glaze", foodSafe: "no" };

const escapeHtml = (text) =>
  String(text).replace(/[&<>"]/g, (char) => `&#${char.charCodeAt(0)};`);

export function shelfLabel(data, bookingId) {
  const booking = find(data, "bookings", bookingId);
  const firing = find(data, "firings", booking.firingId);
  const { name: glaze, ...facts } = booking.glaze ? findGlaze(booking.glaze) : NO_GLAZE;
  const values = {
    ...facts,
    glaze,
    potter: find(data, "members", booking.memberId).name,
    kiln: KILNS[firing.kiln].name,
    day: firing.day,
    shelves: booking.shelves,
  };
  return template.replace(/{{(\w+)}}/g, (_, key) => escapeHtml(values[key]));
}
