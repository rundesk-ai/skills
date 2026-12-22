from collections import Counter
from datetime import date, datetime, time

SLOT_STARTS = {"morning": time(9), "afternoon": time(13), "evening": time(17)}
VAN_CAPACITY = 12

SATURDAY, SUNDAY = 5, 6


class SlotUnavailable(Exception):
    pass


def starts_at(day: date, slot: str) -> datetime:
    return datetime.combine(day, SLOT_STARTS[slot])


def _closes_at(day: date) -> datetime:
    """The last moment an order for `day` can still be made up on the day itself."""
    return datetime.combine(day, time(11) if day.weekday() == SATURDAY else time(14))


def open_slots(day: date, now: datetime, booked: Counter) -> list[str]:
    """The slots on `day` a customer can choose at `now`; `booked` counts that day's orders by slot."""
    if day.weekday() == SUNDAY or now >= _closes_at(day):
        return []
    return [
        slot
        for slot in SLOT_STARTS
        if starts_at(day, slot) > now and booked[slot] < VAN_CAPACITY
    ]
