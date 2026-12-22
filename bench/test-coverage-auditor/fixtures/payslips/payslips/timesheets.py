"""The shifts people clock and their managers approve."""

from datetime import datetime, timedelta
from typing import List

from payslips.errors import PayrollError
from payslips.model import Employee, Period, Shift

LONGEST_SHIFT = timedelta(hours=14)


class Timesheets:
    def __init__(self):
        self._shifts: List[Shift] = []
        self._closed: List[Period] = []

    def clock(self, employee: Employee, start: datetime, end: datetime) -> Shift:
        """Records one shift, which can run past midnight."""
        if end <= start:
            raise PayrollError("The shift has to end after it starts.")
        if end - start > LONGEST_SHIFT:
            raise PayrollError("That shift is over 14 hours. Did someone forget to clock out?")
        if any(s.employee == employee.number and start < s.end and s.start < end
               for s in self._shifts):
            raise PayrollError("This overlaps another shift.")
        if any(period.holds(start.date()) for period in self._closed):
            raise PayrollError("This period has been paid. Please enter a correction.")
        shift = Shift(employee.number, start, end)
        self._shifts.append(shift)
        return shift

    def approve(self, employee: Employee, period: Period) -> int:
        """Approves everything the employee clocked in the period; returns how many were new."""
        waiting = [s for s in self.of(employee, period) if not s.approved]
        for shift in waiting:
            shift.approved = True
        return len(waiting)

    def of(self, employee: Employee, period: Period) -> List[Shift]:
        return [s for s in self._shifts
                if s.employee == employee.number and period.holds(s.start.date())]

    def unapproved(self, period: Period) -> List[Shift]:
        return [s for s in self._shifts if not s.approved and period.holds(s.start.date())]

    def close(self, period: Period) -> None:
        self._closed.append(period)
