// Money is integer cents everywhere; this is the one place it becomes text.

export function formatEUR(cents) {
  if (!Number.isInteger(cents)) {
    throw new RangeError(`amount must be an integer of cents, got ${cents}`);
  }
  const sign = cents < 0 ? "-" : "";
  const abs = Math.abs(cents);
  return `${sign}EUR ${Math.floor(abs / 100)}.${String(abs % 100).padStart(2, "0")}`;
}
