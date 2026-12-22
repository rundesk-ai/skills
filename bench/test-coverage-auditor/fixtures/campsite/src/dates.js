const DAY_MS = 24 * 60 * 60 * 1000;

export function addDays(date, days) {
  return new Date(Date.parse(date) + days * DAY_MS).toISOString().slice(0, 10);
}

export function daysBetween(from, to) {
  return Math.round((Date.parse(to) - Date.parse(from)) / DAY_MS);
}

/** The nights of a stay; the departure day is not one of them. */
export function nightsOf(arrive, depart) {
  const nights = [];
  for (let night = arrive; night < depart; night = addDays(night, 1)) nights.push(night);
  return nights;
}
