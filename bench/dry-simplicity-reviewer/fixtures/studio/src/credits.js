import { DeskError } from "./errors.js";

const PER_SHELF = { bisque: 4, midfire: 5, stoneware: 7 };

export const PROGRAMS = Object.keys(PER_SHELF);

export function firingCost(program, shelves) {
  return PER_SHELF[program] * shelves;
}

export function balance(data, memberId) {
  return data.credits
    .filter((entry) => entry.memberId === memberId)
    .reduce((sum, entry) => sum + entry.amount, 0);
}

export function addCredits(data, { memberId, amount, reason, day }) {
  data.credits.push({ memberId, amount, reason, day });
}

export function spendCredits(data, { memberId, amount, reason, day }) {
  const left = balance(data, memberId);
  if (left < amount) {
    throw new DeskError(`${amount} credits needed, ${left} left`);
  }
  data.credits.push({ memberId, amount: -amount, reason, day });
}
