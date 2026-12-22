from dataclasses import dataclass
from datetime import date
from typing import Callable, Iterable, Optional

from .models import Passenger, Vehicle
from .money import percent_of

ADULT_FARE = 12_40
VEHICLE_FARE_PER_METRE = 5_50
FUEL_PERCENT = 8

FREE_UNDER = 2
HALF_UNDER = 16


@dataclass(frozen=True)
class SurchargeContext:
    """What a surcharge may look at to work out its amount."""

    base: int
    day: date


Surcharge = Callable[[SurchargeContext], int]

_surcharges: dict[str, Surcharge] = {}


def surcharge(name: str) -> Callable[[Surcharge], Surcharge]:
    """Registers a function whose amount is added to every ticket."""

    def register(rule: Surcharge) -> Surcharge:
        if name in _surcharges:
            raise ValueError(f"surcharge {name!r} is registered already")
        _surcharges[name] = rule
        return rule

    return register


@surcharge("fuel")
def _fuel(context: SurchargeContext) -> int:
    return percent_of(context.base, FUEL_PERCENT)


def with_surcharges(base: int, day: date) -> int:
    context = SurchargeContext(base, day)
    return base + sum(rule(context) for rule in _surcharges.values())


def passenger_fare(passenger: Passenger, day: date) -> int:
    age = passenger.age_on(day)
    if age < FREE_UNDER:
        return 0
    return percent_of(ADULT_FARE, 50) if age < HALF_UNDER else ADULT_FARE


def vehicle_fare(vehicle: Vehicle) -> int:
    metres_begun = -(-vehicle.overall_cm // 100)
    return metres_begun * VEHICLE_FARE_PER_METRE


def ticket_price(passengers: Iterable[Passenger], vehicle: Optional[Vehicle], day: date) -> int:
    base = sum(passenger_fare(passenger, day) for passenger in passengers)
    if vehicle:
        base += vehicle_fare(vehicle)
    return with_surcharges(base, day)
