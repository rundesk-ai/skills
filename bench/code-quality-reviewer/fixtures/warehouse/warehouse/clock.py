from datetime import date, datetime, time, timedelta, timezone
from typing import Iterator, Tuple
from zoneinfo import ZoneInfo

WAREHOUSE = ZoneInfo("America/Denver")


def stamp(moment: datetime) -> str:
    """A moment as it is stored: UTC, YYYY-MM-DDTHH:MM:SSZ, so that text sorts by time."""
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def day_of(moment: datetime) -> str:
    """The warehouse's calendar day at a moment."""
    return moment.astimezone(WAREHOUSE).date().isoformat()


def bounds(day: str) -> Tuple[str, str]:
    """When a warehouse day starts and when the next one does, as stored."""
    first = date.fromisoformat(day)
    return tuple(stamp(datetime.combine(start, time(), WAREHOUSE))
                 for start in (first, first + timedelta(days=1)))


def days_after(last: str, until: str) -> Iterator[str]:
    """Each day after `last`, up to and including `until`."""
    day = date.fromisoformat(last) + timedelta(days=1)
    while day <= date.fromisoformat(until):
        yield day.isoformat()
        day += timedelta(days=1)
