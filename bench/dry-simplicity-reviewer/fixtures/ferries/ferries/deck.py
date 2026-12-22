from typing import Iterable

from .models import Vehicle

# Room the crew needs behind each vehicle to walk past and to lash it down.
GAP_CM = 60


def deck_space(vehicles: Iterable[Vehicle]) -> int:
    """The centimetres of car deck the vehicles take up, gaps included."""
    return sum(vehicle.overall_cm + GAP_CM for vehicle in vehicles)


def loading_order(vehicles: Iterable[Vehicle]) -> list[Vehicle]:
    """Longest first: the long ones go in the middle lanes, which are filled before the sides."""
    return sorted(vehicles, key=lambda vehicle: vehicle.overall_cm, reverse=True)
