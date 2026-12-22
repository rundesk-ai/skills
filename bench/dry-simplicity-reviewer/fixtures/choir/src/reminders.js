import { readFileSync } from "node:fs";
import { openDues } from "./dues.js";
import { membersOn } from "./members.js";
import { formatEuros } from "./numbers.js";
import { rehearsalsFor } from "./rehearsals.js";
import { fill } from "./templates.js";

const settings = JSON.parse(readFileSync(new URL("../data/reminders.json", import.meta.url), "utf8"));

/** Each check returns the words its text needs, or null when the member needs no reminder. */
const checks = {
  duesOpen(data, member) {
    const cents = openDues(data, member);
    return cents > 0 ? { open: formatEuros(cents) } : null;
  },

  missedTwo(data, member, today) {
    const lastTwo = rehearsalsFor(data, member, today).slice(-2);
    const missed = lastTwo.filter((rehearsal) => !rehearsal.present.includes(member.id));
    return missed.length === 2 ? { days: missed.map((rehearsal) => rehearsal.day).join(" and ") } : null;
  },
};

export function reminders(data, today) {
  return membersOn(data, today).flatMap((member) =>
    settings.flatMap(({ check, text }) => {
      const words = checks[check](data, member, today);
      return words ? [`${member.email}: ${fill(text, { name: member.name, ...words })}`] : [];
    }),
  );
}
