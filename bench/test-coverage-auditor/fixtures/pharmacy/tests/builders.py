from datetime import date

from pharmacy.register import Patient, Prescription

MONDAY = date(2026, 3, 2)


def patient(**changes):
    fields = {"ref": "P1", "name": "Rosa Lindqvist", "birth_date": date(1984, 5, 17),
              "phone": "07700 900111"}
    fields.update(changes)
    return Patient(**fields)


def prescription(**changes):
    fields = {"ref": "RX1", "patient": patient(), "medicine": "sertraline 50mg", "units": 56,
              "days": 28, "supplies": 1, "written": date(2026, 2, 26)}
    fields.update(changes)
    return Prescription(**fields)
