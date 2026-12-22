import logging
import unittest

from warehouse import clock, nightly, receiving, reorder, stock, summary

from .helpers import NIGHT, NOON, FakeSupplier, line, open_db, put

AT = clock.stamp(NIGHT)


class NightlyTest(unittest.TestCase):
    def setUp(self):
        logging.disable(logging.WARNING)
        self.addCleanup(logging.disable, logging.NOTSET)
        self.conn = open_db(self)

    def test_low_product_is_ordered_in_whole_cases(self):
        put(self.conn, "PAN", "A-01", 50)
        self.assertEqual(reorder.place_orders(self.conn, AT), [1])
        supplier = FakeSupplier()
        reorder.send_orders(self.conn, supplier, AT)
        self.assertEqual(supplier.orders, {"po-1": ("PAN", 16)})

    def test_delivery_reaches_the_dock_in_units_once(self):
        put(self.conn, "PAN", "A-01", 50)
        reorder.place_orders(self.conn, AT)
        supplier = FakeSupplier({"2026-01-20": [line("d1", 1, 10)], "2026-01-21": [line("d1", 1, 10),
                                                                                   line("d2", 1, 6)]})
        self.assertEqual(receiving.receive_deliveries(self.conn, supplier, "2026-01-20", AT), 10)
        self.assertEqual(receiving.receive_deliveries(self.conn, supplier, "2026-01-21", AT), 6)
        self.assertEqual(stock.on_hand(self.conn, "PAN", "DOCK"), 192)
        self.assertEqual(reorder.on_order(self.conn, "PAN"), 0)

    def test_days_the_supplier_was_down_are_made_up(self):
        put(self.conn, "PAN", "A-01", 50)
        reorder.place_orders(self.conn, AT)
        supplier = FakeSupplier({"2026-01-19": [line("d1", 1, 10)]})
        receiving.receive_deliveries(self.conn, supplier, "2026-01-18", AT)
        self.assertEqual(receiving.receive_deliveries(self.conn, supplier, "2026-01-21", AT), 10)

    def test_summary_goes_out_when_the_supplier_is_down(self):
        put(self.conn, "PAN", "A-01", 50)
        supplier = FakeSupplier()
        supplier.down = True
        text = nightly.run(self.conn, supplier, NIGHT)
        self.assertIn("Warehouse summary for 2026-01-14", text)
        self.assertIn("Sold out: Paring knife (KNIFE), 0 cases coming", text)
        supplier.down = False
        reorder.send_orders(self.conn, supplier, AT)
        self.assertEqual(supplier.orders, {"po-1": ("PAN", 16)})

    def test_summary_charges_for_the_units_shipped(self):
        put(self.conn, "PAN", "A-01", 100)
        stock.ship(self.conn, "S-1", [{"sku": "PAN", "location": "A-01", "units": 20}], NOON)
        figures = summary.daily(self.conn, NIGHT)
        self.assertEqual((figures["shipped_units"], figures["handling_cents"]), (20, 800))

    def test_handling_is_cheaper_above_three_thousand_units(self):
        self.assertEqual(summary.handling_fee(3000), 120000)
        self.assertEqual(summary.handling_fee(3100), 122500)

    def test_a_day_starts_at_midnight_in_denver(self):
        self.assertEqual(clock.bounds("2026-03-08"),
                         ("2026-03-08T07:00:00Z", "2026-03-09T06:00:00Z"))
