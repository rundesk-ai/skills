// Money is integer cents everywhere; this is the one place it becomes text.

export function formatAmount(cents) {
  if (!Number.isInteger(cents) || cents < 0) {
    throw new RangeError(`amount must be a non-negative integer of cents, got ${cents}`);
  }
  const euros = Math.floor(cents / 100);
  const rest = String(cents % 100).padStart(2, "0");
  return `${euros},${rest}`;
}
