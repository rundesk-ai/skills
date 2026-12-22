import { daysBetween } from './dates.js';
import { reminder } from './letters.js';

const REMIND_DAYS = 7;

/** The work of each morning: letters that are waiting, reminders, and hirers to phone. */
export class Office {
  #bookings;
  #outbox;

  constructor({ bookings, outbox }) {
    this.#bookings = bookings;
    this.#outbox = outbox;
  }

  /** Mails each hirer once, a week before the balance is due. Returns the late ones to phone. */
  morning(today) {
    this.#outbox.flush();
    const late = [];
    for (const booking of this.#bookings.unpaid()) {
      const daysLeft = daysBetween(today, booking.balanceDue);
      if (daysLeft < 0) {
        late.push(booking);
      } else if (daysLeft <= REMIND_DAYS && !booking.reminded) {
        this.#outbox.write(booking.email, reminder(booking));
        booking.reminded = true;
      }
    }
    return late;
  }
}
