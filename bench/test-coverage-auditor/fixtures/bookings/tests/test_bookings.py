import unittest

from bookings.book import Book, Full
from bookings.confirmations import Confirmations


class BookTest(unittest.TestCase):
    def test_reserve(self):
        book = Book(seats=20)
        booking = book.reserve("2026-12-24 19:00", " Ada Lovelace ", "Ada@Example.com ", 4)
        self.assertEqual(booking["guest"], "Ada Lovelace")
        self.assertEqual(booking["email"], "ada@example.com")
        self.assertEqual(booking["deposit_cents"], 0)
        self.assertEqual(book.seats_left("2026-12-24 19:00"), 16)
        self.assertEqual(book.seats_left("2026-12-24 21:00"), 20)

    def test_full_slot_is_refused(self):
        book = Book(seats=5)
        book.reserve("2026-12-24 19:00", "Ada", "ada@example.com", 4)
        with self.assertRaises(Full):
            book.reserve("2026-12-24 19:00", "Bob", "bob@example.com", 2)


class ConfirmationsTest(unittest.TestCase):
    def test_confirm_sends_the_booking(self):
        sent = []
        confirmations = Confirmations(lambda to, text: sent.append((to, text)))
        booking = {"guest": "Ada", "email": "ada@example.com", "party": 4, "slot": "2026-12-24 19:00"}
        self.assertEqual(confirmations.confirm(booking), 0)
        self.assertEqual(sent, [("ada@example.com",
                                 "Ada, your table for 4 is booked for 2026-12-24 19:00.")])
