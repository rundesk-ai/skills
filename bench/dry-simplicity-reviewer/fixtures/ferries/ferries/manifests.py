import csv
import io
from collections import Counter
from dataclasses import dataclass

from . import deck, texts
from .models import Line, Passenger, Sailing, Vehicle

# Life jacket sizes, by the age below which each one is worn.
INFANT_JACKET_UNDER = 2
CHILD_JACKET_UNDER = 12


@dataclass(frozen=True)
class Manifest:
    """Who and what is on board when the ramp goes up."""

    sailing: Sailing
    passengers: list[Passenger]
    vehicles: list[Vehicle]
    jackets: Counter
    list_cm: int


def _jacket(passenger: Passenger, sailing: Sailing) -> str:
    age = passenger.age_on(sailing.departs.date())
    if age < INFANT_JACKET_UNDER:
        return "infant"
    return "child" if age < CHILD_JACKET_UNDER else "adult"


def _by_side(vehicles: list[Vehicle]) -> tuple[list[Vehicle], list[Vehicle]]:
    """Vehicles go to port and starboard in turn, in loading order."""
    return vehicles[0::2], vehicles[1::2]


def _list_cm(vehicles: list[Vehicle]) -> int:
    """How much more deck is taken on the port side than on the starboard side."""
    port, starboard = _by_side(vehicles)
    return deck.deck_space(port) - deck.deck_space(starboard)


def build(line: Line, sailing: Sailing) -> Manifest:
    boarded = [b for b in line.bookings_on(sailing) if b.status == "on board"]
    passengers = [passenger for booking in boarded for passenger in booking.passengers]
    vehicles = deck.loading_order(b.vehicle for b in boarded if b.vehicle)
    return Manifest(
        sailing=sailing,
        passengers=passengers,
        vehicles=vehicles,
        jackets=Counter(_jacket(passenger, sailing) for passenger in passengers),
        list_cm=_list_cm(vehicles),
    )


def crew_sheet(manifest: Manifest) -> str:
    helped = [p for p in manifest.passengers if p.assistance]
    return texts.fill(
        "crew_sheet",
        sailing=manifest.sailing,
        count=len(manifest.passengers),
        jackets=manifest.jackets,
        vehicles="\n".join(v.plate for v in manifest.vehicles) or "none",
        assistance="\n".join(f"{p.name}: {p.assistance}" for p in helped) or "nobody",
    )


def coastguard_csv(manifest: Manifest) -> str:
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["name", "born", "nationality", "document"])
    for p in manifest.passengers:
        writer.writerow([p.name, p.born.isoformat(), p.nationality, p.document])
    return out.getvalue()
