import unittest
from datetime import datetime

from parking.errors import CardDeclined, NotAllowed, NotFound
from parking.fines import Fines
from parking.patrol import Patrol
from parking.permits import Permits
from parking.tickets import Tickets
from tests.cards import FakeCards


def tuesday(hour, minute=0):
    return datetime(2026, 3, 10, hour, minute)


def sunday(hour, minute=0):
    return datetime(2026, 3, 15, hour, minute)


class TicketTest(unittest.TestCase):
    def setUp(self):
        self.cards = FakeCards()
        self.tickets = Tickets(self.cards)

    def test_a_ticket_is_charged_by_the_half_hour(self):
        self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        self.tickets.buy("KD21ABC", "A", tuesday(12), tuesday(13, 10))
        self.tickets.buy("KD21ABC", "B", tuesday(14), tuesday(16))
        self.tickets.buy("KD21ABC", "C", tuesday(17), tuesday(17, 30))
        self.assertEqual(self.cards.charges, [240, 360, 320, 50])

    def test_a_long_stay(self):
        ticket = self.tickets.buy("KD21ABC", "A", tuesday(9), tuesday(15))
        self.assertEqual(ticket.paid_cents, 1440)
        self.assertEqual(self.cards.charges, [1440])

    def test_only_the_charged_hours_cost_money(self):
        self.tickets.buy("KD21ABC", "A", tuesday(7), tuesday(9))
        self.tickets.buy("KD21ABC", "A", tuesday(19), tuesday(22))
        self.assertEqual(self.cards.charges, [240, 240])

    def test_evenings_and_sundays_are_free(self):
        self.tickets.buy("KD21ABC", "A", tuesday(20, 30), tuesday(22))
        self.tickets.buy("KD21ABC", "A", sunday(10), sunday(12))
        self.assertEqual(self.cards.charges, [])

    def test_extending_charges_the_difference(self):
        ticket = self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11, 10))
        self.tickets.extend(ticket.number, tuesday(12))
        self.tickets.extend(ticket.number, tuesday(12, 30))
        self.assertEqual(self.cards.charges, [360, 120, 120])
        self.assertTrue(self.tickets.covers("KD21ABC", "A", tuesday(12, 30)))

    def test_extending_inside_the_paid_half_hour_is_free(self):
        ticket = self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(10, 40))
        self.tickets.extend(ticket.number, tuesday(10, 55))
        self.assertEqual(self.cards.charges, [240])

    def test_times_that_make_no_sense_are_refused(self):
        with self.assertRaises(NotAllowed):
            self.tickets.buy("KD21ABC", "A", tuesday(11), tuesday(10))
        with self.assertRaises(NotAllowed):
            self.tickets.buy("KD21ABC", "A", tuesday(18), datetime(2026, 3, 11, 9))
        ticket = self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        with self.assertRaises(NotAllowed):
            self.tickets.extend(ticket.number, tuesday(10, 30))
        with self.assertRaises(NotAllowed):
            self.tickets.extend(ticket.number, datetime(2026, 3, 11, 9))
        with self.assertRaises(NotFound):
            self.tickets.extend(8, tuesday(12))

    def test_a_declined_card_buys_no_parking(self):
        ticket = self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        self.cards.declining = True
        with self.assertRaises(CardDeclined):
            self.tickets.buy("KD55XYZ", "A", tuesday(10), tuesday(11))
        with self.assertRaises(CardDeclined):
            self.tickets.extend(ticket.number, tuesday(13))
        self.assertFalse(self.tickets.covers("KD55XYZ", "A", tuesday(10, 30)))
        self.assertFalse(self.tickets.covers("KD21ABC", "A", tuesday(12)))


class PatrolTest(unittest.TestCase):
    def setUp(self):
        cards = FakeCards()
        self.permits, self.tickets, self.fines = Permits(cards), Tickets(cards), Fines(cards)
        self.patrol = Patrol(self.permits, self.tickets, self.fines)

    def test_a_car_with_nothing_is_fined_once_a_day(self):
        fine = self.patrol.check("kd21 abc", "A", tuesday(10))
        self.assertEqual((fine.plate, fine.zone, fine.offense), ("KD21ABC", "A", "no ticket"))
        self.assertIsNone(self.patrol.check("kd21 abc", "A", tuesday(15)))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "B", tuesday(16)))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "A", datetime(2026, 3, 11, 10)))
        self.assertIsNotNone(self.patrol.check("KD55XYZ", "A", tuesday(10)))

    def test_a_ticket_holds_until_ten_minutes_after_its_end(self):
        self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        self.assertIsNone(self.patrol.check("kd21-abc", "A", tuesday(10, 30)))
        self.assertIsNone(self.patrol.check("KD21ABC", "A", tuesday(11, 10)))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "A", tuesday(11, 11)))

    def test_a_ticket_is_for_one_car_in_one_zone(self):
        self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "B", tuesday(10, 30)))
        self.assertIsNotNone(self.patrol.check("KD55XYZ", "A", tuesday(10, 30)))
        self.tickets.buy("KD70QRS", "A", tuesday(14), tuesday(15))
        self.assertIsNotNone(self.patrol.check("KD70QRS", "A", tuesday(12)))

    def test_a_resident_is_not_fined_until_the_permit_ends(self):
        self.permits.issue("4 Mill Lane", "KD21ABC", "A", tuesday(9).date())
        self.assertIsNone(self.patrol.check("KD21ABC", "A", tuesday(10)))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "A", datetime(2027, 3, 10, 10)))

    def test_nobody_is_fined_when_parking_is_free(self):
        for when in (tuesday(7, 59), tuesday(20), sunday(11)):
            with self.subTest(when=when):
                self.assertIsNone(self.patrol.check("KD21ABC", "A", when))
        self.assertIsNotNone(self.patrol.check("KD21ABC", "A", tuesday(8)))

    def test_a_reserved_bay_is_fined_whatever_was_paid(self):
        self.tickets.buy("KD21ABC", "A", tuesday(10), tuesday(11))
        fine = self.patrol.bay("KD21ABC", "A", "disabled bay", tuesday(10, 30))
        self.assertEqual((fine.offense, fine.issued), ("disabled bay", tuesday(10).date()))
