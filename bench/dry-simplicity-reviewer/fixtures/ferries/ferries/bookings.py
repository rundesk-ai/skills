from datetime import datetime, timedelta
from typing import Optional

from . import deck, fares
from .models import Booking, DeskError, Line, Passenger, Sailing, Vehicle
from .money import percent_of

ESCORT_UNDER = 16

REFUND_NOTICE = timedelta(hours=24)
REFUND_PERCENT = 90


def require_room(
    line: Line, sailing: Sailing, passengers: list[Passenger], vehicle: Optional[Vehicle]
) -> None:
    held = line.bookings_on(sailing)
    if sum(len(b.passengers) for b in held) + len(passengers) > sailing.seats:
        raise DeskError(f"not enough seats left on the {sailing.departs:%H:%M}")
    if vehicle:
        vehicles = [b.vehicle for b in held if b.vehicle] + [vehicle]
        if deck.deck_space(vehicles) > sailing.deck_cm:
            raise DeskError(f"the car deck of the {sailing.departs:%H:%M} is full")


def book(
    line: Line,
    sailing: Sailing,
    name: str,
    email: str,
    passengers: list[Passenger],
    vehicle: Optional[Vehicle],
    now: datetime,
) -> Booking:
    day = sailing.departs.date()
    if sailing.status == "cancelled" or now >= sailing.departs:
        raise DeskError("this sailing can no longer be booked")
    if not any(passenger.age_on(day) >= ESCORT_UNDER for passenger in passengers):
        raise DeskError(f"someone of {ESCORT_UNDER} or older has to travel along")
    require_room(line, sailing, passengers, vehicle)
    booking = Booking(
        id=max(line.bookings, default=5000) + 1,
        sailing_id=sailing.id,
        name=name,
        email=email,
        passengers=passengers,
        vehicle=vehicle,
        paid=fares.ticket_price(passengers, vehicle, day),
    )
    line.bookings[booking.id] = booking
    return booking


def cancel(line: Line, booking: Booking, now: datetime) -> None:
    """Cancels at the customer's request and records what is paid back."""
    if booking.status != "booked":
        raise DeskError(f"booking {booking.id} is {booking.status}")
    if line.sailings[booking.sailing_id].departs - now >= REFUND_NOTICE:
        booking.refunded = percent_of(booking.paid, REFUND_PERCENT)
    booking.status = "cancelled"
