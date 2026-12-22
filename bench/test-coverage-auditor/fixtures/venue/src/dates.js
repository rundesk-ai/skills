const DAY_MS = 24 * 60 * 60 * 1000;

/** Whole days from one date to another; negative when the second one is earlier. */
export function daysBetween(from, to) {
  return (Date.parse(to) - Date.parse(from)) / DAY_MS;
}

export function addDays(date, days) {
  return new Date(Date.parse(date) + days * DAY_MS).toISOString().slice(0, 10);
}

export function isWeekend(date) {
  return [0, 6].includes(new Date(date).getUTCDay());
}
