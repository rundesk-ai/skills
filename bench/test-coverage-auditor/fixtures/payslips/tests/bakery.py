"""People, periods and a stand-in bank for the tests."""

from datetime import date, datetime, timedelta

from payslips.corrections import Corrections
from payslips.errors import BankDown
from payslips.model import Employee, Period
from payslips.payroll import Payroll
from payslips.timesheets import Timesheets

APRIL = Period(2026, 1, date(2026, 4, 6))
MAY = Period(2026, 2, date(2026, 5, 4))

ROSA = Employee(1, "Rosa Lind", 1250, "GB01", in_pension=False)
OMAR = Employee(2, "Omar Said", 1250, "GB02")


class FakeBank:
    def __init__(self):
        self.sent = []
        self.down = False

    def send(self, payments):
        if self.down:
            raise BankDown("no answer")
        self.sent.append(list(payments))


class Bakery:
    def __init__(self, *staff):
        self.staff = staff
        self.timesheets = Timesheets()
        self.corrections = Corrections()
        self.bank = FakeBank()
        self.payroll = Payroll(list(staff), self.timesheets, self.corrections, self.bank)

    def work(self, employee, period, week, days, hours=8, first_day=0):
        """Clocks shifts of `hours` paid hours on days in a row; day 0 is Monday, 6 is Sunday."""
        for day in range(first_day, first_day + days):
            start = datetime.combine(period.starts + timedelta(weeks=week, days=day),
                                     datetime.min.time()) + timedelta(hours=5)
            length = timedelta(hours=hours, minutes=30 if hours >= 6 else 0)
            self.timesheets.clock(employee, start, start + length)

    def full_time(self, employee, period):
        """Forty hours in each of the four weeks: 2,000.00 at 12.50 an hour."""
        for week in range(4):
            self.work(employee, period, week, days=5)

    def run(self, period):
        for employee in self.staff:
            self.timesheets.approve(employee, period)
        return self.payroll.run(period)
