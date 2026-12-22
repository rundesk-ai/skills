import json
import os
import tempfile
import unittest

from payouts import api, bank_adapter, block_list, run
from payouts.models import Payee, Payout


class WeeklyRunTest(unittest.TestCase):
    def setUp(self):
        self.payees = [Payee("p1", "NL01"), Payee("p2", "NL02", is_blocked=True), Payee("p3", "NL03")]

    def test_lists_what_is_owed_and_skips_blocked_and_zero(self):
        payouts = run.weekly_payouts(self.payees, {"p1": 1250, "p2": 900, "p3": 0}, "2026-W10")
        self.assertEqual(payouts, [Payout("p1", 1250, "2026-W10-p1")])

    def test_a_payee_owed_nothing_is_not_listed(self):
        self.assertEqual(run.weekly_payouts(self.payees, {}, "2026-W10"), [])

    def test_send_payout(self):
        requests, payout = [], Payout("p1", 1250, "2026-W10-p1")
        run.send_payout(self.payees[0], payout, requests.append, "2026-03-02T09:00Z")
        self.assertEqual(requests, [{"acct_no": "NL01", "amt": 1250, "ccy": "EUR", "ref": "2026-W10-p1"}])
        self.assertEqual(payout.paid_at, "2026-03-02T09:00Z")

    def test_a_payee_blocked_since_listing_is_not_paid(self):
        requests, payout = [], Payout("p2", 900, "2026-W10-p2")
        with self.assertRaises(ValueError):
            run.send_payout(self.payees[1], payout, requests.append, "t")
        self.assertEqual((requests, payout.paid_at), ([], None))

    def test_another_payees_payout_is_not_sent(self):
        requests = []
        with self.assertRaises(ValueError):
            run.send_payout(self.payees[2], Payout("p1", 1250, "2026-W10-p1"), requests.append, "t")
        self.assertEqual(requests, [])

    def test_sending_again_keeps_the_reference_and_the_first_time(self):
        references, payout = [], Payout("p1", 1250, "2026-W10-p1")

        def no_answer(request):
            references.append(request["ref"])
            raise TimeoutError

        with self.assertRaises(TimeoutError):
            run.send_payout(self.payees[0], payout, no_answer, "2026-03-02T09:00Z")
        run.send_payout(self.payees[0], payout, lambda request: references.append(request["ref"]),
                        "2026-03-03T09:00Z")
        self.assertEqual(references, ["2026-W10-p1", "2026-W10-p1"])
        self.assertEqual(payout.paid_at, "2026-03-02T09:00Z")

    def test_receipt_sets_settlement_and_chargeback(self):
        payout = run.record_receipt(Payout("p1", 1250, "2026-W10-p1", paid_at="t"), {"stl_dt": "2026-03-04", "cb_amt": "250"})
        self.assertEqual((payout.settled_at, payout.chargeback_cents, payout.paid_at), ("2026-03-04", 250, "t"))

    def test_a_receipt_without_a_chargeback_means_none(self):
        self.assertEqual(run.record_receipt(Payout("p1", 1250, "2026-W10-p1"), {"stl_dt": "2026-03-04"}).chargeback_cents, 0)


class AdapterTest(unittest.TestCase):
    def test_fetch_receipt_parses_the_banks_json(self):
        got = bank_adapter.fetch_receipt(lambda path: json.dumps({"path": path}), "R9")
        self.assertEqual(got, {"path": "/receipts/R9"})


class BlockListTest(unittest.TestCase):
    def test_load_block_list_ignores_blank_lines(self):
        path = os.path.join(tempfile.mkdtemp(), "blocked.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("p2\n\n p7 \n")
        self.assertEqual(block_list.load_block_list(path), {"p2", "p7"})

    def test_a_byte_order_mark_is_not_part_of_the_first_id(self):
        path = os.path.join(tempfile.mkdtemp(), "blocked.txt")
        with open(path, "w", encoding="utf-8-sig") as f:
            f.write("p2\np7\n")
        self.assertEqual(block_list.load_block_list(path), {"p2", "p7"})


class ApiTest(unittest.TestCase):
    def test_json_is_camel_case_with_the_net_amount(self):
        payout = Payout("p1", 1250, "2026-W10-p1", paid_at="a", settled_at="b", chargeback_cents=250)
        self.assertEqual(api.payout_json(payout), {"payeeId": "p1", "amountCents": 1250, "paidAt": "a",
                                                   "settledAt": "b", "chargebackCents": 250, "netCents": 1000})
