"""The order sent to the wholesaler each evening."""

from datetime import date
from typing import Dict

from pharmacy.shelf import Shelf
from pharmacy.stock import Stock


def evening_order(levels: Dict[str, int], stock: Stock, shelf: Shelf, today: date) -> Dict[str, int]:
    """Units to order of each medicine.

    `levels` says how many units to hold of every medicine the pharmacy supplies.
    """
    order = {}
    for medicine, level in levels.items():
        units = level - stock.on_hand(medicine, today) + shelf.owed(medicine)
        if units > 0:
            order[medicine] = units
    return order
