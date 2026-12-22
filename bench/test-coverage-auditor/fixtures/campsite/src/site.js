import { checkDates, isFree, openPitches } from "./availability.js";
import { daysBetween } from "./dates.js";
import { NotPossible } from "./errors.js";
import { misfit, PITCHES } from "./pitches.js";
import { priceStay } from "./prices.js";

const FULL_REFUND_DAYS = 14;
const HALF_REFUND_DAYS = 7;

export class Site {
  #pitches;
  #bookings = new Map();
  #nextRef = 1001;

  constructor(pitches = PITCHES) {
    this.#pitches = pitches;
  }

  booking(ref) {
    const booking = this.#bookings.get(ref);
    if (!booking) throw new NotPossible(`We have no booking ${ref}.`);
    return booking;
  }

  /** The pitches this party can have, each with the total for the stay. */
  search({ arrive, depart, party }, today) {
    checkDates({ arrive, depart, today });
    return openPitches(this.#pitches, this.bookings(), { arrive, depart }, party).map((pitch) => ({
      pitchId: pitch.id,
      area: pitch.area,
      total: priceStay({ pitch, arrive, depart, party }).total,
    }));
  }

  /** Books a pitch. The caller has taken payment for the total when this returns. */
  book({ guest, pitchId, arrive, depart, party }, today) {
    const { lines, total } = this.#quote({ pitchId, arrive, depart, party }, today);
    const booking = {
      ref: this.#nextRef++,
      guest,
      pitchId,
      arrive,
      depart,
      party,
      lines,
      total,
      status: "booked",
    };
    this.#bookings.set(booking.ref, booking);
    return booking;
  }

  /**
   * Moves a booking to other dates, another pitch, or both.
   * Returns the booking with what the guest now has to pay, or is refunded.
   */
  change(ref, { pitchId, arrive, depart }, today) {
    const booking = this.#openBooking(ref, today);
    const stay = {
      pitchId: pitchId ?? booking.pitchId,
      arrive: arrive ?? booking.arrive,
      depart: depart ?? booking.depart,
      party: booking.party,
    };
    const { lines, total } = this.#quote(stay, today, ref);
    const difference = total - booking.total;
    Object.assign(booking, stay, { lines, total });
    return {
      booking,
      toPay: Math.max(0, difference),
      toRefund: Math.max(0, -difference),
    };
  }

  /** Cancels a booking, frees its nights and returns the refund in cents. */
  cancel(ref, today) {
    const booking = this.#openBooking(ref, today);
    booking.status = "canceled";
    return refundFor(booking.total, daysBetween(today, booking.arrive));
  }

  /** Every booking ever made, canceled ones included, in the order they were made. */
  bookings() {
    return [...this.#bookings.values()];
  }

  /** A booking the guest can still change or cancel. */
  #openBooking(ref, today) {
    const booking = this.booking(ref);
    if (booking.status !== "booked") throw new NotPossible("This booking has been canceled.");
    if (today >= booking.arrive) {
      throw new NotPossible("Bookings can be changed until the day before arrival.");
    }
    return booking;
  }

  /** Checks that a stay can be had and prices it. `ownRef` is the booking being changed, if any. */
  #quote({ pitchId, arrive, depart, party }, today, ownRef = null) {
    checkDates({ arrive, depart, today });
    const pitch = this.#pitches.find((candidate) => candidate.id === pitchId);
    const reason = misfit(pitch, party);
    if (reason) throw new NotPossible(reason);
    if (!isFree(this.bookings(), pitchId, { arrive, depart }, ownRef)) {
      throw new NotPossible(`Pitch ${pitchId} is taken on those nights.`);
    }
    return priceStay({ pitch, arrive, depart, party });
  }
}

function refundFor(cents, daysBefore) {
  if (daysBefore >= FULL_REFUND_DAYS) return cents;
  if (daysBefore >= HALF_REFUND_DAYS) return Math.round(cents / 2);
  return 0;
}
