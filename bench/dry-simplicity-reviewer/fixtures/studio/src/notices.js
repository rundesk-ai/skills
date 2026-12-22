import { readFileSync } from "node:fs";
import { KILNS } from "./kilns.js";
import { find } from "./records.js";

const settings = JSON.parse(readFileSync(new URL("../data/notices.json", import.meta.url), "utf8"));

const handlers = {
  mailPotters(data, text, { bookings }) {
    const potters = new Set(bookings.map((booking) => booking.memberId));
    return [...potters].map((id) => `mail ${find(data, "members", id).email}: ${text}`);
  },

  noteForDesk(_data, text) {
    return [`desk: ${text}`];
  },
};

/** The notices that `data/notices.json` lists for an event, one line each. */
export function noticesFor(data, event, context) {
  const { firing, collectBy } = context;
  const words = { ...firing, kiln: KILNS[firing.kiln].name, collectBy };
  return settings[event].flatMap(({ handler, text }) =>
    handlers[handler](data, text.replace(/{(\w+)}/g, (_, key) => words[key]), context),
  );
}
