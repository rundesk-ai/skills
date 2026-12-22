import unittest
from datetime import date

from pharmacy.ordering import evening_order
from pharmacy.shelf import Shelf
from pharmacy.stock import Pack, Stock
from tests.builders import MONDAY

APRIL = date(2026, 4, 30)
AUGUST = date(2026, 8, 31)
JANUARY = date(2026, 1, 31)


class StockTest(unittest.TestCase):
    def setUp(self):
        self.stock = Stock()

    def test_soonest_expiry_goes_first(self):
        self.stock.receive("ramipril 5mg", 28, AUGUST)
        self.stock.receive("ramipril 5mg", 28, APRIL)
        self.assertEqual(self.stock.take("ramipril 5mg", 40, MONDAY), [Pack(28, APRIL), Pack(12, AUGUST)])
        self.assertEqual(self.stock.on_hand("ramipril 5mg", MONDAY), 16)

    def test_short_shelf_gives_what_there_is(self):
        self.stock.receive("ramipril 5mg", 20, AUGUST)
        self.assertEqual(self.stock.take("ramipril 5mg", 28, MONDAY), [Pack(20, AUGUST)])
        self.assertEqual(self.stock.on_hand("ramipril 5mg", MONDAY), 0)

    def test_nothing_on_the_shelf(self):
        self.assertEqual(self.stock.take("ramipril 5mg", 28, MONDAY), [])

    def test_expired_packs_are_not_taken_or_counted(self):
        self.stock.receive("ramipril 5mg", 28, JANUARY)
        self.stock.receive("ramipril 5mg", 28, AUGUST)
        self.assertEqual(self.stock.on_hand("ramipril 5mg", MONDAY), 28)
        self.assertEqual(self.stock.take("ramipril 5mg", 56, MONDAY), [Pack(28, AUGUST)])

    def test_pack_can_be_used_on_its_expiry_date(self):
        self.stock.receive("ramipril 5mg", 28, MONDAY)
        self.assertEqual(self.stock.take("ramipril 5mg", 28, MONDAY), [Pack(28, MONDAY)])

    def test_same_expiry_is_one_pack(self):
        self.stock.receive("ramipril 5mg", 28, AUGUST)
        self.stock.receive("ramipril 5mg", 28, AUGUST)
        self.assertEqual(self.stock.take("ramipril 5mg", 56, MONDAY), [Pack(56, AUGUST)])

    def test_expired_packs_are_removed(self):
        self.stock.receive("ramipril 5mg", 28, JANUARY)
        self.stock.receive("ramipril 5mg", 14, MONDAY)
        self.stock.receive("cetirizine 10mg", 30, AUGUST)
        self.assertEqual(self.stock.remove_expired(MONDAY), {"ramipril 5mg": 28})
        self.assertEqual(self.stock.remove_expired(MONDAY), {})
        self.assertEqual(self.stock.on_hand("ramipril 5mg", MONDAY), 14)


class EveningOrderTest(unittest.TestCase):
    def test_order_fills_each_medicine_to_its_level(self):
        stock = Stock()
        stock.receive("ramipril 5mg", 28, AUGUST)
        stock.receive("cetirizine 10mg", 90, AUGUST)
        levels = {"ramipril 5mg": 112, "cetirizine 10mg": 90, "sertraline 50mg": 56}
        self.assertEqual(evening_order(levels, stock, Shelf(), MONDAY),
                         {"ramipril 5mg": 84, "sertraline 50mg": 56})

    def test_expired_packs_are_reordered(self):
        stock = Stock()
        stock.receive("ramipril 5mg", 112, JANUARY)
        self.assertEqual(evening_order({"ramipril 5mg": 112}, stock, Shelf(), MONDAY),
                         {"ramipril 5mg": 112})
