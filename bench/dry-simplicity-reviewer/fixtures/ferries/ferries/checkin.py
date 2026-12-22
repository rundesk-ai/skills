from datetime import date, datetime, timedelta

from . import bookings, fares
from .models import Booking, DeskError, Line, Passenger
from .money import percent_of

VEHICLES_CLOSE = timedelta(minutes=30)
FOOT_CLOSES = timedelta(minutes=15)


def _require_open(line: Line, booking: Booking, now: datetime) -> None:
    sailing = line.sailings[booking.sailing_id]
    if booking.status != "booked":
        raise DeskError(f"booking {booking.id} is {booking.status}")
    if sailing.departs - now < (VEHICLES_CLOSE if booking.vehicle else FOOT_CLOSES):
        raise DeskError(f"check-in for the {sailing.departs:%H:%M} has closed")


def check_in(line: Line, booking: Booking, now: datetime) -> None:
    _require_open(line, booking, now)
    booking.status = "on board"


def _extra_fare(born: date, sails: date) -> int:
    years = sails.year - born.year
    if years < 2:
        return 0
    if years < 16:
        return percent_of(fares.ADULT_FARE, 50)
    return fares.ADULT_FARE


def add_passenger(line: Line, booking: Booking, passenger: Passenger, now: datetime) -> int:
    """Adds someone who turned up with a booked party and returns the cents to take at the desk."""
    _require_open(line, booking, now)
    sailing = line.sailings[booking.sailing_id]
    bookings.require_room(line, sailing, [passenger], None)
    day = sailing.departs.date()
    due = fares.with_surcharges(_extra_fare(passenger.born, day), day)
    booking.passengers.append(passenger)
    booking.paid += due
    return due
