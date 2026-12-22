import unittest
from datetime import date, timedelta

from tuition import enrollment, payments, store

STARTS = date(2026, 9, 7)
JUNE = date(2026, 6, 1)
AUGUST = date(2026, 8, 24)


def weeks(count):
    return timedelta(weeks=count)


class CenterCase(unittest.TestCase):
    """A center with one ten-lesson course at $300 and one child of the Okafor family."""

    def setUp(self):
        self.db = store.connect(":memory:")
        self.addCleanup(self.db.close)
        self.references = 0
        self.okafor = store.add_family(self.db, "Okafor", "okafor@example.com")
        self.chidi = store.add_child(self.db, self.okafor, "Chidi")
        self.algebra = self.course("Algebra")

    def course(self, title, places=8, term="Fall 2026", fee_cents=30000):
        return store.add_course(self.db, title, term, STARTS.isoformat(), 10, places, fee_cents)

    def child(self, name):
        family = store.add_family(self.db, name, f"{name.lower()}@example.com")
        return store.add_child(self.db, family, name)

    def enroll(self, child=None, course=None, plan=1, today=AUGUST):
        return enrollment.enroll(self.db, course or self.algebra, child or self.chidi, plan, today)

    def pay(self, enrolled, cents, today=AUGUST):
        self.references += 1
        payments.record(self.db, enrolled["id"], f"pay-{self.references}", cents, today)
