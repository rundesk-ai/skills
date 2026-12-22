"""The text messages patients ask for."""

from datetime import date
from typing import List, Tuple

from pharmacy.register import Patient, Register
from pharmacy.repeats import last_valid_day, next_due
from pharmacy.shelf import Bag

Text = Tuple[str, str]


def ready_texts(bags: List[Bag]) -> List[Text]:
    return [
        (bag.prescription.patient.phone,
         f"{_first_name(bag.prescription.patient)}, your prescription is ready.")
        for bag in bags
        if bag.prescription.patient.wants_texts
    ]


def due_texts(register: Register, today: date) -> List[Text]:
    """One text for each repeat that can be asked for from today."""
    texts = []
    for prescription in register.prescriptions():
        patient = prescription.patient
        if not patient.wants_texts or not prescription.supplies_left:
            continue
        if next_due(prescription) == today and today <= last_valid_day(prescription):
            text = f"{_first_name(patient)}, you can now order your next repeat."
            texts.append((patient.phone, text))
    return texts


def _first_name(patient: Patient) -> str:
    return patient.name.split()[0]
