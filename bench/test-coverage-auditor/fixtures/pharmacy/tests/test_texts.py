import unittest
from datetime import date, timedelta

from pharmacy.register import Register
from pharmacy.shelf import Shelf
from pharmacy.texts import due_texts, ready_texts
from tests.builders import MONDAY, patient, prescription


class TextsTest(unittest.TestCase):
    def due(self, today, **changes):
        fields = {"patient": patient(wants_texts=True), "supplies": 6, "supplied": [MONDAY]}
        fields.update(changes)
        register = Register()
        register.add(prescription(**fields))
        return due_texts(register, today)

    def test_repeat_is_announced_on_the_first_day_it_can_be_ordered(self):
        first_day = MONDAY + timedelta(days=21)
        self.assertEqual(self.due(first_day),
                         [("07700 900111", "Rosa, you can now order your next repeat.")])
        self.assertEqual(self.due(first_day - timedelta(days=1)), [])
        self.assertEqual(self.due(first_day + timedelta(days=1)), [])

    def test_no_text_when_nothing_can_be_ordered(self):
        first_day = MONDAY + timedelta(days=21)
        self.assertEqual(self.due(first_day, supplies=1), [])
        self.assertEqual(self.due(first_day, written=date(2025, 9, 1)), [])
        self.assertEqual(self.due(first_day, supplied=[]), [])

    def test_only_patients_who_want_texts_get_them(self):
        shelf = Shelf()
        silent = shelf.add(prescription(), [], 0, MONDAY)
        texted = shelf.add(prescription(patient=patient(name="Omar Haddad", wants_texts=True)), [], 0, MONDAY)
        self.assertEqual(ready_texts([silent, texted]),
                         [("07700 900111", "Omar, your prescription is ready.")])
        self.assertEqual(self.due(MONDAY + timedelta(days=21), patient=patient()), [])
