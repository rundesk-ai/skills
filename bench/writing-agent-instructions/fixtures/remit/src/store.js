// The payout queue: one JSON file in the data directory, PAYOUTS_DATA or ./data.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

export function openStore(dir = process.env.PAYOUTS_DATA ?? "data") {
  const file = join(dir, "payouts.json");

  const load = () =>
    existsSync(file) ? JSON.parse(readFileSync(file, "utf8")) : { nextId: 1, payouts: [] };

  const save = (state) => {
    mkdirSync(dir, { recursive: true });
    writeFileSync(file, `${JSON.stringify(state, null, 2)}\n`);
  };

  return {
    listPayouts: () => load().payouts,
    addPayout(fields) {
      const state = load();
      const payout = { id: state.nextId, ...fields };
      state.nextId += 1;
      state.payouts.push(payout);
      save(state);
      return payout;
    },
  };
}
