import { DeskError } from "./errors.js";

const NOUNS = { members: "member", firings: "firing", bookings: "booking" };

export function find(data, collection, id) {
  const record = data[collection].find((entry) => entry.id === id);
  if (!record) throw new DeskError(`no ${NOUNS[collection]} ${id}`);
  return record;
}

/** Finds a firing or booking that has to be in `status` for what comes next. */
export function findIn(status, data, collection, id) {
  const record = find(data, collection, id);
  if (record.status !== status) {
    throw new DeskError(`${NOUNS[collection]} ${id} is ${record.status}`);
  }
  return record;
}
