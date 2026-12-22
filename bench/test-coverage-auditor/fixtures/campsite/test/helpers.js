export const TODAY = "2026-03-10";

export function partyOf(changes = {}) {
  return { adults: 2, children: 0, dogs: 0, electricity: false, ...changes };
}

/** A two-night stay in low season on a meadow pitch, unless told otherwise. */
export function stay(changes = {}) {
  return {
    guest: "Ines Duarte",
    pitchId: "M1",
    arrive: "2026-05-08",
    depart: "2026-05-10",
    party: partyOf(),
    ...changes,
  };
}
