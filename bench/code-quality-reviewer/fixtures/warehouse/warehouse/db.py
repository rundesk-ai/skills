import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    case_size INTEGER NOT NULL,
    case_cents INTEGER NOT NULL,          -- what the supplier charges for a case
    reorder_point INTEGER NOT NULL,       -- order when stock falls below this
    target INTEGER NOT NULL               -- and bring it back up to this
);
CREATE TABLE IF NOT EXISTS movements (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    sku TEXT NOT NULL REFERENCES products (sku),
    location TEXT NOT NULL,               -- a shelf such as A-04, or DOCK or TRANSIT
    units INTEGER NOT NULL,
    reason TEXT NOT NULL,                 -- ship, delivery, move, transfer or count
    ref TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS movements_by_stock ON movements (sku, location);
CREATE TABLE IF NOT EXISTS transfers (
    id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL REFERENCES products (sku),
    to_location TEXT NOT NULL,
    units INTEGER NOT NULL,
    sent_at TEXT NOT NULL,
    received_at TEXT,
    received_units INTEGER
);
CREATE TABLE IF NOT EXISTS purchase_orders (
    id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL REFERENCES products (sku),
    cases INTEGER NOT NULL,
    received_cases INTEGER NOT NULL DEFAULT 0,
    placed_at TEXT NOT NULL,
    sent_at TEXT                          -- NULL until the supplier has the order
);
CREATE TABLE IF NOT EXISTS deliveries (
    id TEXT PRIMARY KEY,                  -- the supplier's id for the delivery line
    order_id INTEGER NOT NULL REFERENCES purchase_orders (id),
    cases INTEGER NOT NULL,
    day TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS counts (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    sku TEXT NOT NULL REFERENCES products (sku),
    location TEXT NOT NULL,
    expected INTEGER NOT NULL,
    counted INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS progress (
    name TEXT PRIMARY KEY,
    day TEXT NOT NULL
);
"""


class StockError(Exception):
    """A request that does not fit the records; the message is shown to whoever asked."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def product(conn: sqlite3.Connection, sku: str) -> sqlite3.Row:
    row = conn.execute("SELECT * FROM products WHERE sku = ?", (sku,)).fetchone()
    if row is None:
        raise StockError(f"There is no product {sku}.")
    return row
