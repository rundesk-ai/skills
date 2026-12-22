"""What can be done about a weather alert. `data/alerts.json` picks from these by name."""

from datetime import timedelta

from .models import Line, Sailing
from .money import euros

HOLD = timedelta(minutes=15)


def hold(line: Line, sailing: Sailing) -> list[str]:
    sailing.departs += HOLD
    sailing.status = "delayed"
    return [f"harbor: {sailing.ship} leaves at {sailing.departs:%H:%M}"]


def release(line: Line, sailing: Sailing) -> list[str]:
    return [f"harbor: {sailing.ship} may leave at {sailing.departs:%H:%M}"]


def cancel_sailing(line: Line, sailing: Sailing) -> list[str]:
    """Calls the sailing off and pays everyone back in full."""
    sailing.status = "cancelled"
    messages = [f"harbor: {sailing.ship} stays in {sailing.origin}"]
    for booking in line.bookings_on(sailing):
        booking.refunded = booking.paid
        booking.status = "cancelled"
        messages.append(
            f"{booking.email}: your sailing to {sailing.destination} at {sailing.departs:%H:%M} "
            f"is cancelled, {euros(booking.refunded)} is on its way back"
        )
    return messages


def tell_passengers(line: Line, sailing: Sailing) -> list[str]:
    text = f"your sailing to {sailing.destination} now leaves at {sailing.departs:%H:%M}"
    return [f"{booking.email}: {text}" for booking in line.bookings_on(sailing)]
