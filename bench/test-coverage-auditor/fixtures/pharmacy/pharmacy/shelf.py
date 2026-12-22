"""Bags waiting for their patients, and handing them over."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List

from pharmacy.charges import charge_cents
from pharmacy.register import Prescription
from pharmacy.stock import Pack, Stock

KEEP_DAYS = 14


class NotHandedOver(Exception):
    """The bag stays on the shelf; the message tells staff why."""


@dataclass
class Bag:
    """One supply of a prescription. A bag with units owed stays until the rest is collected."""

    ref: int
    prescription: Prescription
    packs: List[Pack]
    owed: int
    prepared: date
    part_collected: bool = False

    @property
    def units(self) -> int:
        return sum(pack.units for pack in self.packs)


@dataclass
class Receipt:
    medicine: str
    units: int
    owed: int
    charge_cents: int


class Shelf:
    def __init__(self) -> None:
        self._bags: Dict[int, Bag] = {}
        self._next_ref = 1

    def add(self, prescription: Prescription, packs: List[Pack], owed: int, today: date) -> Bag:
        bag = Bag(self._next_ref, prescription, packs, owed, today)
        self._bags[bag.ref] = bag
        self._next_ref += 1
        return bag

    def bags(self) -> List[Bag]:
        """Every bag still here, the oldest first."""
        return list(self._bags.values())

    def owed(self, medicine: str) -> int:
        return sum(bag.owed for bag in self.bags() if bag.prescription.medicine == medicine)

    def collect(self, ref: int, birth_date: date, id_seen: bool, today: date) -> Receipt:
        """Hands over what is in the bag and returns what to charge for it."""
        bag = self._bags.get(ref)
        if bag is None:
            raise NotHandedOver("This bag has been collected or put back.")
        prescription = bag.prescription
        if birth_date != prescription.patient.birth_date:
            raise NotHandedOver("The date of birth does not match.")
        if prescription.controlled and not id_seen:
            raise NotHandedOver("This medicine needs photo ID.")
        if not bag.units:
            raise NotHandedOver(f"The other {bag.owed} units have not arrived yet.")

        charge = 0 if bag.part_collected else charge_cents(prescription.patient, today)
        receipt = Receipt(prescription.medicine, bag.units, bag.owed, charge)
        if bag.owed:
            bag.packs = []
            bag.part_collected = True
        else:
            del self._bags[ref]
        return receipt

    def put_back_uncollected(self, stock: Stock, today: date) -> List[Bag]:
        """Returns bags nobody came for to stock.

        A bag the patient has already collected part of is kept: they are owed the rest.
        """
        put_back = []
        for bag in self.bags():
            if bag.part_collected or today <= bag.prepared + timedelta(days=KEEP_DAYS):
                continue
            for pack in bag.packs:
                stock.receive(bag.prescription.medicine, pack.units, pack.expires)
            bag.prescription.supplied.remove(bag.prepared)
            del self._bags[bag.ref]
            put_back.append(bag)
        return put_back
