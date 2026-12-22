def percent_of(pence: int, basis_points: int) -> int:
    """`basis_points` hundredths of a percent of `pence`, rounded half up. Amounts are never negative."""
    return (pence * basis_points + 5_000) // 10_000


def pounds(pence: int) -> str:
    return f"£{pence // 100:,}.{pence % 100:02d}"
