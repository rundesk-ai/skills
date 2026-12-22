"""Turns shifts into the minutes paid at each rate."""

from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, Iterable

from payslips.model import Shift

WEEK_MINUTES = 40 * 60
BREAK_AFTER_MINUTES = 6 * 60
BREAK_MINUTES = 30
SUNDAY = 6


@dataclass
class Minutes:
    normal: int = 0
    overtime: int = 0
    sunday: int = 0


def paid_minutes(shift: Shift) -> int:
    """The length of a shift, less the unpaid break in one of more than six hours."""
    minutes = int((shift.end - shift.start).total_seconds()) // 60
    return minutes - BREAK_MINUTES if minutes > BREAK_AFTER_MINUTES else minutes


def split(shifts: Iterable[Shift]) -> Minutes:
    """Adds up shifts week by week, since a short week never makes up for a long one."""
    total = Minutes()
    weeks: Dict[date, int] = defaultdict(int)
    for shift in shifts:
        day = shift.start.date()
        if day.weekday() == SUNDAY:
            total.sunday += paid_minutes(shift)
        else:
            weeks[day - timedelta(days=day.weekday())] += paid_minutes(shift)
    for worked in weeks.values():
        total.normal += min(worked, WEEK_MINUTES)
        total.overtime += max(worked - WEEK_MINUTES, 0)
    return total
