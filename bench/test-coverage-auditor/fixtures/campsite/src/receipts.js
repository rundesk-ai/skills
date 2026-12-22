/** The text of a booking's receipt, emailed after booking and after every change. */
export function receiptText(booking) {
  const width = Math.max(...booking.lines.map((line) => line.label.length), "Total".length) + 2;
  const row = (label, cents) => `${label.padEnd(width)}${euros(cents).padStart(10)}`;
  return [
    `Booking ${booking.ref} for ${booking.guest}`,
    `${booking.arrive} to ${booking.depart}`,
    "",
    ...booking.lines.map((line) => row(line.label, line.cents)),
    row("Total", booking.total),
  ].join("\n");
}

/** What the guest is told about money after a change. */
export function changeText({ booking, toPay, toRefund }) {
  if (toPay > 0) return `Booking ${booking.ref} is changed. You have ${euros(toPay)} to pay.`;
  if (toRefund > 0) return `Booking ${booking.ref} is changed. We will refund ${euros(toRefund)}.`;
  return `Booking ${booking.ref} is changed. There is nothing to pay.`;
}

function euros(cents) {
  return `${cents < 0 ? "-" : ""}€${(Math.abs(cents) / 100).toFixed(2)}`;
}
