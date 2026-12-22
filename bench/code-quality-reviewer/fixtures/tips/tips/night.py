"""Closes a shift: its pot becomes the lines payroll imports."""
from typing import Dict, List

from . import split


def close_shift(shift: str, pot_cents: int, minutes: Dict[str, int]) -> List[Dict]:
    """One line per person. `shift` is "lunch" or "dinner"."""
    if pot_cents < 0:
        raise ValueError("a pot cannot be negative")
    if shift == "lunch":
        shares = split.evenly(pot_cents, list(minutes))
    elif shift == "dinner":
        shares = split.by_minutes(pot_cents, minutes)
    else:
        raise ValueError(f"unknown shift: {shift}")
    return [{"staff_id": person, "shift": shift, "tip_cents": cents} for person, cents in shares.items()]
