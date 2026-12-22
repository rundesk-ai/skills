const BASE_CENTS = 650;
const PER_KM_CENTS = 90;
const PER_EXTRA_PARCEL_CENTS = 120;

/** The price of a job in cents; every started kilometer counts. */
export function quote({ meters, parcels }) {
  const km = Math.ceil(meters / 1000);
  return BASE_CENTS + km * PER_KM_CENTS + (parcels - 1) * PER_EXTRA_PARCEL_CENTS;
}
