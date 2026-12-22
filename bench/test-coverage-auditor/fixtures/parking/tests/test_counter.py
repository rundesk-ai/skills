import unittest
from datetime import date

from parking.errors import CardDeclined, NotAllowed, NotFound
from parking.permits import Permits
from tests.cards import FakeCards


class PermitCounterTest(unittest.TestCase):
    def setUp(self):
        self.cards = FakeCards()
        self.permits = Permits(self.cards)

    def test_a_permit_runs_for_a_year_from_today(self):
        permit = self.permits.issue("4 Mill Lane", "kd 21-abc", "A", date(2026, 3, 10))
        self.assertEqual(permit.plate, "KD21ABC")
        self.assertEqual((permit.starts, permit.ends), (date(2026, 3, 10), date(2027, 3, 9)))
        self.assertEqual(self.cards.charges, [6000])

    def test_a_permit_covers_its_car_in_its_zone(self):
        self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.assertTrue(self.permits.covers("kd21 abc", "A", date(2026, 3, 10)))
        self.assertTrue(self.permits.covers("KD21ABC", "A", date(2027, 3, 9)))
        self.assertFalse(self.permits.covers("KD21ABC", "B", date(2026, 3, 10)))
        self.assertFalse(self.permits.covers("KD21ABD", "A", date(2026, 3, 10)))
        self.assertFalse(self.permits.covers("KD21ABC", "A", date(2026, 3, 9)))

    def test_a_second_permit_costs_more_and_a_third_is_refused(self):
        self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.permits.issue("4  mill lane", "KD55XYZ", "A", date(2026, 4, 1))
        self.assertEqual(self.cards.charges, [6000, 12000])
        with self.assertRaises(NotAllowed):
            self.permits.issue("4 Mill Lane", "KD70QRS", "A", date(2026, 5, 1))
        self.permits.issue("6 Mill Lane", "KD70QRS", "A", date(2026, 5, 1))
        self.assertEqual(self.cards.charges, [6000, 12000, 6000])

    def test_a_household_can_buy_again_after_a_permit_ends(self):
        self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.permits.issue("4 Mill Lane", "KD70QRS", "A", date(2027, 3, 10))
        self.assertEqual(self.cards.charges, [6000, 6000])

    def test_a_declined_card_buys_no_permit(self):
        self.cards.declining = True
        with self.assertRaises(CardDeclined):
            self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.assertFalse(self.permits.covers("KD21ABC", "A", date(2026, 3, 10)))

    def test_renewing_before_the_end(self):
        permit = self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.permits.renew(permit.number, date(2027, 2, 20))
        self.assertEqual(self.cards.charges, [6000, 6000])
        self.assertTrue(self.permits.covers("KD21ABC", "A", date(2027, 2, 20)))
        self.assertTrue(self.permits.covers("KD21ABC", "A", date(2027, 3, 10)))

    def test_a_second_permit_renews_at_its_own_price(self):
        self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        second = self.permits.issue("4 Mill Lane", "KD55XYZ", "A", date(2026, 3, 10))
        self.permits.renew(second.number, date(2027, 3, 9))
        self.assertEqual(self.cards.charges, [6000, 12000, 12000])

    def test_renewing_outside_the_last_month_is_refused(self):
        permit = self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        for day in (date(2027, 2, 6), date(2027, 3, 10)):
            with self.subTest(day=day), self.assertRaises(NotAllowed):
                self.permits.renew(permit.number, day)
        self.assertEqual(self.cards.charges, [6000])
        self.permits.renew(permit.number, date(2027, 2, 7))

    def test_a_declined_renewal_leaves_the_permit_as_it_was(self):
        permit = self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.cards.declining = True
        with self.assertRaises(CardDeclined):
            self.permits.renew(permit.number, date(2027, 3, 1))
        self.assertFalse(self.permits.covers("KD21ABC", "A", date(2027, 3, 10)))

    def test_changing_car_moves_the_permit(self):
        permit = self.permits.issue("4 Mill Lane", "KD21ABC", "A", date(2026, 3, 10))
        self.permits.change_car(permit.number, "kd55 xyz")
        self.assertTrue(self.permits.covers("KD55XYZ", "A", date(2026, 3, 11)))
        self.assertFalse(self.permits.covers("KD21ABC", "A", date(2026, 3, 11)))

    def test_an_unknown_permit_is_reported(self):
        with self.assertRaises(NotFound):
            self.permits.renew(9, date(2026, 3, 10))
