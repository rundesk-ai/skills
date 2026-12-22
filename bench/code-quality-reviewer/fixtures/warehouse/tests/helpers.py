from datetime import datetime, timezone

from warehouse import db
from warehouse.supplier import DeliveryLine, Supplier, SupplierDown

NOON = "2026-01-14T19:00:00Z"
NIGHT = datetime(2026, 1, 15, 6, 30, tzinfo=timezone.utc)  # 23:30 on January 14 in Denver


class FakeSupplier(Supplier):
    """Keeps orders by reference and serves `delivered`, a list of lines for each day."""

    def __init__(self, delivered=None):
        self.delivered = delivered or {}
        self.orders = {}
        self.down = False

    def order(self, sku, cases, reference):
        if self.down:
            raise SupplierDown("no answer")
        self.orders.setdefault(reference, (sku, cases))

    def deliveries(self, day, page, per_page):
        if self.down:
            raise SupplierDown("no answer")
        size = min(per_page, 50)
        return self.delivered.get(day, [])[(page - 1) * size:page * size]


def line(line_id, order_id, cases):
    return DeliveryLine(line_id, f"po-{order_id}", cases)


def open_db(test):
    """An empty warehouse with a pan (cases of 12) and a knife (cases of 6)."""
    conn = db.connect(":memory:")
    test.addCleanup(conn.close)
    with conn:
        conn.execute("INSERT INTO products VALUES ('PAN', 'Frying pan', 12, 14400, 60, 240),"
                     " ('KNIFE', 'Paring knife', 6, 3000, 0, 30)")
    return conn


def put(conn, sku, location, units):
    """Opening stock, as the first count of a shelf leaves it."""
    with conn:
        conn.execute("INSERT INTO movements (at, sku, location, units, reason, ref)"
                     " VALUES ('2026-01-01T17:00:00Z', ?, ?, ?, 'count', 'opening')",
                     (sku, location, units))
