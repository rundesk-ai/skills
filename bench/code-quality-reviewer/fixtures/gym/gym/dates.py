import calendar
from datetime import date, timedelta


def add_days(day: str, days: int) -> str:
    return (date.fromisoformat(day) + timedelta(days=days)).isoformat()


def days_between(start: str, end: str) -> int:
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def next_month(day: str, bill_day: int) -> str:
    """The billing date in the month after `day`: `bill_day`, or the month's last day if shorter."""
    current = date.fromisoformat(day)
    year, month = (current.year + 1, 1) if current.month == 12 else (current.year, current.month + 1)
    last = calendar.monthrange(year, month)[1]
    return date(year, month, min(bill_day, last)).isoformat()


def dollars(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"
