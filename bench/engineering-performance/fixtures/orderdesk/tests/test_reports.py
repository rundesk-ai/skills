import os
import sqlite3
import tempfile
import unittest

from orderdesk import dashboard, db
from orderdesk.parse import read_orders
from orderdesk.statement import statement

ORDERS = 'id,customer,date,note,cents\n1,2,2026-11-03,"Pallet, no tail lift",1500\n2,1,2026-11-30,,250\n3,2,2026-10-31,Rush,900\n4,9,2026-11-05,,100\n'
CUSTOMERS = "id,name\n2,Cedar Foods\n1,Anchor Cafe\n"


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.orders = os.path.join(self.dir.name, "orders.csv")
        self.customers = os.path.join(self.dir.name, "customers.csv")
        for path, text in ((self.orders, ORDERS), (self.customers, CUSTOMERS)):
            with open(path, "w") as f:
                f.write(text)

    def test_reads_an_order(self):
        self.assertEqual(read_orders(self.orders)[1], {"id": 2, "customer": 1, "date": "2026-11-30", "note": "", "cents": 250})

    def test_statement_lists_customers_by_name(self):
        self.assertEqual(statement(self.orders, self.customers, "2026-11"),
                         ["Anchor Cafe\t1\t1\t2.50", "Cedar Foods\t2\t1\t15.00", "Unknown customer\t9\t1\t1.00", "TOTAL\t\t3\t18.50"])

    def test_dashboard_for_sales(self):
        raw = sqlite3.connect(":memory:")
        raw.execute("CREATE TABLE customers (id INTEGER, name TEXT, account INTEGER)")
        raw.execute("CREATE TABLE orders (id INTEGER, customer INTEGER, date TEXT, note TEXT, cents INTEGER, cost_cents INTEGER)")
        raw.execute("INSERT INTO customers VALUES (1, 'Anchor Cafe', 7), (2, 'Cedar Foods', 7), (3, 'Elsewhere', 8)")
        raw.execute("INSERT INTO orders VALUES (1, 2, '2026-11-03', '', 1500, 900)")
        page = dashboard.summary(db.Connection(raw), 7, "sales")
        self.assertEqual(page["customers"], [{"customer": "Anchor Cafe", "orders": 0, "cents": 0}, {"customer": "Cedar Foods", "orders": 1, "cents": 1500}])
