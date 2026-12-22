import { nightsOf } from "./dates.js";
import { seasonOf } from "./seasons.js";

const NIGHTLY_CENTS = {
  tent: { low: 1800, mid: 2400, high: 3200 },
  van: { low: 2400, mid: 3100, high: 4200 },
  cabin: { low: 6500, mid: 8000, high: 11000 },
};

const ADULTS_INCLUDED = 2;
const EXTRA_ADULT_CENTS = 700;
const DOG_CENTS = 300;
const ELECTRICITY_CENTS = 450;

const LONG_STAY_NIGHTS = 7;
const LONG_STAY_PERCENT = 10;

/** Prices a stay as receipt lines and their total. A cabin's electricity is in its rate. */
export function priceStay({ pitch, arrive, depart, party }) {
  const nights = nightsOf(arrive, depart);
  const rates = NIGHTLY_CENTS[pitch.kind];
  const pitchCents = nights.reduce((sum, night) => sum + rates[seasonOf(night)], 0);
  const longStay = nights.length >= LONG_STAY_NIGHTS;
  const discount = longStay ? Math.round((pitchCents * LONG_STAY_PERCENT) / 100) : 0;
  const extraAdults = Math.max(0, party.adults - ADULTS_INCLUDED);
  const paysForPower = party.electricity && pitch.kind === "van";

  const lines = [
    { label: `Pitch ${pitch.id}, ${countOf(nights.length, "night")}`, cents: pitchCents },
    { label: "Long stay", cents: -discount },
    { label: "Extra adults", cents: extraAdults * EXTRA_ADULT_CENTS * nights.length },
    { label: "Dogs", cents: party.dogs * DOG_CENTS * nights.length },
    { label: "Electricity", cents: paysForPower ? ELECTRICITY_CENTS * nights.length : 0 },
  ].filter((line) => line.cents !== 0);

  return { lines, total: lines.reduce((sum, line) => sum + line.cents, 0) };
}

function countOf(count, noun) {
  return `${count} ${noun}${count === 1 ? "" : "s"}`;
}
