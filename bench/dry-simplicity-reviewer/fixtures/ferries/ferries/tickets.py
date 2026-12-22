from datetime import timedelta

from . import texts
from .models import Booking, Sailing
from .money import euros


def ticket(booking: Booking, sailing: Sailing) -> str:
    """The ticket as it is mailed after booking and printed at the desk."""
    names = [f"- {passenger.name}" for passenger in booking.passengers]
    if booking.vehicle:
        names.append(f"- vehicle {booking.vehicle.plate}")
    return texts.fill(
        "ticket",
        booking=booking,
        sailing=sailing,
        passengers="\n".join(names),
        paid=euros(booking.paid),
        closes=sailing.departs - timedelta(minutes=15),
    )
