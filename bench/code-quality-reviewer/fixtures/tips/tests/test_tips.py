import unittest

from tips import night, split


class SplitTest(unittest.TestCase):
    def test_evenly(self):
        self.assertEqual(split.evenly(900, ["ana", "ben", "cy"]), {"ana": 300, "ben": 300, "cy": 300})

    def test_by_minutes(self):
        self.assertEqual(split.by_minutes(1200, {"ana": 300, "ben": 180, "cy": 120}),
                         {"ana": 600, "ben": 360, "cy": 240})

    def test_by_minutes_gives_the_left_over_cent_to_the_longest_shift(self):
        self.assertEqual(split.by_minutes(1000, {"ana": 240, "ben": 240, "cy": 240}),
                         {"ana": 334, "ben": 333, "cy": 333})


class NightTest(unittest.TestCase):
    def test_lunch_is_even_and_dinner_is_by_minutes(self):
        minutes = {"ana": 300, "ben": 100}
        self.assertEqual([line["tip_cents"] for line in night.close_shift("lunch", 800, minutes)], [400, 400])
        self.assertEqual(night.close_shift("dinner", 800, minutes),
                         [{"staff_id": "ana", "shift": "dinner", "tip_cents": 600},
                          {"staff_id": "ben", "shift": "dinner", "tip_cents": 200}])

    def test_bad_input_is_refused(self):
        for shift, pot_cents in (("brunch", 100), ("lunch", -1)):
            with self.assertRaises(ValueError):
                night.close_shift(shift, pot_cents, {"ana": 60})
