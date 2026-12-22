import unittest
from datetime import date, timedelta

from pharmacy.counter import Counter
from pharmacy.register import Register
from pharmacy.repeats import Refused
from pharmacy.shelf import Shelf
from pharmacy.stock import Pack
from tests.builders import MONDAY, prescription

EXPIRES = date(2027, 6, 30)


class FakeStock:
    """Holds one medicine in memory."""

    def __init__(self, units):
        self.units = units

    def take(self, medicine, units, today):
        if units > self.units:
            return []
        self.units -= units
        return [Pack(units, EXPIRES)]


class PrepareTest(unittest.TestCase):
    def open_counter(self, rx, units=500):
        register = Register()
        register.add(rx)
        self.stock = FakeStock(units)
        self.shelf = Shelf()
        return Counter(register, self.stock, self.shelf)

    def test_first_supply_is_bagged(self):
        rx = prescription()
        bag = self.open_counter(rx).prepare("RX1", MONDAY)
        self.assertEqual(bag.units, 56)
        self.assertEqual(bag.owed, 0)
        self.assertEqual(self.shelf.bags(), [bag])
        self.assertEqual(self.stock.units, 444)
        self.assertEqual(rx.supplied, [MONDAY])

    def test_repeat_is_supplied_a_week_before_the_last_one_runs_out(self):
        rx = prescription(supplies=6)
        counter = self.open_counter(rx)
        counter.prepare("RX1", MONDAY)
        counter.prepare("RX1", MONDAY + timedelta(days=21))
        self.assertEqual(rx.supplies_left, 4)

    def test_repeat_asked_for_too_soon_is_refused(self):
        counter = self.open_counter(prescription())
        counter.prepare("RX1", MONDAY)
        with self.assertRaises(Refused):
            counter.prepare("RX1", MONDAY + timedelta(days=5))
        self.assertEqual(self.stock.units, 444)

    def test_no_repeats_left_is_refused(self):
        counter = self.open_counter(prescription(supplies=2))
        counter.prepare("RX1", MONDAY)
        counter.prepare("RX1", MONDAY + timedelta(days=28))
        with self.assertRaisesRegex(Refused, "no repeats left"):
            counter.prepare("RX1", MONDAY + timedelta(days=56))

    def test_expired_prescription_is_refused(self):
        counter = self.open_counter(prescription(written=MONDAY - timedelta(days=182)))
        with self.assertRaisesRegex(Refused, "expired"):
            counter.prepare("RX1", MONDAY + timedelta(days=1))
        self.assertEqual(self.shelf.bags(), [])
        self.assertEqual(counter.prepare("RX1", MONDAY).units, 56)

    def test_controlled_prescription_expires_after_28_days(self):
        rx = prescription(controlled=True, written=MONDAY - timedelta(days=28))
        counter = self.open_counter(rx)
        with self.assertRaisesRegex(Refused, "expired"):
            counter.prepare("RX1", MONDAY + timedelta(days=1))
        self.assertEqual(counter.prepare("RX1", MONDAY).units, 56)

    def test_short_stock_is_refused_and_keeps_the_repeat(self):
        rx = prescription()
        counter = self.open_counter(rx, units=40)
        with self.assertRaisesRegex(Refused, "no sertraline 50mg today"):
            counter.prepare("RX1", MONDAY)
        self.assertEqual(rx.supplies_left, 1)
        self.assertEqual(self.shelf.bags(), [])
