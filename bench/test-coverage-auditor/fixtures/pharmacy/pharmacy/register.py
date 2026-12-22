"""The patients and prescriptions the counter knows about."""

from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional


@dataclass
class Patient:
    ref: str
    name: str
    birth_date: date
    phone: str = ""
    wants_texts: bool = False
    prepaid_until: Optional[date] = None


@dataclass
class Prescription:
    """A doctor's instruction to supply `units` of a medicine, `supplies` times in all."""

    ref: str
    patient: Patient
    medicine: str
    units: int
    days: int
    supplies: int
    written: date
    controlled: bool = False
    supplied: List[date] = field(default_factory=list)

    @property
    def supplies_left(self) -> int:
        return self.supplies - len(self.supplied)


class Register:
    def __init__(self) -> None:
        self._prescriptions: Dict[str, Prescription] = {}

    def add(self, prescription: Prescription) -> None:
        self._prescriptions[prescription.ref] = prescription

    def prescription(self, ref: str) -> Prescription:
        return self._prescriptions[ref]

    def prescriptions(self) -> List[Prescription]:
        return list(self._prescriptions.values())
