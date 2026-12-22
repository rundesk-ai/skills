"""Mistakes on earlier payslips, put right on later ones."""

from collections import defaultdict
from typing import Dict

from payslips.deductions import percent_of
from payslips.errors import PayrollError
from payslips.model import Employee

REPAY_PERCENT = 10


class Corrections:
    def __init__(self):
        self._to_pay: Dict[int, int] = defaultdict(int)
        self._to_repay: Dict[int, int] = defaultdict(int)

    def underpaid(self, employee: Employee, cents: int) -> None:
        """Adds gross pay the employee should have had to their next payslip."""
        _check(cents)
        self._to_pay[employee.number] += cents

    def overpaid(self, employee: Employee, cents: int) -> None:
        """Takes back pay the employee should not have had, over as many payslips as it needs."""
        _check(cents)
        self._to_repay[employee.number] += cents

    def take_pay(self, employee: Employee) -> int:
        """What to add to the payslip being made."""
        return self._to_pay.pop(employee.number, 0)

    def take_repayment(self, employee: Employee, gross: int) -> int:
        """What to take off the payslip being made; the rest waits for the next one."""
        cents = min(self._to_repay[employee.number], percent_of(gross, REPAY_PERCENT))
        self._to_repay[employee.number] -= cents
        return cents


def _check(cents: int) -> None:
    if cents <= 0:
        raise PayrollError("Enter an amount above zero.")
