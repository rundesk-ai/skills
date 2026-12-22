"""What the law takes off gross pay."""

from payslips.model import Employee

PENSION_PERCENT = 5
TAX_FREE_CENTS = 100_000
HIGHER_FROM_CENTS = 400_000
BASIC_PERCENT = 20
HIGHER_PERCENT = 40
PROTECTED_CENTS = 80_000


def percent_of(cents: int, percent: int) -> int:
    """A percentage in whole cents, with half a cent rounded up."""
    return (cents * percent + 50) // 100


def pension(employee: Employee, gross: int) -> int:
    return percent_of(gross, PENSION_PERCENT) if employee.in_pension else 0


def tax(taxable: int) -> int:
    """Income tax on one period's pay after pension."""
    basic = max(0, min(taxable, HIGHER_FROM_CENTS) - TAX_FREE_CENTS)
    higher = max(0, taxable - HIGHER_FROM_CENTS)
    return percent_of(basic, BASIC_PERCENT) + percent_of(higher, HIGHER_PERCENT)


def court_order(employee: Employee, left: int) -> int:
    """What a court order takes from the pay left after everything else."""
    return min(employee.court_order_cents, max(0, left - PROTECTED_CENTS))
