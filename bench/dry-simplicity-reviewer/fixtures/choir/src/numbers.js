import { RequestError } from "./errors.js";

/** `percent` percent of `cents`, rounded half up. */
export function percentOf(cents, percent) {
  return Math.floor((cents * percent + 50) / 100);
}

/** Whether `part` is at least `percent` percent of `whole`, worked out in whole numbers. */
export function reaches(part, whole, percent) {
  return part * 100 >= whole * percent;
}

export function formatEuros(cents) {
  const sign = cents < 0 ? "-" : "";
  const digits = String(Math.abs(cents)).padStart(3, "0");
  return `${sign}€${digits.slice(0, -2)}.${digits.slice(-2)}`;
}

/** Reads an amount as the treasurer types it: 60, 60.5 or 60.50. */
export function parseEuros(text) {
  const match = /^(\d+)(?:\.(\d{1,2}))?$/.exec(text);
  if (!match) throw new RequestError(`"${text}" is not an amount like 60.50`);
  const [, euros, cents = ""] = match;
  return Number(euros) * 100 + Number(cents.padEnd(2, "0"));
}
