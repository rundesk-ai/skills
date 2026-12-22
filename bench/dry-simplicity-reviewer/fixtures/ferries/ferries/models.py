from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional

PORTS = ("Carrick", "Innis")


@dataclass
class Passenger:
    name: str
    born: date
    nationality: str
    document: str
    assistance: str = ""

    def age_on(self, day: date) -> int:
        had_birthday = (day.month, day.day) >= (self.born.month, self.born.day)
        return day.year - self.born.year - (not had_birthday)


@dataclass
class Vehicle:
    plate: str
    length_cm: int
    trailer_cm: int = 0

    @property
    def overall_cm(self) -> int:
        return self.length_cm + self.trailer_cm


@dataclass
class Sailing:
    id: int
    origin: str
    ship: str
    departs: datetime
    seats: int
    deck_cm: int
    status: str = "on time"

    @property
    def destination(self) -> str:
        return PORTS[1 - PORTS.index(self.origin)]


@dataclass
class Booking:
    id: int
    sailing_id: int
    name: str
    email: str
    passengers: list[Passenger]
    vehicle: Optional[Vehicle]
    paid: int
    status: str = "booked"
    refunded: int = 0


@dataclass
class Line:
    """Everything the ferry line keeps: its sailings and their bookings, by id."""

    sailings: dict[int, Sailing] = field(default_factory=dict)
    bookings: dict[int, Booking] = field(default_factory=dict)

    def bookings_on(self, sailing: Sailing) -> list[Booking]:
        """The bookings that hold a place on `sailing`."""
        return [
            booking
            for booking in self.bookings.values()
            if booking.sailing_id == sailing.id and booking.status != "cancelled"
        ]


class DeskError(Exception):
    """A request the rules of the line do not allow; the text is shown to the person asking."""
