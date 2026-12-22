import unittest

from chargepoints import price, worker
from chargepoints.provider import Timeout


class WorkerTest(unittest.TestCase):
    def test_runs_a_job_again_after_a_timeout(self):
        results, waits = [Timeout(), None], []

        def job():
            result = results.pop(0)
            if result:
                raise result

        self.assertTrue(worker.run(job, waits.append))
        self.assertEqual(waits, [30])

    def test_gives_up_after_five_tries(self):
        def job():
            raise Timeout()

        self.assertFalse(worker.run(job, lambda seconds: None))


class PriceTest(unittest.TestCase):
    def test_session_cents(self):
        self.assertEqual([price.session_cents(*case) for case in ((30000, 45), (10, 50), (9, 50), (0, 45))],
                         [1350, 1, 0, 0])
