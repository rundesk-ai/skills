from typing import Optional


def euros(cents: int) -> str:
    """Cents as people read them: 123450 is 1,234.50 and -500 is -5.00."""
    sign = "-" if cents < 0 else ""
    return f"{sign}{abs(cents) // 100:,}.{abs(cents) % 100:02d}"


def treatment(pet_name: str, died_on: Optional[str]) -> str:
    """What an invoice was for, as a letter says it."""
    return "Treatment" if died_on else f"Treatment of {pet_name}"
