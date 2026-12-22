import unittest
from datetime import datetime

from kiosk.checkout import CannotPay, CardDeclined, Till
from kiosk.discounts import LoyaltyCard
from kiosk.menu import ITEMS, Menu
from kiosk.order import Order
from kiosk.receipts import receipt, takings

MORNING = datetime(2026, 10, 5, 8, 30)
NOON = datetime(2026, 10, 5, 12, 0)


class KioskCase(unittest.TestCase):
    def setUp(self):
        self.menu = Menu(ITEMS)
        self.charged = []
        self.till = Till(self.menu, self.charged.append)

    def order(self, *choices):
        order = Order(self.menu)
        for choice in choices:
            order.add(*choice)
        return order

    def pay(self, *choices, now=NOON, **who):
        return self.till.pay(self.order(*choices), now, **who)


class PayTest(KioskCase):
    def test_customer_is_charged_the_total(self):
        sale = self.pay(("Latte", "large"), ("Toastie",))
        self.assertEqual(self.charged, [1140])
        self.assertEqual(sale.total_cents, 1140)
        self.assertIsNone(sale.discount)

    def test_orders_are_numbered_through_the_day(self):
        self.assertEqual([self.pay(("Toastie",)).number for _ in range(3)], [1, 2, 3])

    def test_empty_order_cannot_be_paid(self):
        with self.assertRaisesRegex(CannotPay, "empty"):
            self.pay()
        self.assertEqual(self.charged, [])

    def test_item_that_sold_out_meanwhile_is_refused_by_name(self):
        order = self.order(("Toastie",), ("Croissant",))
        self.menu.mark_sold_out("Croissant")
        with self.assertRaisesRegex(CannotPay, "sold out of Croissant"):
            self.till.pay(order, NOON)
        self.assertEqual((self.charged, self.till.sales), ([], []))
        order.set_quantity(order.lines[1], 0)
        self.assertEqual(self.till.pay(order, NOON).total_cents, 690)

    def test_declined_card_leaves_the_order_open(self):
        answers = [CardDeclined(), None]

        def terminal(cents):
            answer = answers.pop(0)
            if answer:
                raise answer
            self.charged.append(cents)

        till = Till(self.menu, terminal)
        card = LoyaltyCard(stamps=4)
        order = self.order(("Tea", "small"))
        with self.assertRaisesRegex(CannotPay, "declined"):
            till.pay(order, NOON, card)
        self.assertEqual((till.sales, card.stamps), ([], 4))

        self.assertEqual(till.pay(order, NOON, card).number, 1)
        self.assertEqual((self.charged, card.stamps), ([250], 5))

    def test_breakfast_deal_is_for_each_hot_drink_with_a_pastry(self):
        two_pairs = [("Tea", "small", (), 2), ("Croissant", "regular", (), 3)]
        sale = self.pay(*two_pairs, now=MORNING)
        self.assertEqual((sale.discount.label, sale.discount.cents), ("Breakfast deal", 300))
        self.assertEqual(self.charged, [500 + 930 - 300])
        self.assertIsNone(self.pay(("Lemonade",), ("Croissant",), now=MORNING).discount)
        self.assertIsNone(self.pay(("Tea", "small"), ("Toastie",), now=MORNING).discount)

    def test_breakfast_deal_ends_at_eleven(self):
        breakfast = [("Tea", "small"), ("Croissant",)]
        self.assertEqual(self.pay(*breakfast, now=datetime(2026, 10, 5, 10, 59)).total_cents, 410)
        self.assertEqual(self.pay(*breakfast, now=datetime(2026, 10, 5, 11, 0)).total_cents, 560)

    def test_full_card_makes_the_dearest_drink_free(self):
        card = LoyaltyCard(stamps=9)
        sale = self.pay(("Tea", "small"), ("Latte", "large", ("oat milk",), 2), ("Toastie",), card=card)
        self.assertEqual((sale.discount.label, sale.discount.cents), ("Free drink", 510))
        self.assertEqual(self.charged, [250 + 510 + 690])
        self.assertEqual(card.stamps, 0)

    def test_free_drink_alone_needs_no_payment(self):
        sale = self.pay(("Lemonade",), card=LoyaltyCard(stamps=9))
        self.assertEqual((sale.total_cents, sale.number, self.charged), (0, 1, []))

    def test_each_order_with_a_drink_earns_one_stamp(self):
        card = LoyaltyCard()
        self.pay(("Tea", "small", (), 3), card=card)
        self.assertEqual(card.stamps, 1)
        self.pay(("Toastie",), card=card)
        self.assertEqual(card.stamps, 1)
        self.pay(("Tea", "small"), ("Croissant",), now=MORNING, card=card)
        self.assertEqual(card.stamps, 2)
        self.pay(("Lemonade",), card=card)
        self.assertEqual(card.stamps, 3)
        for _ in range(6):
            self.assertIsNone(self.pay(("Tea", "small"), card=card).discount)
        self.assertEqual(self.pay(("Tea", "small"), card=card).total_cents, 0)

    def test_full_card_waits_for_an_order_with_a_drink(self):
        card = LoyaltyCard(stamps=9)
        self.assertIsNone(self.pay(("Toastie",), card=card).discount)
        self.assertEqual(card.stamps, 9)

    def test_staff_get_a_fifth_off(self):
        sale = self.pay(("Toastie",), ("Lemonade",), is_staff=True)
        self.assertEqual((sale.discount.label, sale.discount.cents), ("Staff", 206))
        self.assertEqual(sale.total_cents, 824)

    def test_only_the_largest_discount_is_given(self):
        breakfast = [("Tea", "small"), ("Croissant",)]
        card = LoyaltyCard(stamps=9)
        self.assertEqual(self.pay(*breakfast, now=MORNING, is_staff=True).total_cents, 410)
        self.assertEqual(self.pay(*breakfast, now=MORNING, is_staff=True, card=card).total_cents, 310)
        lunch = [("Toastie", "regular", (), 4), ("Tea", "small")]
        card = LoyaltyCard(stamps=9)
        sale = self.pay(*lunch, is_staff=True, card=card)
        self.assertEqual((sale.discount.label, sale.total_cents), ("Staff", 2408))
        self.assertEqual(card.stamps, 9)


class PaperTest(KioskCase):
    def test_receipt(self):
        sale = self.pay(("Latte", "large", ("oat milk", "vanilla"), 2), ("Croissant",), now=MORNING)
        self.assertEqual(receipt(sale).splitlines(), [
            "Order 1",
            "2026-10-05 08:30",
            "",
            "2 large Latte              11.20",
            "  + oat milk",
            "  + vanilla",
            "1 Croissant                 3.10",
            "Breakfast deal             -1.50",
            "Total                      12.80",
            "Tax included                0.95",
        ])

    def test_receipt_without_a_discount(self):
        rows = receipt(self.pay(("Toastie",), now=datetime(2026, 10, 5, 14, 5))).splitlines()
        self.assertEqual(rows, [
            "Order 1",
            "2026-10-05 14:05",
            "",
            "1 Toastie                   6.90",
            "Total                       6.90",
            "Tax included                0.51",
        ])

    def test_takings_add_up_the_paid_orders(self):
        self.pay(("Croissant",), ("Tea", "small", (), 2), now=MORNING)
        self.pay(("Toastie",), is_staff=True)
        self.pay(("Toastie",), ("Tea", "large"))
        self.assertEqual(takings(self.till.sales), {
            "orders": 3,
            "total_cents": 660 + 552 + 980,
            "tax_cents": 162,
            "discount_cents": 150 + 138,
            "sold": [("Tea", 3), ("Toastie", 2), ("Croissant", 1)],
        })

    def test_takings_of_a_day_without_orders(self):
        self.assertEqual(takings([]), {"orders": 0, "total_cents": 0, "tax_cents": 0,
                                       "discount_cents": 0, "sold": []})
