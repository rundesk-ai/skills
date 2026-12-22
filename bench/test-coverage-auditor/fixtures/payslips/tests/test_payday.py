import unittest
from dataclasses import replace

from payslips.errors import BankDown, PayrollError
from payslips.payslip import print_payslip
from tests.bakery import APRIL, MAY, OMAR, ROSA, Bakery


class PayslipTest(unittest.TestCase):
    def test_a_full_time_period(self):
        bakery = Bakery(ROSA)
        bakery.full_time(ROSA, APRIL)
        slip, = bakery.run(APRIL)
        self.assertEqual((slip.gross, slip.tax, slip.net), (200000, 20000, 180000))

    def test_overtime_and_sundays_are_paid_at_their_rates(self):
        bakery = Bakery(ROSA)
        bakery.work(ROSA, APRIL, week=0, days=5, hours=9)
        bakery.work(ROSA, APRIL, week=1, days=5)
        bakery.work(ROSA, APRIL, week=2, days=5)
        bakery.work(ROSA, APRIL, week=3, days=1, hours=5, first_day=6)
        slip, = bakery.run(APRIL)
        self.assertEqual((slip.normal, slip.overtime, slip.sunday), (150000, 9375, 12500))
        self.assertEqual((slip.gross, slip.tax, slip.net), (171875, 14375, 157500))

    def test_pension_comes_off_before_tax(self):
        bakery = Bakery(OMAR, ROSA)
        bakery.full_time(OMAR, APRIL)
        bakery.full_time(ROSA, APRIL)
        omar, rosa = bakery.run(APRIL)
        self.assertEqual((omar.pension, omar.tax, omar.net), (10000, 18000, 172000))
        self.assertEqual(rosa.pension, 0)

    def test_each_part_of_pay_is_taxed_at_its_own_rate(self):
        for hourly, expected in ((625, 0), (1250, 20000), (3125, 60000 + 40000)):
            person = replace(ROSA, hourly_cents=hourly)
            bakery = Bakery(person)
            bakery.full_time(person, APRIL)
            with self.subTest(hourly=hourly):
                self.assertEqual(bakery.run(APRIL)[0].tax, expected)

    def test_a_court_order_comes_off_net_pay(self):
        person = replace(ROSA, court_order_cents=25000)
        bakery = Bakery(person)
        bakery.full_time(person, APRIL)
        slip, = bakery.run(APRIL)
        self.assertEqual((slip.gross, slip.tax), (200000, 20000))
        self.assertEqual((slip.court_order, slip.net), (25000, 155000))

    def test_an_underpayment_is_added_once_and_taxed(self):
        bakery = Bakery(ROSA)
        bakery.corrections.underpaid(ROSA, 4000)
        bakery.corrections.underpaid(ROSA, 1000)
        bakery.full_time(ROSA, APRIL)
        bakery.full_time(ROSA, MAY)
        april, = bakery.run(APRIL)
        may, = bakery.run(MAY)
        self.assertEqual((april.correction, april.gross, april.tax), (5000, 205000, 21000))
        self.assertEqual((may.correction, may.gross), (0, 200000))

    def test_an_overpayment_is_taken_back(self):
        bakery = Bakery(ROSA, OMAR)
        bakery.corrections.overpaid(ROSA, 6000)
        bakery.full_time(ROSA, APRIL)
        bakery.full_time(OMAR, APRIL)
        bakery.full_time(ROSA, MAY)
        rosa, omar = bakery.run(APRIL)
        self.assertEqual((rosa.repayment, rosa.tax, rosa.net), (6000, 20000, 174000))
        self.assertEqual(omar.repayment, 0)
        self.assertEqual(bakery.run(MAY)[0].repayment, 0)

    def test_a_correction_needs_an_amount(self):
        corrections = Bakery(ROSA).corrections
        for enter in (corrections.underpaid, corrections.overpaid):
            for cents in (0, -500):
                with self.subTest(enter=enter.__name__, cents=cents):
                    with self.assertRaises(PayrollError):
                        enter(ROSA, cents)

    def test_the_payslip_adds_up_the_year(self):
        bakery = Bakery(ROSA, OMAR)
        for person in (ROSA, OMAR):
            bakery.full_time(person, APRIL)
            bakery.work(person, MAY, week=0, days=5)
        bakery.run(APRIL)
        rosa, _ = bakery.run(MAY)
        self.assertEqual((rosa.year_gross, rosa.year_tax), (250000, 20000))

    def test_the_printed_payslip(self):
        person = replace(OMAR, court_order_cents=5000)
        bakery = Bakery(person)
        bakery.full_time(person, APRIL)
        bakery.work(person, APRIL, week=0, days=1, hours=2, first_day=5)
        bakery.corrections.underpaid(person, 1250)
        bakery.corrections.overpaid(person, 999)
        slip, = bakery.run(APRIL)
        self.assertEqual(print_payslip(slip).splitlines(), [
            "Omar Said, period 1 of 2026",
            "Normal hours: 2,000.00",
            "Overtime: 37.50",
            "Correction: 12.50",
            "Gross: 2,050.00",
            "Pension: -102.50",
            "Tax: -189.50",
            "Repayment: -9.99",
            "Court order: -50.00",
            "Net: 1,698.01",
            "This year: gross 2,050.00, tax 189.50",
        ])


class PaydayTest(unittest.TestCase):
    def test_a_period_waits_for_every_approval(self):
        bakery = Bakery(ROSA, OMAR)
        bakery.full_time(ROSA, APRIL)
        bakery.work(OMAR, APRIL, week=0, days=1)
        bakery.timesheets.approve(ROSA, APRIL)
        with self.assertRaisesRegex(PayrollError, "1 shifts are still to be approved"):
            bakery.payroll.run(APRIL)
        bakery.timesheets.approve(OMAR, APRIL)
        self.assertEqual(len(bakery.payroll.run(APRIL)), 2)

    def test_running_again_gives_the_same_payslips(self):
        bakery = Bakery(ROSA)
        bakery.full_time(ROSA, APRIL)
        bakery.corrections.underpaid(ROSA, 5000)
        first = bakery.run(APRIL)
        bakery.corrections.underpaid(ROSA, 700)
        self.assertEqual(bakery.run(APRIL), first)
        self.assertEqual(bakery.run(MAY)[0].correction, 700)

    def test_everyone_with_pay_is_paid(self):
        ines = replace(ROSA, number=3, name="Ines Wolf", account="GB03")
        bakery = Bakery(ROSA, OMAR, ines)
        bakery.full_time(ROSA, APRIL)
        bakery.full_time(OMAR, APRIL)
        bakery.run(APRIL)
        bakery.payroll.pay(APRIL)
        sent, = bakery.bank.sent
        self.assertEqual([(p.account, p.name, p.cents, p.reference) for p in sent], [
            ("GB01", "Rosa Lind", 180000, "PAY 2026-01"),
            ("GB02", "Omar Said", 172000, "PAY 2026-01"),
        ])

    def test_pressing_pay_again_shows_the_same_payments(self):
        bakery = Bakery(ROSA)
        bakery.full_time(ROSA, APRIL)
        bakery.run(APRIL)
        first = bakery.payroll.pay(APRIL)
        again = bakery.payroll.pay(APRIL)
        self.assertEqual(again, first)
        self.assertEqual(again[0].cents, 180000)

    def test_nothing_is_paid_before_the_run(self):
        bakery = Bakery(ROSA)
        with self.assertRaisesRegex(PayrollError, "run the period first"):
            bakery.payroll.pay(APRIL)
        self.assertEqual(bakery.bank.sent, [])

    def test_a_period_can_be_paid_after_the_bank_was_down(self):
        bakery = Bakery(ROSA)
        bakery.full_time(ROSA, APRIL)
        bakery.run(APRIL)
        bakery.bank.down = True
        with self.assertRaises(BankDown):
            bakery.payroll.pay(APRIL)
        bakery.bank.down = False
        bakery.payroll.pay(APRIL)
        self.assertEqual([[p.cents for p in sent] for sent in bakery.bank.sent], [[180000]])
