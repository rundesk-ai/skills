import unittest
from datetime import date

from parking.appeals import Appeals
from parking.errors import CardDeclined, NotAllowed, NotFound
from parking.fines import Fines, amount_due
from parking.notices import notice
from parking.report import month_end
from tests.cards import FakeCards

ISSUED = date(2026, 3, 10)


class FineTest(unittest.TestCase):
    def setUp(self):
        self.cards = FakeCards()
        self.fines = Fines(self.cards)

    def test_paying_early_costs_half(self):
        fine = self.fines.issue("KD21ABC", "A", "no ticket", ISSUED)
        self.fines.pay(fine.number, date(2026, 3, 24))
        self.assertEqual(self.cards.charges, [3000])
        self.assertEqual((fine.status, fine.paid_cents), ("paid", 3000))
        self.assertEqual(amount_due(fine, date(2026, 3, 25)), 0)

    def test_paying_after_two_weeks_costs_the_whole_fine(self):
        fine = self.fines.issue("KD21ABC", "A", "loading bay", ISSUED)
        self.fines.pay(fine.number, date(2026, 3, 25))
        self.assertEqual(self.cards.charges, [8000])

    def test_a_fine_is_paid_once(self):
        fine = self.fines.issue("KD21ABC", "A", "no ticket", ISSUED)
        self.fines.pay(fine.number, ISSUED)
        with self.assertRaises(NotAllowed):
            self.fines.pay(fine.number, ISSUED)
        self.assertEqual(self.cards.charges, [3000])

    def test_a_declined_card_is_reported_to_the_driver(self):
        fine = self.fines.issue("KD21ABC", "A", "no ticket", ISSUED)
        self.cards.declining = True
        with self.assertRaises(CardDeclined):
            self.fines.pay(fine.number, date(2026, 3, 12))
        self.assertEqual(self.cards.charges, [])

    def test_an_unknown_fine_is_reported(self):
        with self.assertRaises(NotFound):
            self.fines.pay(12, ISSUED)

    def test_the_notice_gives_each_amount_and_its_last_day(self):
        fine = self.fines.issue("KD21ABC", "A", "disabled bay", ISSUED)
        self.assertEqual(notice(fine).splitlines(), [
            "Fine 1 for KD21ABC: disabled bay, Old Town",
            "$60.00 if paid by 2026-03-24",
            "$120.00 if paid by 2026-04-07",
            "$180.00 after that",
        ])


class AppealTest(unittest.TestCase):
    def setUp(self):
        self.cards = FakeCards()
        self.fines = Fines(self.cards)
        self.appeals = Appeals(self.fines, self.cards)
        self.fine = self.fines.issue("KD21ABC", "A", "no ticket", ISSUED)

    def test_only_the_driver_can_appeal(self):
        with self.assertRaises(NotAllowed):
            self.appeals.open(self.fine.number, "KD55XYZ", "I had a ticket", ISSUED)
        appeal = self.appeals.open(self.fine.number, "kd21 abc", " I had a ticket ", ISSUED)
        self.assertEqual(appeal.reason, "I had a ticket")

    def test_an_appeal_needs_a_reason_and_comes_within_28_days(self):
        with self.assertRaises(NotAllowed):
            self.appeals.open(self.fine.number, "KD21ABC", "  ", ISSUED)
        with self.assertRaises(NotAllowed):
            self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 4, 8))
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 4, 7))

    def test_the_amount_stands_still_while_an_appeal_waits(self):
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 3, 20))
        self.assertEqual(amount_due(self.fine, date(2026, 5, 1)), 3000)

    def test_an_accepted_appeal_cancels_the_fine(self):
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 3, 12))
        appeal = self.appeals.decide(self.fine.number, True, date(2026, 4, 2))
        self.assertTrue(appeal.accepted)
        self.assertEqual(self.fine.status, "canceled")
        self.assertEqual(amount_due(self.fine, date(2026, 4, 2)), 0)
        self.assertEqual(self.cards.refunds, [])
        with self.assertRaises(NotAllowed):
            self.fines.pay(self.fine.number, date(2026, 4, 3))

    def test_an_accepted_appeal_cancels_a_paid_fine(self):
        self.fines.pay(self.fine.number, date(2026, 3, 11))
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 3, 12))
        self.appeals.decide(self.fine.number, True, date(2026, 4, 2))
        self.assertEqual(self.fine.status, "canceled")
        self.assertEqual(amount_due(self.fine, date(2026, 4, 2)), 0)

    def test_a_rejected_appeal_leaves_the_fine_to_pay(self):
        self.appeals.open(self.fine.number, "KD21ABC", "I was only a minute", date(2026, 3, 20))
        appeal = self.appeals.decide(self.fine.number, False, date(2026, 4, 2))
        self.assertFalse(appeal.accepted)
        self.assertEqual(self.fine.status, "open")
        self.assertGreater(amount_due(self.fine, date(2026, 4, 3)), 0)

    def test_a_fine_is_appealed_and_decided_once(self):
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", ISSUED)
        with self.assertRaises(NotAllowed):
            self.appeals.open(self.fine.number, "KD21ABC", "Again", ISSUED)
        self.appeals.decide(self.fine.number, False, date(2026, 3, 12))
        with self.assertRaises(NotAllowed):
            self.appeals.decide(self.fine.number, True, date(2026, 3, 13))
        with self.assertRaises(NotFound):
            self.appeals.decide(7, True, date(2026, 3, 13))

    def test_waiting_appeals_come_oldest_first(self):
        other = self.fines.issue("KD55XYZ", "B", "no ticket", ISSUED)
        third = self.fines.issue("KD70QRS", "B", "no ticket", ISSUED)
        self.appeals.open(third.number, "KD70QRS", "I had a permit", date(2026, 3, 15))
        self.appeals.open(self.fine.number, "KD21ABC", "I had a ticket", date(2026, 3, 11))
        self.appeals.open(other.number, "KD55XYZ", "Meter broken", date(2026, 3, 13))
        self.appeals.decide(other.number, True, date(2026, 3, 16))
        self.assertEqual([a.fine_number for a in self.appeals.waiting()],
                         [self.fine.number, third.number])


class MonthEndTest(unittest.TestCase):
    def test_the_month_counts_issued_collected_and_owed(self):
        fines = Fines(FakeCards())
        old = fines.issue("KD21ABC", "A", "no ticket", date(2026, 2, 2))
        fines.issue("KD55XYZ", "A", "loading bay", date(2026, 2, 27))
        early = fines.issue("KD70QRS", "B", "disabled bay", date(2026, 2, 20))
        paid = fines.issue("KD70QRS", "B", "no ticket", date(2026, 3, 5))
        fines.issue("KD88TUV", "C", "no ticket", date(2026, 3, 28))
        fines.pay(early.number, date(2026, 2, 21))
        fines.pay(paid.number, date(2026, 3, 9))
        self.assertEqual(amount_due(old, date(2026, 3, 2)), 6000)
        self.assertEqual(month_end(fines, date(2026, 3, 31)), {
            "issued": 2,
            "collected_cents": 3000,
            "owed_cents": 9000 + 12000 + 3000,
        })
