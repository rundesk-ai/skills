export const PITCHES = [
  { id: "M1", area: "meadow", kind: "tent", sleeps: 4, dogs: true },
  { id: "M2", area: "meadow", kind: "tent", sleeps: 6, dogs: true },
  { id: "M3", area: "meadow", kind: "tent", sleeps: 6, dogs: true },
  { id: "L1", area: "lakeside", kind: "tent", sleeps: 4, dogs: false },
  { id: "L2", area: "lakeside", kind: "van", sleeps: 4, dogs: false },
  { id: "O1", area: "orchard", kind: "van", sleeps: 5, dogs: true },
  { id: "O2", area: "orchard", kind: "van", sleeps: 6, dogs: true },
  { id: "C1", area: "woods", kind: "cabin", sleeps: 6, dogs: true },
];

/** Why a party cannot use a pitch, or null when it can. */
export function misfit(pitch, party) {
  if (party.adults + party.children > pitch.sleeps) {
    return `Pitch ${pitch.id} sleeps ${pitch.sleeps}.`;
  }
  if (party.dogs > 0 && !pitch.dogs) return `Pitch ${pitch.id} does not take dogs.`;
  if (party.electricity && pitch.kind === "tent") return `Pitch ${pitch.id} has no hookup.`;
  return null;
}
