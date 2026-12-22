/** The price of each section of each show, read once and kept in step by `set`. */
export class Prices {
  #db;
  #byShow = new Map();

  constructor(db) {
    this.#db = db;
  }

  /** A show's prices, as a Map from section to cents. */
  of(showId) {
    let prices = this.#byShow.get(showId);
    if (!prices) {
      const rows = this.#db.prepare("SELECT section, cents FROM prices WHERE show_id = ?").all(showId);
      prices = new Map(rows.map((row) => [row.section, row.cents]));
      this.#byShow.set(showId, prices);
    }
    return prices;
  }

  /** Changes a section's price for seats chosen from now on. */
  set(showId, section, cents) {
    this.#db
      .prepare("UPDATE prices SET cents = ? WHERE show_id = ? AND section = ?")
      .run(cents, showId, section);
    this.#byShow.delete(showId);
  }
}
