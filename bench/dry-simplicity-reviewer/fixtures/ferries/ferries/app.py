import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import TypeVar

from . import alerts, boards, bookings, checkin, manifests, storage, tickets
from .models import PORTS, DeskError, Line, Passenger, Vehicle
from .money import euros

USAGE = """usage: python3 -m ferries.app FILE COMMAND ...
  board PORT
  book SAILING REQUEST.json
  cancel BOOKING
  add BOOKING PASSENGER.json
  check-in BOOKING
  crew-sheet SAILING
  manifest SAILING
  alert SAILING KIND"""


Record = TypeVar("Record")


def _find(records: dict[int, Record], number: str, noun: str) -> Record:
    if int(number) not in records:
        raise DeskError(f"no {noun} {number}")
    return records[int(number)]


def _passenger(raw: dict) -> Passenger:
    """Reads a passenger from the shop's form, where the help needed on board is optional."""
    return Passenger(
        name=raw["name"].strip(),
        born=date.fromisoformat(raw["born"]),
        nationality=raw["nationality"],
        document=raw["document"].replace(" ", "").upper(),
        assistance=raw.get("assistance", "").strip(),
    )


def board(line: Line, now: datetime, port: str) -> str:
    if port not in PORTS:
        raise DeskError(f"no port {port}, only {' and '.join(PORTS)}")
    return boards.carrick_board(line, now) if port == "Carrick" else boards.innis_board(line, now)


def book(line: Line, now: datetime, sailing_id: str, request: str) -> str:
    form = json.loads(Path(request).read_text(encoding="utf-8"))
    sailing = _find(line.sailings, sailing_id, "sailing")
    booking = bookings.book(
        line,
        sailing,
        form["name"],
        form["email"],
        [_passenger(raw) for raw in form["passengers"]],
        Vehicle(**form["vehicle"]) if form.get("vehicle") else None,
        now,
    )
    return tickets.ticket(booking, sailing)


def cancel(line: Line, now: datetime, booking_id: str) -> str:
    booking = _find(line.bookings, booking_id, "booking")
    bookings.cancel(line, booking, now)
    return f"booking {booking.id} cancelled, {euros(booking.refunded)} back"


def add(line: Line, now: datetime, booking_id: str, request: str) -> str:
    booking = _find(line.bookings, booking_id, "booking")
    passenger = _passenger(json.loads(Path(request).read_text(encoding="utf-8")))
    due = checkin.add_passenger(line, booking, passenger, now)
    return f"{euros(due)} to pay\n\n{tickets.ticket(booking, line.sailings[booking.sailing_id])}"


def check_in(line: Line, now: datetime, booking_id: str) -> str:
    booking = _find(line.bookings, booking_id, "booking")
    checkin.check_in(line, booking, now)
    return f"booking {booking.id} is on board"


def crew_sheet(line: Line, now: datetime, sailing_id: str) -> str:
    return manifests.crew_sheet(manifests.build(line, _find(line.sailings, sailing_id, "sailing")))


def manifest(line: Line, now: datetime, sailing_id: str) -> str:
    return manifests.coastguard_csv(manifests.build(line, _find(line.sailings, sailing_id, "sailing")))


def alert(line: Line, now: datetime, sailing_id: str, kind: str) -> str:
    return "\n".join(alerts.raise_alert(line, _find(line.sailings, sailing_id, "sailing"), kind))


COMMANDS = {
    "board": board,
    "book": book,
    "cancel": cancel,
    "add": add,
    "check-in": check_in,
    "crew-sheet": crew_sheet,
    "manifest": manifest,
    "alert": alert,
}


def main(argv: list[str], now: datetime) -> int:
    if len(argv) < 2 or argv[1] not in COMMANDS:
        print(USAGE, file=sys.stderr)
        return 2
    path = Path(argv[0])
    line = storage.loads(path.read_text(encoding="utf-8"))
    try:
        print(COMMANDS[argv[1]](line, now, *argv[2:]))
    except DeskError as error:
        print(error, file=sys.stderr)
        return 1
    storage.save(line, path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], datetime.now()))
