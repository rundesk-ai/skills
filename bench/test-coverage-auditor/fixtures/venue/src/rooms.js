export const ROOMS = {
  hall: { name: 'Main Hall', seats: 180, dayCents: 6000, eveningCents: 9000 },
  studio: { name: 'Studio', seats: 40, dayCents: 3000, eveningCents: 4000 },
  gallery: { name: 'Gallery', seats: 60, dayCents: 4000, eveningCents: 7000 },
};

/** Extras cost a fixed sum, or a sum for each guest. */
export const EXTRAS = {
  sound: { name: 'Sound system', cents: 8000 },
  piano: { name: 'Piano', cents: 5000 },
  coffee: { name: 'Coffee and tea', centsPerGuest: 250 },
};
