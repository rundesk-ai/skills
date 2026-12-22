"""Two ways to share a pot of cents among the people who worked, by staff id."""
from typing import Dict, List


def evenly(pot_cents: int, staff: List[str]) -> Dict[str, int]:
    share = pot_cents // len(staff)
    return {person: share for person in staff}


def by_minutes(pot_cents: int, minutes: Dict[str, int]) -> Dict[str, int]:
    """Shares in proportion to the minutes worked; the longest shift gets the cents left over."""
    total = sum(minutes.values())
    shares = {person: round(pot_cents * worked / total) for person, worked in minutes.items()}
    left_over = pot_cents - sum(shares.values())
    if left_over > 0:
        shares[max(minutes, key=minutes.get)] += left_over
    return shares
