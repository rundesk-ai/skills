const CLEANING_HOURS = 1;

/** Which hours of each room are taken. */
export class Calendar {
  #hires = [];

  isFree({ room, date, from, to }) {
    return !this.#hires.some(
      (hire) => hire.room === room && hire.date === date
        && from < hire.to + CLEANING_HOURS && hire.from < to + CLEANING_HOURS,
    );
  }

  take(number, { room, date, from, to }) {
    this.#hires.push({ number, room, date, from, to });
  }

  release(number) {
    this.#hires = this.#hires.filter((hire) => hire.number !== number);
  }
}
