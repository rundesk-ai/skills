from dataclasses import dataclass
from datetime import date, datetime, timedelta


@dataclass(frozen=True)
class Employee:
    number: int
    name: str
    hourly_cents: int
    account: str
    in_pension: bool = True
    court_order_cents: int = 0


@dataclass(frozen=True)
class Period:
    """Four weeks, from a Monday to a Sunday. `year` is the tax year the period is paid in."""

    year: int
    number: int
    starts: date

    @property
    def ends(self) -> date:
        return self.starts + timedelta(days=27)

    def holds(self, day: date) -> bool:
        return self.starts <= day <= self.ends


@dataclass
class Shift:
    employee: int
    start: datetime
    end: datetime
    approved: bool = False
