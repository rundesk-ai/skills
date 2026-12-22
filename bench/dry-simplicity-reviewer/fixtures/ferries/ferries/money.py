def percent_of(cents: int, percent: int) -> int:
    """`percent` percent of `cents`, rounded half up. Amounts are never negative."""
    return (cents * percent + 50) // 100


def euros(cents: int) -> str:
    return f"€{cents // 100}.{cents % 100:02d}"
