import unittest
from datetime import date, timedelta

from pharmacy.counter import Counter
from pharmacy.register import Register
from pharmacy.shelf import NotHandedOver, Shelf
from pharmacy.stock import Pack, Stock
from tests.builders import MONDAY, patient, prescription

BORN = date(1984, 5, 17)
EXPIRES = date(2027, 6, 30)


class CollectTest(unittest.TestCase):
    def setUp(self):
        self.shelf = Shelf()

    def bag(self, units=56, owed=0, **changes):
        return self.shelf.add(prescription(**changes), [Pack(units, EXPIRES)], owed, MONDAY)

    def charge(self, today=MONDAY, **changes):
        who = patient(**changes)
        return self.shelf.collect(self.bag(patient=who).ref, who.birth_date, False, today).charge_cents

    def test_collected_bag_leaves_the_shelf(self):
        bag = self.bag()
        receipt = self.shelf.collect(bag.ref, BORN, False, MONDAY)
        self.assertEqual((receipt.medicine, receipt.units, receipt.owed), ("sertraline 50mg", 56, 0))
        self.assertEqual(receipt.charge_cents, 990)
        with self.assertRaises(NotHandedOver):
            self.shelf.collect(bag.ref, BORN, False, MONDAY)

    def test_wrong_date_of_birth_keeps_the_bag(self):
        bag = self.bag()
        with self.assertRaisesRegex(NotHandedOver, "date of birth"):
            self.shelf.collect(bag.ref, date(1948, 5, 17), True, MONDAY)
        self.assertEqual(self.shelf.bags(), [bag])

    def test_controlled_medicine_is_collected_with_photo_id(self):
        bag = self.bag(controlled=True, medicine="methylphenidate 10mg")
        receipt = self.shelf.collect(bag.ref, BORN, True, MONDAY)
        self.assertEqual(receipt.units, 56)
        self.assertEqual(self.shelf.bags(), [])

    def test_children_and_over_sixties_pay_nothing(self):
        self.assertEqual(self.charge(birth_date=date(2010, 3, 3)), 0)
        self.assertEqual(self.charge(birth_date=date(2010, 3, 2)), 990)
        self.assertEqual(self.charge(birth_date=date(1966, 3, 3)), 990)
        self.assertEqual(self.charge(birth_date=date(1966, 3, 2)), 0)

    def test_prepaid_certificate_covers_the_charge_until_it_ends(self):
        self.assertEqual(self.charge(prepaid_until=MONDAY), 0)
        self.assertEqual(self.charge(prepaid_until=MONDAY, today=MONDAY + timedelta(days=1)), 990)

    def test_owed_units_are_collected_later_without_a_second_charge(self):
        stock = Stock()
        bag = self.bag(units=40, owed=16)
        first = self.shelf.collect(bag.ref, BORN, False, MONDAY)
        self.assertEqual((first.units, first.owed, first.charge_cents), (40, 16, 990))
        with self.assertRaisesRegex(NotHandedOver, "16 units"):
            self.shelf.collect(bag.ref, BORN, False, MONDAY)

        stock.receive("sertraline 50mg", 100, EXPIRES)
        tuesday = MONDAY + timedelta(days=1)
        self.assertEqual(Counter(Register(), stock, self.shelf).fill_owed(tuesday), [bag])
        second = self.shelf.collect(bag.ref, BORN, False, tuesday)
        self.assertEqual((second.units, second.owed, second.charge_cents), (16, 0, 0))
        self.assertEqual(stock.on_hand("sertraline 50mg", tuesday), 84)
        self.assertEqual(self.shelf.bags(), [])

    def test_a_delivery_goes_to_the_oldest_bag_first(self):
        stock = Stock()
        older, newer = self.bag(units=40, owed=16), self.bag(units=30, owed=26)
        self.bag()
        self.bag(units=50, owed=6)
        stock.receive("sertraline 50mg", 20, EXPIRES)
        self.assertEqual(Counter(Register(), stock, self.shelf).fill_owed(MONDAY), [older, newer])
        self.assertEqual((older.owed, newer.owed), (0, 22))
        self.assertEqual(newer.units, 34)


class PutBackTest(unittest.TestCase):
    def setUp(self):
        self.stock = Stock()
        self.shelf = Shelf()

    def test_uncollected_bag_is_put_back_after_fourteen_days(self):
        rx = prescription(supplies=6, supplied=[MONDAY])
        bag = self.shelf.add(rx, [Pack(56, EXPIRES)], 0, MONDAY)
        self.assertEqual(self.shelf.put_back_uncollected(self.stock, MONDAY + timedelta(days=14)), [])
        later = MONDAY + timedelta(days=15)
        self.assertEqual(self.shelf.put_back_uncollected(self.stock, later), [bag])
        self.assertEqual(self.shelf.bags(), [])
        self.assertEqual(self.stock.on_hand("sertraline 50mg", later), 56)

    def test_part_collected_bag_is_kept(self):
        rx = prescription(supplied=[MONDAY])
        bag = self.shelf.add(rx, [Pack(40, EXPIRES)], 16, MONDAY)
        self.shelf.collect(bag.ref, BORN, False, MONDAY)
        self.assertEqual(self.shelf.put_back_uncollected(self.stock, MONDAY + timedelta(days=30)), [])
        self.assertEqual(self.shelf.bags(), [bag])
