import json
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from datetime import date, datetime
from io import StringIO
from pathlib import Path

from florist import app, orders, pricing, reminders, slots, store, storefront, workshop
from florist.models import Customer, Occasion

MONDAY = date(2026, 6, 8)
TUESDAY = date(2026, 6, 9)


def shop_with(**customer):
    shop = store.Store()
    shop.customers[1] = Customer(1, "Nell", "nell@example.com", **customer)
    return shop


def order_for(shop, day=TUESDAY, slot="afternoon", basket=None, **details):
    return orders.place(
        shop, shop.customers[1], basket or {"meadow": 1}, "BS3 4QT", "2 North Street",
        day, slot, datetime(2026, 6, 6, 9), **details,
    )


class PricingTest(unittest.TestCase):
    def test_total_adds_the_area_fee(self):
        self.assertEqual(pricing.total(Customer(1, "Nell", ""), {"meadow": 1}, "bs3 4qt"), 30_95)

    def test_regular_customer_pays_ten_percent_less(self):
        regular = Customer(1, "Nell", "", orders_delivered=5)
        self.assertEqual(pricing.total(regular, {"grand": 1}, "BS1 4DJ"), 67_50)

    def test_area_that_is_not_served(self):
        with self.assertRaises(pricing.NotServed):
            pricing.total(Customer(1, "Nell", ""), {"meadow": 1}, "EH1 1AA")


class SlotTest(unittest.TestCase):
    def test_same_day_closing(self):
        self.assertEqual(slots.open_slots(MONDAY, datetime(2026, 6, 8, 13, 30), Counter()), ["evening"])
        self.assertEqual(slots.open_slots(MONDAY, datetime(2026, 6, 8, 14), Counter()), [])
        self.assertEqual(slots.open_slots(date(2026, 6, 13), datetime(2026, 6, 13, 11), Counter()), [])

    def test_sunday_and_full_van(self):
        now = datetime(2026, 6, 6, 9)
        self.assertEqual(slots.open_slots(date(2026, 6, 7), now, Counter()), [])
        self.assertEqual(slots.open_slots(MONDAY, now, Counter(morning=12)), ["afternoon", "evening"])


class OrderTest(unittest.TestCase):
    def test_move(self):
        shop = shop_with()
        order = order_for(shop)
        orders.move(shop, order, date(2026, 6, 10), "morning", datetime(2026, 6, 8, 9))
        self.assertEqual((order.day, order.slot), (date(2026, 6, 10), "morning"))
        with self.assertRaises(slots.SlotUnavailable):
            orders.move(shop, order, date(2026, 6, 14), "morning", datetime(2026, 6, 8, 9))

    def test_cancel(self):
        shop = shop_with()
        early, late = order_for(shop), order_for(shop)
        orders.cancel(early, datetime(2026, 6, 8, 13))
        orders.cancel(late, datetime(2026, 6, 9, 9))
        self.assertEqual((early.refunded, late.refunded), (30_95, 15_48))

    def test_damage_claim(self):
        shop = shop_with()
        order = order_for(shop)
        orders.mark_delivered(order, shop.customers[1], datetime(2026, 6, 9, 14))
        with self.assertRaises(orders.OrderError):
            orders.claim_damage(order, datetime(2026, 6, 10, 14, 1))
        orders.claim_damage(order, datetime(2026, 6, 10, 14))
        self.assertEqual(order.refunded, order.paid)

    def test_texts_are_cleaned(self):
        order = order_for(shop_with(), card_message=" With  love\nNell ", driver_note="Blue door\nring  twice")
        self.assertEqual(order.card_message, "With love\nNell")
        self.assertEqual(order.driver_note, "Blue door ring twice")


class ReminderTest(unittest.TestCase):
    def test_each_occasion_is_sent_once_a_year(self):
        customer = Customer(1, "Nell", "nell@example.com", occasions=[Occasion("Mum's birthday", 6, 16)])
        self.assertEqual(list(reminders.take_due([customer], date(2026, 6, 5))), [])
        [(address, text)] = reminders.take_due([customer], MONDAY)
        self.assertEqual(address, "nell@example.com")
        self.assertIn("Mum's birthday is on Tuesday 16 June", text)
        self.assertEqual(list(reminders.take_due([customer], TUESDAY)), [])

    def test_leap_day(self):
        self.assertEqual(reminders.next_date(Occasion("Wedding", 2, 29), date(2027, 1, 5)), date(2027, 2, 28))


class PagesTest(unittest.TestCase):
    def test_basket_page(self):
        page = storefront.basket_page(Customer(1, "Nell", ""), {"meadow": 1})
        self.assertIn("Flowers £26.00", page)
        self.assertIn("Spend £24.00 more", page)

    def test_slot_picker_starts_with_the_first_open_day(self):
        self.assertTrue(storefront.slot_picker(store.Store(), datetime(2026, 6, 13, 12)).startswith("2026-06-15"))

    def test_workshop(self):
        order = order_for(shop_with(), basket={"dozen": 1}, ribbon="ivory", driver_note="blue door")
        self.assertEqual(workshop.stems_to_buy([order]), {"eucalyptus": 4, "red rose": 14})
        self.assertIn("Ribbon: ivory", workshop.worksheet(order))
        self.assertEqual(workshop.run_sheet([order]),
                         "afternoon BS3  1001  2 North Street, BS3 4QT  (blue door)")


class AppTest(unittest.TestCase):
    def run_command(self, path, now, *argv):
        with redirect_stdout(StringIO()) as printed:
            self.assertEqual(app.main([str(path), *argv], now), 0)
        return printed.getvalue()

    def test_an_order_from_checkout_to_the_papers(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "shop.json"
            path.write_text(json.dumps({"customers": [{"id": 1, "name": "Nell", "email": "n@example.com",
                                                       "orders_delivered": 0, "occasions": []}], "orders": []}))
            text = self.run_command(path, datetime(2026, 6, 6, 9), "place", "1", "2026-06-09", "morning",
                                    "BS3 4QT", "2 North Street", "meadow=2", "--card", "For you")
            self.assertIn("Dear Nell", text)
            self.assertIn("You paid £52.00", text)
            papers = self.run_command(path, datetime(2026, 6, 9, 7), "papers")
            self.assertIn("18 daisy", papers)
            self.assertIn("For you", papers)
