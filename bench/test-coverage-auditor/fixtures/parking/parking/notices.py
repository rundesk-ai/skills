"""The text of the notice left on the windshield."""

from parking.fines import FULL_PRICE, OFFENSES, Fine
from parking.tariffs import ZONES


def _money(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"


def notice(fine: Fine) -> str:
    whole = OFFENSES[fine.offense]
    return "\n".join([
        f"Fine {fine.number} for {fine.plate}: {fine.offense}, {ZONES[fine.zone].name}",
        f"{_money(whole // 2)} if paid by {fine.half_until}",
        f"{_money(whole)} if paid by {fine.half_until + FULL_PRICE}",
        f"{_money(whole * 3 // 2)} after that",
    ])
