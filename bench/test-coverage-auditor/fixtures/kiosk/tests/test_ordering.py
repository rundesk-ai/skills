import unittest

from kiosk.menu import COLD_DRINK, HOT_DRINK, ITEMS, PASTRY, Menu
from kiosk.options import NotAllowed
from kiosk.order import Order


class OrderTest(unittest.TestCase):
    def setUp(self):
        self.menu = Menu(ITEMS)
        self.order = Order(self.menu)

    def test_size_and_options_set_the_price(self):
        line = self.order.add("Latte", "large", ("oat milk", "vanilla", "extra shot"))
        self.assertEqual(line.unit_cents, 450 + 60 + 50 + 90)
        self.assertEqual(self.order.add("Latte", "small", ("whole milk",)).unit_cents, 380)
        self.assertEqual(self.order.add("Iced coffee", options=("almond milk",)).unit_cents, 490)

    def test_subtotal_counts_every_line_and_quantity(self):
        self.order.add("Tea", "small", quantity=2)
        self.order.add("Croissant", quantity=3)
        self.assertEqual(self.order.subtotal_cents, 2 * 250 + 3 * 310)

    def test_same_choice_again_adds_to_its_line(self):
        self.order.add("Latte", "small", ("oat milk",))
        self.order.add("Latte", "small", ("oat milk",), quantity=2)
        self.assertEqual([line.quantity for line in self.order.lines], [3])

    def test_different_choice_is_its_own_line(self):
        self.order.add("Latte", "small", ("oat milk",))
        self.order.add("Latte", "small")
        self.order.add("Latte", "large", ("oat milk",))
        self.assertEqual([line.cents for line in self.order.lines], [440, 380, 510])

    def test_quantity_can_be_changed(self):
        line = self.order.add("Tea", "small", quantity=2)
        self.order.set_quantity(line, 5)
        self.assertEqual(self.order.subtotal_cents, 1250)

    def test_quantity_of_none_takes_the_line_off(self):
        tea = self.order.add("Tea", "small")
        croissant = self.order.add("Croissant")
        self.order.set_quantity(tea, 0)
        self.assertEqual(self.order.lines, [croissant])

    def test_only_one_milk(self):
        with self.assertRaisesRegex(NotAllowed, "one milk"):
            self.order.add("Latte", "small", ("whole milk", "oat milk"))
        self.assertEqual(self.order.lines, [])

    def test_up_to_three_syrups(self):
        three = ("vanilla", "caramel", "hazelnut")
        self.assertEqual(self.order.add("Latte", "small", three).unit_cents, 530)
        with self.assertRaisesRegex(NotAllowed, "at most 3 syrups"):
            self.order.add("Latte", "small", three + ("vanilla",))

    def test_food_has_no_options(self):
        with self.assertRaisesRegex(NotAllowed, "Croissant has no options"):
            self.order.add("Croissant", options=("vanilla",))

    def test_screen_leaves_out_what_has_sold_out(self):
        def names(kind):
            return [item.name for item in self.menu.on_sale(kind)]

        self.menu.mark_sold_out("Latte")
        self.assertEqual(names(HOT_DRINK), ["Americano", "Tea"])
        self.assertEqual(names(PASTRY), ["Croissant", "Cinnamon roll"])
        self.assertEqual(names(COLD_DRINK), ["Iced coffee", "Lemonade"])
        self.menu.mark_back_on_sale("Latte")
        self.assertEqual(names(HOT_DRINK), ["Americano", "Latte", "Tea"])
