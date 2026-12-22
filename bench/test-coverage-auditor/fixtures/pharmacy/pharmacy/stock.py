"""The packs on the shelves, by medicine and expiry date."""

from dataclasses import dataclass
from datetime import date
from typing import Dict, List


@dataclass
class Pack:
    units: int
    expires: date


class Stock:
    def __init__(self) -> None:
        self._packs: Dict[str, List[Pack]] = {}

    def receive(self, medicine: str, units: int, expires: date) -> None:
        packs = self._packs.setdefault(medicine, [])
        for pack in packs:
            if pack.expires == expires:
                pack.units += units
                return
        packs.append(Pack(units, expires))
        packs.sort(key=lambda pack: pack.expires)

    def on_hand(self, medicine: str, today: date) -> int:
        """Units that can still be supplied; a pack may be used up to its expiry date."""
        return sum(pack.units for pack in self._usable(medicine, today))

    def take(self, medicine: str, units: int, today: date) -> List[Pack]:
        """Removes up to `units` from the shelf, the soonest to expire first.

        Returns what was taken, which is less than asked when the shelf is short.
        """
        taken = []
        for pack in self._usable(medicine, today):
            if units == 0:
                break
            count = min(units, pack.units)
            pack.units -= count
            units -= count
            taken.append(Pack(count, pack.expires))
        self._packs[medicine] = [pack for pack in self._packs.get(medicine, []) if pack.units]
        return taken

    def remove_expired(self, today: date) -> Dict[str, int]:
        """Clears expired packs for disposal; returns the units removed of each medicine."""
        removed = {}
        for medicine, packs in self._packs.items():
            units = sum(pack.units for pack in packs if pack.expires < today)
            if units:
                removed[medicine] = units
                self._packs[medicine] = self._usable(medicine, today)
        return removed

    def _usable(self, medicine: str, today: date) -> List[Pack]:
        return [pack for pack in self._packs.get(medicine, []) if pack.expires >= today]
