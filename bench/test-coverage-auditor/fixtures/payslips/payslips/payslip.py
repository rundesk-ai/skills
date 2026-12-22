"""One employee's pay for one period, and how it is printed."""

from dataclasses import dataclass

from payslips.model import Employee, Period


@dataclass(frozen=True)
class Payslip:
    employee: Employee
    period: Period
    normal: int
    overtime: int
    sunday: int
    correction: int
    pension: int
    tax: int
    repayment: int
    court_order: int
    year_gross: int
    year_tax: int

    @property
    def gross(self) -> int:
        return self.normal + self.overtime + self.sunday + self.correction

    @property
    def net(self) -> int:
        return self.gross - self.pension - self.tax - self.repayment - self.court_order


def money(cents: int) -> str:
    return f"{cents // 100:,}.{cents % 100:02d}"


def print_payslip(slip: Payslip) -> str:
    """The payslip as text. Lines with nothing on them are left out, except gross and net."""
    lines = [f"{slip.employee.name}, period {slip.period.number} of {slip.period.year}"]
    earned = [("Normal hours", slip.normal), ("Overtime", slip.overtime),
              ("Sundays", slip.sunday), ("Correction", slip.correction)]
    taken = [("Pension", slip.pension), ("Tax", slip.tax),
             ("Repayment", slip.repayment), ("Court order", slip.court_order)]
    lines += [f"{label}: {money(cents)}" for label, cents in earned if cents]
    lines.append(f"Gross: {money(slip.gross)}")
    lines += [f"{label}: -{money(cents)}" for label, cents in taken if cents]
    lines.append(f"Net: {money(slip.net)}")
    lines.append(f"This year: gross {money(slip.year_gross)}, tax {money(slip.year_tax)}")
    return "\n".join(lines)
