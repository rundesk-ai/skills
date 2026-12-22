"""Preparing supplies at the counter."""

from datetime import date
from typing import List

from pharmacy.register import Register
from pharmacy.repeats import Refused, check
from pharmacy.shelf import Bag, Shelf
from pharmacy.stock import Stock


class Counter:
    def __init__(self, register: Register, stock: Stock, shelf: Shelf) -> None:
        self._register = register
        self._stock = stock
        self._shelf = shelf

    def prepare(self, prescription_ref: str, today: date) -> Bag:
        """Bags the next supply of a prescription, or raises Refused."""
        prescription = self._register.prescription(prescription_ref)
        check(prescription, today)
        packs = self._stock.take(prescription.medicine, prescription.units, today)
        if not packs:
            raise Refused(f"We have no {prescription.medicine} today. Please try again tomorrow.")
        owed = prescription.units - sum(pack.units for pack in packs)
        prescription.supplied.append(today)
        return self._shelf.add(prescription, packs, owed, today)

    def fill_owed(self, today: date) -> List[Bag]:
        """Adds newly arrived units to the bags they are owed to, the oldest bag first.

        Returns the bags that received units, whose patients can now come in.
        """
        filled = []
        for bag in self._shelf.bags():
            if not bag.owed:
                continue
            packs = self._stock.take(bag.prescription.medicine, bag.owed, today)
            if packs:
                bag.packs.extend(packs)
                bag.owed -= sum(pack.units for pack in packs)
                filled.append(bag)
        return filled
