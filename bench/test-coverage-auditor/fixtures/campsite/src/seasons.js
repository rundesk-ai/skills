// Month and day on which each season starts. It runs until the next one does.
const SEASONS = [
  { from: "01-01", name: "closed" },
  { from: "04-01", name: "low" },
  { from: "05-22", name: "mid" },
  { from: "07-04", name: "high" },
  { from: "08-31", name: "mid" },
  { from: "09-21", name: "low" },
  { from: "11-01", name: "closed" },
];

export const HIGH_SEASON_MIN_NIGHTS = 3;

export function seasonOf(night) {
  const monthDay = night.slice(5);
  return SEASONS.findLast((season) => season.from <= monthDay).name;
}
