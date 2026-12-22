/**
 * The parcels each driver on shift has in the van or is due to collect. The assigner reads it for
 * every job and driver, so it is held in memory and read from the database once, at start.
 */
export class Board {
  #loads = new Map();

  static fromDb(db) {
    const board = new Board();
    const rows = db.prepare(`
      SELECT d.id, COALESCE(SUM(j.parcels), 0) AS parcels FROM drivers d
      LEFT JOIN jobs j ON j.driver_id = d.id AND j.status IN ('assigned', 'collected')
      WHERE d.on_shift = 1 GROUP BY d.id`).all();
    for (const row of rows) board.#loads.set(row.id, row.parcels);
    return board;
  }

  open(driverId) {
    this.#loads.set(driverId, 0);
  }

  close(driverId) {
    this.#loads.delete(driverId);
  }

  load(driverId) {
    return this.#loads.get(driverId) ?? 0;
  }

  add(driverId, parcels) {
    this.#loads.set(driverId, this.load(driverId) + parcels);
  }

  remove(driverId, parcels) {
    this.#loads.set(driverId, this.load(driverId) - parcels);
  }
}
