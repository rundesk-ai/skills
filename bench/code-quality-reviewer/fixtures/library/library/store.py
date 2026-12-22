import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS titles (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, kind TEXT NOT NULL CHECK (kind IN ('book', 'dvd')));
CREATE TABLE IF NOT EXISTS copies (
    barcode TEXT PRIMARY KEY, title_id INTEGER NOT NULL REFERENCES titles);
CREATE INDEX IF NOT EXISTS title_copies ON copies (title_id);
CREATE TABLE IF NOT EXISTS patrons (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL,
    is_child INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS closings (day TEXT PRIMARY KEY);

CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY,
    barcode TEXT NOT NULL REFERENCES copies,
    patron_id INTEGER NOT NULL REFERENCES patrons,
    out_on TEXT NOT NULL,
    due_on TEXT NOT NULL,
    renewals INTEGER NOT NULL DEFAULT 0,
    returned_on TEXT,
    reminded_for TEXT  -- the due date the last reminder named
);
CREATE UNIQUE INDEX IF NOT EXISTS open_loan ON loans (barcode) WHERE returned_on IS NULL;
CREATE INDEX IF NOT EXISTS patron_loans ON loans (patron_id);

-- A hold is waiting, then ready once a copy is on the hold shelf for it, then picked_up, cancelled
-- or expired. Ids rise in the order holds are placed.
CREATE TABLE IF NOT EXISTS holds (
    id INTEGER PRIMARY KEY,
    title_id INTEGER NOT NULL REFERENCES titles,
    patron_id INTEGER NOT NULL REFERENCES patrons,
    placed_on TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting',
    barcode TEXT REFERENCES copies,
    pickup_by TEXT,
    is_told INTEGER NOT NULL DEFAULT 0
);
CREATE UNIQUE INDEX IF NOT EXISTS shelved_copy ON holds (barcode) WHERE status = 'ready';
CREATE INDEX IF NOT EXISTS title_holds ON holds (title_id, status);

CREATE TABLE IF NOT EXISTS fines (
    loan_id INTEGER PRIMARY KEY REFERENCES loans,
    patron_id INTEGER NOT NULL REFERENCES patrons,
    cents INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS patron_fines ON fines (patron_id);

-- A payment is paid, pending while the card service has not answered, or failed.
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    patron_id INTEGER NOT NULL REFERENCES patrons,
    cents INTEGER NOT NULL,
    method TEXT NOT NULL CHECK (method IN ('cash', 'card')),
    status TEXT NOT NULL,
    taken_on TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS patron_payments ON payments (patron_id);
"""


def connect(path: str) -> sqlite3.Connection:
    """Opens the library's database and creates any table it lacks. Dates are stored YYYY-MM-DD."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn
