import { addDays, mondayOf } from "./dates.js";
import { lowGlazes } from "./glazes.js";
import { FIRING_HOURS, KILNS } from "./kilns.js";

function kilowattHours(firing) {
  return KILNS[firing.kiln].kilowatts * FIRING_HOURS[firing.program];
}

function energyByKiln(firings) {
  const energy = {};
  for (const firing of firings) {
    energy[firing.kiln] = (energy[firing.kiln] ?? 0) + kilowattHours(firing);
  }
  return energy;
}

function creditTotal(entries, reason) {
  return entries
    .filter((entry) => entry.reason === reason)
    .reduce((sum, entry) => sum + entry.amount, 0);
}

/** The figures of the last full week before `today`, Monday to Sunday. */
export function weekFigures(data, today) {
  const from = addDays(mondayOf(today), -7);
  const to = addDays(from, 6);
  const inWeek = (day) => day >= from && day <= to;
  const fired = data.firings.filter((f) => f.status === "done" && inWeek(f.unloaded));
  const credits = data.credits.filter((entry) => inWeek(entry.day));
  const shelvesFired = data.bookings
    .filter((b) => b.status === "fired" || b.status === "collected")
    .filter((b) => fired.some((f) => f.id === b.firingId))
    .reduce((sum, b) => sum + b.shelves, 0);
  return {
    from,
    to,
    firings: fired.length,
    shelvesFired,
    shelvesOffered: fired.reduce((sum, f) => sum + KILNS[f.kiln].shelves, 0),
    energy: energyByKiln(fired),
    creditsBought: creditTotal(credits, "bought"),
    creditsUsed: -creditTotal(credits, "firing") - creditTotal(credits, "returned"),
    uncollected: data.bookings.filter((b) => b.status === "fired" && b.collectBy < today).length,
    low: lowGlazes(data),
  };
}

export function weeklyReport(data, today) {
  const week = weekFigures(data, today);
  return [
    `Week ${week.from} to ${week.to}`,
    `Firings unloaded: ${week.firings}, ${week.shelvesFired} of ${week.shelvesOffered} shelves used`,
    `Credits: ${week.creditsBought} bought, ${week.creditsUsed} used`,
    `Past the collection day: ${week.uncollected}`,
    `Glazes to order: ${week.low.join(", ") || "none"}`,
  ].join("\n");
}
