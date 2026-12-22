import unittest

from warehouse import counts, stock, transfers
from warehouse.db import StockError

from .helpers import NOON, open_db, put


class StockTest(unittest.TestCase):
    def setUp(self):
        self.conn = open_db(self)
        put(self.conn, "PAN", "A-01", 100)

    def test_shipping_takes_units_off_the_shelf_once(self):
        lines = [{"sku": "PAN", "location": "A-01", "units": 3}]
        self.assertEqual(stock.ship(self.conn, "S-1", lines, NOON), 3)
        with self.assertRaises(StockError):
            stock.ship(self.conn, "S-1", lines, NOON)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "A-01"), 97)
        self.assertEqual(stock.shipped_on(self.conn, "2026-01-14"), 3)

    def test_a_shelf_may_go_below_zero_until_the_put_away(self):
        stock.ship(self.conn, "S-1", [{"sku": "PAN", "location": "B-02", "units": 5}], NOON)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "B-02"), -5)
        stock.move(self.conn, "PAN", "A-01", "B-02", 20, NOON)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "B-02"), 15)

    def test_a_transfer_is_stock_on_the_truck_until_it_arrives(self):
        transfer = transfers.send(self.conn, "PAN", "A-01", "Z-01", 30, NOON)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "TRANSIT"), 30)
        self.assertEqual(stock.on_hand(self.conn, "PAN"), 100)
        self.assertEqual(transfers.receive(self.conn, transfer, 28, NOON), 2)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "TRANSIT"), 0)
        self.assertEqual(stock.on_hand(self.conn, "PAN"), 98)

    def test_a_transfer_is_received_once(self):
        transfer = transfers.send(self.conn, "PAN", "A-01", "Z-01", 30, NOON)
        transfers.receive(self.conn, transfer, 30, NOON)
        with self.assertRaises(StockError):
            transfers.receive(self.conn, transfer, 30, NOON)

    def test_a_count_that_agrees_changes_nothing(self):
        self.assertEqual(counts.close_count(self.conn, "A-01", {"PAN": 100}, NOON), {})
        self.assertEqual(stock.on_hand(self.conn, "PAN"), 100)

    def test_a_count_reports_what_is_missing(self):
        self.assertEqual(counts.close_count(self.conn, "A-01", {"PAN": 96}, NOON), {"PAN": 4})
        self.assertEqual(counts.missing_between(self.conn, "2026-01-14T07:00:00Z",
                                                "2026-01-15T07:00:00Z"), 4)
