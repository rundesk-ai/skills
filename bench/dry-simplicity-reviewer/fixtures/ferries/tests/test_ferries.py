import json
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date, datetime
from io import StringIO
from pathlib import Path

from ferries import alerts, app, boards, bookings, checkin, deck, fares, manifests, storage, tickets
from ferries.models import DeskError, Line, Passenger, Sailing, Vehicle

NOON = datetime(2026, 7, 14, 12)
DAY_BEFORE = datetime(2026, 7, 13, 9)


def person(born, name="Rhona", **details):
    return Passenger(name, date.fromisoformat(born), "GB", "P123", **details)


ADULT = person("1988-03-02")


def line_with(**sailing):
    details = {"seats": 200, "deck_cm": 20_000, **sailing}
    return Line(sailings={1: Sailing(1, "Carrick", "Marra", NOON, **details)})


def book(line, passengers=(ADULT,), vehicle=None, now=DAY_BEFORE):
    return bookings.book(line, line.sailings[1], "Rhona", "rhona@example.com", list(passengers), vehicle, now)


class FareTest(unittest.TestCase):
    def test_passengers_pay_by_age_on_the_day(self):
        ages = ["2024-07-15", "2024-07-14", "2010-07-15", "2010-07-14"]
        self.assertEqual([fares.passenger_fare(person(born), NOON.date()) for born in ages], [0, 6_20, 6_20, 12_40])

    def test_vehicles_pay_for_each_metre_begun(self):
        self.assertEqual(fares.vehicle_fare(Vehicle("A1", 410, trailer_cm=250)), 7 * 5_50)

    def test_fuel_is_added_to_the_ticket(self):
        self.assertEqual(fares.ticket_price([ADULT], None, NOON.date()), 13_39)


class BookingTest(unittest.TestCase):
    def test_a_child_needs_company(self):
        with self.assertRaises(DeskError):
            book(line_with(), [person("2012-01-01")])

    def test_seats_and_deck_run_out(self):
        line = line_with(seats=2, deck_cm=1_000)
        book(line, vehicle=Vehicle("A1", 450))
        with self.assertRaisesRegex(DeskError, "car deck"):
            book(line, vehicle=Vehicle("B2", 450))
        with self.assertRaisesRegex(DeskError, "seats"):
            book(line, [ADULT, ADULT])

    def test_cancelling(self):
        line = line_with()
        early, late = book(line), book(line)
        bookings.cancel(line, early, datetime(2026, 7, 13, 12))
        bookings.cancel(line, late, datetime(2026, 7, 13, 12, 1))
        self.assertEqual((early.refunded, late.refunded), (12_05, 0))

    def test_ticket(self):
        line = line_with()
        text = tickets.ticket(book(line), line.sailings[1])
        self.assertIn("Carrick to Innis, Tuesday 14 July, 12:00, on the Marra", text)
        self.assertIn("Paid: €13.39", text)


class DeskTest(unittest.TestCase):
    def test_check_in_closes(self):
        line = line_with()
        foot, car = book(line), book(line, vehicle=Vehicle("A1", 450))
        with self.assertRaises(DeskError):
            checkin.check_in(line, car, datetime(2026, 7, 14, 11, 31))
        checkin.check_in(line, foot, datetime(2026, 7, 14, 11, 45))
        self.assertEqual((foot.status, car.status), ("on board", "booked"))

    def test_someone_joins_at_the_desk(self):
        line = line_with()
        booking = book(line)
        self.assertEqual(checkin.add_passenger(line, booking, person("2019-02-01"), datetime(2026, 7, 14, 11)), 6_70)
        self.assertEqual((len(booking.passengers), booking.paid), (2, 20_09))


class BoardTest(unittest.TestCase):
    def test_each_port_shows_its_own_departures(self):
        line = line_with()
        line.sailings[2] = Sailing(2, "Innis", "Corran", datetime(2026, 7, 14, 15), 200, 20_000)
        self.assertEqual(boards.carrick_board(line, NOON), "To Innis\n12:00  Marra       on time")
        self.assertEqual(boards.innis_board(line, NOON), "To Carrick\n15:00  Corran      on time")
        self.assertIn("No more sailings", boards.carrick_board(line, datetime(2026, 7, 14, 13)))


class ManifestTest(unittest.TestCase):
    def boarded(self):
        line = line_with()
        family = [ADULT, person("2025-01-01"), person("2016-01-01", "Ewan", assistance="wheelchair")]
        for booking in (book(line, family, Vehicle("A1", 450)), book(line, vehicle=Vehicle("B2", 600))):
            checkin.check_in(line, booking, datetime(2026, 7, 14, 11))
        book(line)
        return manifests.build(line, line.sailings[1])

    def test_crew_sheet(self):
        sheet = manifests.crew_sheet(self.boarded())
        self.assertIn("Passengers: 4", sheet)
        self.assertIn("1 infant, 1 child, 2 adult", sheet)
        self.assertIn("B2\nA1", sheet)
        self.assertIn("Ewan: wheelchair", sheet)

    def test_coastguard_file(self):
        rows = manifests.coastguard_csv(self.boarded()).splitlines()
        self.assertEqual(rows[:2], ["name,born,nationality,document", "Rhona,1988-03-02,GB,P123"])

    def test_the_sides_are_compared(self):
        self.assertEqual(self.boarded().list_cm, 150)

    def test_deck_space_includes_the_gaps(self):
        self.assertEqual(deck.deck_space([Vehicle("A1", 450), Vehicle("B2", 400, trailer_cm=200)]), 1_170)


class AlertTest(unittest.TestCase):
    def test_swell_holds_the_ship(self):
        line = line_with()
        book(line)
        self.assertEqual(alerts.raise_alert(line, line.sailings[1], "swell"), [
            "harbor: Marra leaves at 12:15",
            "rhona@example.com: your sailing to Innis now leaves at 12:15",
        ])

    def test_gale_pays_everyone_back(self):
        line = line_with()
        booking = book(line)
        alerts.raise_alert(line, line.sailings[1], "gale")
        self.assertEqual((booking.status, booking.refunded), ("cancelled", booking.paid))


class AppTest(unittest.TestCase):
    def test_storage_round_trip(self):
        line = line_with()
        book(line, vehicle=Vehicle("A1", 450))
        self.assertEqual(storage.loads(storage.dumps(line)), line)

    def test_a_booking_from_the_shop(self):
        with tempfile.TemporaryDirectory() as folder:
            path, form = Path(folder) / "line.json", Path(folder) / "form.json"
            storage.save(line_with(), path)
            form.write_text(json.dumps({"name": "Rhona", "email": "r@example.com", "passengers": [
                {"name": "Rhona", "born": "1988-03-02", "nationality": "GB", "document": "p 123"}]}))
            with redirect_stdout(StringIO()) as printed:
                self.assertEqual(app.main([str(path), "book", "1", str(form)], DAY_BEFORE), 0)
            self.assertIn("Booking 5001, Rhona", printed.getvalue())
            [stored] = storage.loads(path.read_text()).bookings.values()
            self.assertEqual(stored.passengers[0].document, "P123")
