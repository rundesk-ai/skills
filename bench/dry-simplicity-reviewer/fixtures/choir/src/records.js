import { RequestError } from "./errors.js";

const NOUNS = { members: "member", rehearsals: "rehearsal", concerts: "concert" };

export function find(data, collection, id) {
  const record = data[collection].find((entry) => entry.id === id);
  if (!record) throw new RequestError(`no ${NOUNS[collection]} ${id}`);
  return record;
}

/** Stores a new record under the next free id and returns it. */
export function add(data, collection, fields) {
  const record = { id: data[collection].length + 1, ...fields };
  data[collection].push(record);
  return record;
}
