import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS owners (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY, owner_id INTEGER NOT NULL REFERENCES owners, name TEXT NOT NULL,
    died_on TEXT);
CREATE TABLE IF NOT EXISTS policies (
    id INTEGER PRIMARY KEY, pet_id INTEGER NOT NULL UNIQUE REFERENCES pets,
    policy_number TEXT NOT NULL, percent INTEGER NOT NULL, excess_cents INTEGER NOT NULL);

CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY,
    pet_id INTEGER NOT NULL REFERENCES pets,
    issued_on TEXT NOT NULL,
    total_cents INTEGER NOT NULL,  -- VAT included
    reminded_on TEXT
);
CREATE INDEX IF NOT EXISTS pet_invoices ON invoices (pet_id);
CREATE TABLE IF NOT EXISTS invoice_lines (
    invoice_id INTEGER NOT NULL REFERENCES invoices,
    description TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_cents INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS lines_of_invoice ON invoice_lines (invoice_id);

-- Money that came over the desk, and the invoices it went to.
CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY,
    owner_id INTEGER NOT NULL REFERENCES owners,
    method TEXT NOT NULL CHECK (method IN ('cash', 'card', 'check')),
    cents INTEGER NOT NULL,
    received_on TEXT NOT NULL,
    bounced_on TEXT
);
CREATE INDEX IF NOT EXISTS owner_receipts ON receipts (owner_id);
CREATE TABLE IF NOT EXISTS allocations (
    receipt_id INTEGER NOT NULL REFERENCES receipts,
    invoice_id INTEGER NOT NULL REFERENCES invoices,
    cents INTEGER NOT NULL,
    PRIMARY KEY (receipt_id, invoice_id)
);
CREATE INDEX IF NOT EXISTS invoice_allocations ON allocations (invoice_id);

-- A claim is ready, then sent once the portal has given it a number, then settled or rejected.
CREATE TABLE IF NOT EXISTS claims (
    id INTEGER PRIMARY KEY,
    invoice_id INTEGER NOT NULL UNIQUE REFERENCES invoices,
    policy_id INTEGER NOT NULL REFERENCES policies,
    prepared_on TEXT NOT NULL,
    claimed_cents INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'ready',
    number TEXT UNIQUE,
    sent_on TEXT
);
CREATE INDEX IF NOT EXISTS policy_claims ON claims (policy_id);
CREATE TABLE IF NOT EXISTS remittances (
    id TEXT PRIMARY KEY,  -- the portal's own id
    claim_id INTEGER NOT NULL REFERENCES claims,
    cents INTEGER NOT NULL,
    paid_on TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS claim_remittances ON remittances (claim_id);

-- The date the evening job last asked the portal for remittances, in one row.
CREATE TABLE IF NOT EXISTS portal_cursor (
    id INTEGER PRIMARY KEY CHECK (id = 1), asked_on TEXT NOT NULL);
INSERT OR IGNORE INTO portal_cursor VALUES (1, '2000-01-01');

-- What each invoice's owner is asked for: the total, less the money received from the owner and
-- the insurer, less an open claim.
CREATE VIEW IF NOT EXISTS owner_shares AS
SELECT invoices.id AS invoice_id, invoices.pet_id, invoices.issued_on, invoices.reminded_on,
       pets.owner_id, invoices.total_cents,
       invoices.total_cents
       - (SELECT COALESCE(SUM(allocations.cents), 0) FROM allocations
          JOIN receipts ON receipts.id = allocations.receipt_id
          WHERE allocations.invoice_id = invoices.id AND receipts.bounced_on IS NULL)
       - (SELECT COALESCE(SUM(remittances.cents), 0) FROM remittances
          JOIN claims ON claims.id = remittances.claim_id
          WHERE claims.invoice_id = invoices.id)
       - (SELECT COALESCE(SUM(claims.claimed_cents), 0) FROM claims
          WHERE claims.invoice_id = invoices.id AND claims.status IN ('ready', 'sent'))
       AS due_cents
FROM invoices JOIN pets ON pets.id = invoices.pet_id;
"""


def connect(path: str) -> sqlite3.Connection:
    """Opens the clinic's database and creates what it lacks. Dates are stored YYYY-MM-DD."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn
