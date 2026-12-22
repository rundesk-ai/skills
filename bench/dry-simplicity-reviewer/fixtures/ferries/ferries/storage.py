import json
import os
from dataclasses import asdict
from datetime import date, datetime
from pathlib import Path

from .models import Booking, Line, Passenger, Sailing, Vehicle


def _sailing(row: dict) -> Sailing:
    return Sailing(**{**row, "departs": datetime.fromisoformat(row["departs"])})


def _passenger(row: dict) -> Passenger:
    return Passenger(**{**row, "born": date.fromisoformat(row["born"])})


def _booking(row: dict) -> Booking:
    vehicle = row["vehicle"]
    return Booking(
        **{
            **row,
            "passengers": [_passenger(p) for p in row["passengers"]],
            "vehicle": Vehicle(**vehicle) if vehicle else None,
        }
    )


def loads(text: str) -> Line:
    raw = json.loads(text)
    return Line(
        sailings={row["id"]: _sailing(row) for row in raw["sailings"]},
        bookings={row["id"]: _booking(row) for row in raw["bookings"]},
    )


def dumps(line: Line) -> str:
    raw = {
        "sailings": [asdict(sailing) for sailing in line.sailings.values()],
        "bookings": [asdict(booking) for booking in line.bookings.values()],
    }
    return json.dumps(raw, default=lambda day: day.isoformat(), indent=1)


def save(line: Line, path: Path) -> None:
    # Swapped in whole, because both desks read this file while the shop writes it.
    fresh = path.with_suffix(".new")
    fresh.write_text(dumps(line), encoding="utf-8")
    os.replace(fresh, path)
