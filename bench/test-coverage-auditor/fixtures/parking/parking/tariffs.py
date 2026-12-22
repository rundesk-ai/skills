"""What parking costs in each zone, and when it has to be paid for."""

from dataclasses import dataclass
from datetime import datetime, time, timedelta

CHARGED_FROM = time(8, 0)
CHARGED_UNTIL = time(20, 0)
SUNDAY = 6
STEP = timedelta(minutes=30)


@dataclass(frozen=True)
class Zone:
    code: str
    name: str
    hourly_cents: int
    daily_cap_cents: int


ZONES = {
    "A": Zone("A", "Old Town", 240, 1600),
    "B": Zone("B", "Station", 160, 1000),
    "C": Zone("C", "Riverside", 100, 700),
}


def is_charged(when: datetime) -> bool:
    """Whether a car standing in a zone at this moment needs a ticket or a permit."""
    return when.weekday() != SUNDAY and CHARGED_FROM <= when.time() < CHARGED_UNTIL


def stay_cents(zone_code: str, start: datetime, end: datetime) -> int:
    """The price of a stay that starts and ends on one day, for each half hour begun."""
    if start.weekday() == SUNDAY:
        return 0
    zone = ZONES[zone_code]
    begin = max(start, datetime.combine(start.date(), CHARGED_FROM))
    finish = min(end, datetime.combine(start.date(), CHARGED_UNTIL))
    if finish <= begin:
        return 0
    steps = -(-(finish - begin) // STEP)
    return min(steps * zone.hourly_cents // 2, zone.daily_cap_cents)
