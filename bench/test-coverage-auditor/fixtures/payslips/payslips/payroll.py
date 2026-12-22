"""Runs a period: payslips first, then the payments."""

from dataclasses import dataclass
from typing import Dict, List

from payslips import deductions
from payslips.corrections import Corrections
from payslips.errors import PayrollError
from payslips.hours import split
from payslips.model import Employee, Period
from payslips.payslip import Payslip
from payslips.timesheets import Timesheets


@dataclass(frozen=True)
class Payment:
    account: str
    name: str
    cents: int
    reference: str


def _pay(minutes: int, hourly_cents: int, halves: int) -> int:
    """Pay for some minutes at a rate given in halves of the normal one, half a cent rounded up."""
    return (minutes * hourly_cents * halves + 60) // 120


class Payroll:
    def __init__(self, staff: List[Employee], timesheets: Timesheets, corrections: Corrections,
                 bank):
        self._staff = staff
        self._timesheets = timesheets
        self._corrections = corrections
        self._bank = bank
        self._runs: Dict[Period, List[Payslip]] = {}
        self._paid: Dict[Period, List[Payment]] = {}

    def run(self, period: Period) -> List[Payslip]:
        """Makes everyone's payslip and closes the period; later calls return the same payslips."""
        if period in self._runs:
            return self._runs[period]
        waiting = self._timesheets.unapproved(period)
        if waiting:
            raise PayrollError(f"{len(waiting)} shifts are still to be approved.")
        slips = [self._payslip(employee, period) for employee in self._staff]
        self._timesheets.close(period)
        self._runs[period] = slips
        return slips

    def pay(self, period: Period) -> List[Payment]:
        """Sends the period's payments to the bank and returns them."""
        if period not in self._runs:
            raise PayrollError("Please run the period first.")
        if period in self._paid:
            return self._paid[period]
        payments = [
            Payment(slip.employee.account, slip.employee.name, slip.net,
                    f"PAY {period.year}-{period.number:02d}")
            for slip in self._runs[period] if slip.net > 0
        ]
        self._bank.send(payments)
        self._paid[period] = payments
        return payments

    def _payslip(self, employee: Employee, period: Period) -> Payslip:
        minutes = split(self._timesheets.of(employee, period))
        normal = _pay(minutes.normal, employee.hourly_cents, 2)
        overtime = _pay(minutes.overtime, employee.hourly_cents, 3)
        sunday = _pay(minutes.sunday, employee.hourly_cents, 4)
        correction = self._corrections.take_pay(employee)
        gross = normal + overtime + sunday + correction
        pension = deductions.pension(employee, gross)
        tax = deductions.tax(gross - pension)
        repayment = self._corrections.take_repayment(employee, gross)
        order = deductions.court_order(employee, gross - pension - tax - repayment)
        earlier = [slip for made, slips in self._runs.items() if made.year == period.year
                   for slip in slips if slip.employee.number == employee.number]
        return Payslip(employee, period, normal, overtime, sunday, correction, pension, tax,
                       repayment, order,
                       year_gross=gross + sum(slip.gross for slip in earlier),
                       year_tax=tax + sum(slip.tax for slip in earlier))
